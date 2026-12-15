import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type {
  ChatContact,
  ChatEntry,
  ChatMail,
  ChatPeer,
  ChatRoom,
  ChatSelf,
  RoomMember,
  RoomWire,
} from '../types'

// session-chat: lets all of a person's Claude sessions find each other and
// exchange messages, wherever they run.
//
// Sessions are found in three places, merged into one directory:
// - mod:   sessions on this machine that run session-chat (the mod's shared
//          store, a JSON file all local sessions share; heartbeat every 15 s);
// - local: every session the engine's ListAgents lists (this machine, and
//          other machines over Remote Control), with or without the mod;
// - cloud: the account's cloud sessions, through claude-code-remote's
//          list_sessions, where this session has that tool.
//
// A message goes through the engine's own peer delivery ($.session.send),
// for a cloud session also through claude-code-remote's send_message, and,
// for a local mod session nothing else reaches, into its mailbox in the
// shared store, which that session polls and hands to its model.
//
// Group chats (rooms): a room is a named set of sessions. A room message goes
// to every member by the same roads, and carries the room's name and member
// list (with every address of each member), so each recipient learns the room
// and can answer all of them with peer_send to "#room".

type $ = EngineInterface

const PANE = 'session-chat'
const TAG = '[session-chat]'

const HEARTBEAT_MS = 15_000
const POLL_MS = 3_000
const ALIVE_MS = 60_000 // a mod peer not seen for this long counts as gone
const FORGET_MS = 24 * 60 * 60_000 // store entries this old are removed
const DIRECTORY_MS = 20_000 // how long a fetched directory is reused
const CLOUD_RECENT_MS = 3 * 24 * 60 * 60_000 // cloud sessions updated within
const LOG_MAX = 300
const ROOM_MAX_MEMBERS = 30
const ROOM_MARK = '<!--session-chat-room '

const WAKE_LIMIT = 12
const WAKE_WINDOW_MS = 10 * 60_000

const LIST_AGENTS = 'ListAgents'
const CLOUD_LIST = 'mcp__claude-code-remote__list_sessions'
const CLOUD_SELF = 'mcp__claude-code-remote__get_session'
const CLOUD_SEND = 'mcp__claude-code-remote__send_message'

const log = atom({ plugin: 'session-chat', key: 'log' } as const, [] as ChatEntry[], {
  shape: 'log-1',
})
const peers = atom({ plugin: 'session-chat', key: 'peers' } as const, [] as ChatContact[], {
  shape: 'contacts-1',
})
const rooms = atom({ plugin: 'session-chat', key: 'rooms' } as const, [] as ChatRoom[], {
  shape: 'rooms-1',
})
const me = atom({ plugin: 'session-chat', key: 'me' } as const, { id: '', name: '' } as ChatSelf, {
  shape: 'me-2',
})

const peerKey = (id: string) => `peer:${id}`
const inboxKey = (id: string) => `inbox:${id}`

// Module variables start over at each reload.
let wakes: number[] = []
let directory: { at: number; list: ChatContact[] } | undefined
let toolNames: Set<string> | undefined

const basename = (path: string) => path.split(/[\\/]/).filter(Boolean).pop() ?? 'session'

const clean = (name: string) =>
  name
    .trim()
    .replace(/\s+/g, '-')
    .replace(/[^\p{L}\p{N}._-]/gu, '')
    .slice(0, 40)

const bare = (name?: string) => name?.split(' [')[0]

const roomName = (name: string) => clean(name.replace(/^#/, '')).toLowerCase()

const time = (at: number) => {
  const d = new Date(at)
  const pad = (n: number) => String(n).padStart(2, '0')
  return `${pad(d.getHours())}:${pad(d.getMinutes())}`
}

/** Any tool result, as text. */
function toText(x: unknown): string {
  if (x === undefined || x === null) return ''
  if (typeof x === 'string') return x
  if (Array.isArray(x)) return x.map(toText).join('\n')
  if (typeof x === 'object') {
    const o = x as Record<string, unknown>
    if (typeof o.text === 'string') return o.text
    if (o.content !== undefined) return toText(o.content)
    if (typeof o.listing === 'string') return o.listing
  }
  try {
    return JSON.stringify(x)
  } catch {
    return String(x)
  }
}

/** The first JSON object found in a text, or undefined. */
function parseJson(text: string): unknown {
  const start = text.indexOf('{')
  if (start < 0) return undefined
  try {
    return JSON.parse(text.slice(start))
  } catch {
    return undefined
  }
}

function findString(x: unknown, key: string, test: RegExp): string | undefined {
  if (!x || typeof x !== 'object') return undefined
  const o = x as Record<string, unknown>
  const v = o[key]
  if (typeof v === 'string' && test.test(v)) return v
  for (const child of Object.values(o)) {
    const found = findString(child, key, test)
    if (found) return found
  }
  return undefined
}

async function hasTool($: $, name: string) {
  if (!toolNames) {
    try {
      toolNames = new Set((await $.tool.list()).map(t => t.name))
    } catch {
      toolNames = new Set()
    }
  }
  return toolNames.has(name)
}

type Called = { ok: boolean; result: unknown; text: string }

async function callTool($: $, tool: string, input: Record<string, unknown> = {}): Promise<Called> {
  try {
    const ran = (await $.tool.call({ tool, ...input } as never)) as {
      deny?: string
      result?: unknown
      isError?: boolean
    }
    if (ran.deny !== undefined) return { ok: false, result: undefined, text: ran.deny }
    return { ok: ran.isError !== true, result: ran.result, text: toText(ran.result) }
  } catch (error) {
    return { ok: false, result: undefined, text: String(error) }
  }
}

async function addLog($: $, entry: Omit<ChatEntry, 'at'>) {
  await update($, log, list => [...list, { ...entry, at: Date.now() }].slice(-LOG_MAX))
}

async function self($: $): Promise<ChatSelf> {
  const current = await read($, me)
  if (current.id) return current
  const id = await $.session.id()
  return { id, name: id.slice(0, 8) }
}

/** Learns how the engine and the cloud address this session. */
async function learnSelf($: $) {
  const mine = await self($)
  let { agentName, cloudId } = mine
  if (!agentName && (await hasTool($, LIST_AGENTS))) {
    const listed = await callTool($, LIST_AGENTS)
    const m = /This session is (.+?) [—-] the name/.exec(listed.text)
    if (m?.[1]) agentName = m[1].trim()
  }
  if (!cloudId && (await hasTool($, CLOUD_SELF))) {
    const got = await callTool($, CLOUD_SELF)
    const id =
      findString(parseJson(got.text), 'id', /^session_/) ?? /session_[A-Za-z0-9]+/.exec(got.text)?.[0]
    if (id) cloudId = id
  }
  if (agentName !== mine.agentName || cloudId !== mine.cloudId) {
    await update($, me, () => ({ ...mine, agentName, cloudId }))
  }
}

// ---- the directory -----------------------------------------------------------

/** Every peer entry in the shared store, stale ones removed as it goes. */
async function storePeers($: $): Promise<ChatPeer[]> {
  const now = Date.now()
  const found: ChatPeer[] = []
  for (const key of await $.store.keys()) {
    if (!key.startsWith('peer:')) continue
    const peer = (await $.store.get(key)) as ChatPeer | undefined
    if (!peer) continue
    if (now - peer.lastSeen > FORGET_MS) {
      await $.store.delete(key).catch(() => undefined)
      await $.store.delete(inboxKey(peer.id)).catch(() => undefined)
      continue
    }
    found.push(peer)
  }
  return found
}

type Row = { name?: string; ref?: string; id?: string; type?: string; status?: string }

async function listedSessions($: $): Promise<ChatContact[]> {
  if (!(await hasTool($, LIST_AGENTS))) return []
  const listed = await callTool($, LIST_AGENTS)
  if (!listed.ok) return []
  const result = listed.result as { sections?: { kind: string; rows: Row[] }[] } | undefined
  const out: ChatContact[] = []
  for (const section of result?.sections ?? []) {
    // Subagents and teammates of this session are not other sessions.
    if (/agent|teammate|task/i.test(section.kind) && !/session|remote|peer/i.test(section.kind)) {
      continue
    }
    for (const row of section.rows) {
      if (!row.name) continue
      const address = row.ref ? `${row.name} [${row.ref}]` : row.name
      out.push({
        key: `local:${address}`,
        name: clean(row.name) || row.name,
        kind: 'local',
        hasMod: false,
        agentName: address,
        cloudId: row.id && row.id.startsWith('session_') ? row.id : undefined,
        where: section.kind,
        status: row.status,
      })
    }
  }
  return out
}

async function cloudSessions($: $, own?: string): Promise<ChatContact[]> {
  if (!(await hasTool($, CLOUD_LIST))) return []
  const listed = await callTool($, CLOUD_LIST, { mine: true, limit: 30 })
  if (!listed.ok) return []
  const rows: Record<string, unknown>[] = []
  const walk = (x: unknown) => {
    if (Array.isArray(x)) {
      for (const r of x) {
        if (r && typeof r === 'object' && typeof (r as Record<string, unknown>).id === 'string') {
          rows.push(r as Record<string, unknown>)
        }
      }
    } else if (x && typeof x === 'object') {
      for (const v of Object.values(x)) walk(v)
    }
  }
  walk(parseJson(listed.text))
  const now = Date.now()
  return rows
    .filter(r => String(r.id).startsWith('session_') && r.id !== own)
    .filter(r => !/ARCHIV/i.test(String(r.session_status ?? '')))
    .filter(r => {
      const at = Date.parse(String(r.updated_at ?? r.created_at ?? ''))
      return Number.isNaN(at) || now - at <= CLOUD_RECENT_MS
    })
    .map(r => ({
      key: `cloud:${String(r.id)}`,
      name: clean(String(r.title ?? r.id)) || String(r.id),
      kind: 'cloud' as const,
      hasMod: false,
      cloudId: String(r.id),
      where: String(r.environment_kind ?? 'cloud'),
      status: String(r.status_bucket ?? r.session_status ?? '')
        .replace(/^SESSION_STATUS_(BUCKET_)?/, '')
        .toLowerCase(),
    }))
}

/** All reachable sessions but this one, merged across the three sources. */
async function contacts($: $, fresh = false): Promise<ChatContact[]> {
  const now = Date.now()
  if (!fresh && directory && now - directory.at < DIRECTORY_MS) return directory.list
  const mine = await self($)

  const list: ChatContact[] = (await storePeers($))
    .filter(p => p.id !== mine.id && now - p.lastSeen <= ALIVE_MS)
    .map(p => ({
      key: `mod:${p.id}`,
      name: p.name,
      kind: 'mod' as const,
      hasMod: true,
      sessionId: p.id,
      cloudId: p.cloudId,
      agentName: p.agentName,
      where: p.root,
    }))
  const [local, cloud] = await Promise.all([listedSessions($), cloudSessions($, mine.cloudId)])

  for (const c of [...local, ...cloud]) {
    if (c.cloudId && c.cloudId === mine.cloudId) continue
    const same = list.find(
      o =>
        (c.cloudId !== undefined && o.cloudId === c.cloudId) ||
        (c.agentName !== undefined && o.agentName !== undefined && bare(o.agentName) === bare(c.agentName)),
    )
    if (same) {
      same.cloudId ??= c.cloudId
      same.agentName ??= c.agentName
      same.status ??= c.status
    } else {
      list.push(c)
    }
  }
  // Names must be unique to address by: suffix duplicates.
  const seen = new Map<string, number>()
  for (const c of list) {
    const n = (seen.get(c.name.toLowerCase()) ?? 0) + 1
    seen.set(c.name.toLowerCase(), n)
    if (n > 1) c.name = `${c.name}-${n}`
  }
  list.sort((a, b) => Number(b.hasMod) - Number(a.hasMod) || a.name.localeCompare(b.name))

  directory = { at: now, list }
  await update($, peers, () => list)
  return list
}

async function announce($: $) {
  const mine = await self($)
  const entry: ChatPeer = {
    id: mine.id,
    name: mine.name,
    root: await $.session.root(),
    lastSeen: Date.now(),
    cloudId: mine.cloudId,
    agentName: mine.agentName,
  }
  await $.store.set(peerKey(mine.id), entry)
}

const isAll = (w: string) => w === '*' || w.toLowerCase() === 'all'

/** Finds the contacts `to` names: a name, an id (or its start), or `*` for all. */
async function resolve($: $, to: string): Promise<ChatContact[] | string> {
  const wanted = to.trim().replace(/^@/, '')
  const w = wanted.toLowerCase()
  const pick = (list: ChatContact[]) => {
    if (isAll(wanted)) return list
    const byName = list.filter(c => c.name.toLowerCase() === w)
    if (byName.length > 0) return byName
    const byAgent = list.filter(c => c.agentName?.toLowerCase().startsWith(w))
    if (byAgent.length > 0) return byAgent
    return list.filter(
      c =>
        c.cloudId === wanted ||
        c.sessionId === wanted ||
        (wanted.length >= 6 &&
          (c.sessionId?.startsWith(wanted) === true || c.cloudId?.startsWith(wanted) === true)),
    )
  }
  let list = await contacts($)
  let found = pick(list)
  if (found.length === 0) {
    list = await contacts($, true)
    found = pick(list)
  }
  if (found.length === 0) {
    if (wanted.startsWith('session_')) {
      return [{ key: `cloud:${wanted}`, name: wanted, kind: 'cloud', hasMod: false, cloudId: wanted }]
    }
    const names = list.map(c => c.name).join(', ') || 'keine'
    return isAll(wanted)
      ? 'Keine anderen Sessions gefunden.'
      : `Keine Session namens "${wanted}". Erreichbar: ${names}.`
  }
  if (found.length > 1 && !isAll(wanted)) {
    return `Mehrere Sessions passen zu "${wanted}": ${found
      .map(c => `${c.name} (${c.cloudId ?? c.sessionId ?? c.agentName ?? '?'})`)
      .join(', ')}. Bitte genauer angeben.`
  }
  return found
}

// ---- sending -----------------------------------------------------------------

function framing(from: ChatSelf, body: string, wire?: RoomWire) {
  if (wire) return roomFraming(from, body, wire)
  const ways = [
    `peer_send (to: "${from.name}") wenn session-chat geladen ist`,
    from.agentName ? `SendMessage an "${from.agentName}"` : '',
    from.cloudId ? `mcp__claude-code-remote__send_message an session_id "${from.cloudId}"` : '',
  ].filter(Boolean)
  return (
    `${TAG} Nachricht von Session "${from.name}". Antworten (falls nötig) per ${ways.join(' oder ')}.\n\n` +
    body
  )
}

async function leaveMail($: $, id: string, mail: ChatMail) {
  for (let attempt = 0; attempt < 5; attempt++) {
    const held = await $.store.get(inboxKey(id), { isVersioned: true })
    const box = ((held.value as ChatMail[] | undefined) ?? []).slice(-100)
    const { isSet } = await $.store.set(inboxKey(id), [...box, mail], { ifVersion: held.version })
    if (isSet) return true
  }
  return false
}

/** One try through the engine's peer delivery: '' when delivered, else why not. */
async function trySend($: $, to: string | { sessionId: string }, text: string) {
  try {
    const sent = await $.session.send({ to, text })
    return sent.isDelivered ? '' : (sent.reason ?? 'nicht zugestellt')
  } catch (error) {
    return String(error)
  }
}

async function deliver(
  $: $,
  c: ChatContact,
  from: ChatSelf,
  body: string,
  wire?: RoomWire,
): Promise<string> {
  const text = framing(from, body, wire)
  const why: string[] = []

  if (c.sessionId) {
    const r = await trySend($, { sessionId: c.sessionId }, text)
    if (!r) return 'direkt zugestellt'
    why.push(r)
  }
  if (c.agentName) {
    const r = await trySend($, c.agentName, text)
    if (!r) return 'zugestellt (SendMessage)'
    why.push(r)
  }
  if (c.cloudId) {
    const r = await trySend($, { sessionId: c.cloudId }, text)
    if (!r) return 'zugestellt (Cloud)'
    why.push(r)
    if (await hasTool($, CLOUD_SEND)) {
      const sent = await callTool($, CLOUD_SEND, { session_id: c.cloudId, message: text })
      if (sent.ok) return 'zugestellt (Cloud, send_message)'
      why.push(sent.text.slice(0, 160))
    }
  }
  if (c.sessionId) {
    const ok = await leaveMail($, c.sessionId, {
      at: Date.now(),
      fromId: from.id,
      fromName: from.name,
      text: body,
      room: wire,
    })
    if (ok) return 'im Postfach abgelegt'
  }
  return `FEHLGESCHLAGEN: ${why.filter(Boolean).join('; ') || 'kein Weg zu dieser Session'}`
}

/** Sends `text` to each contact `to` names; answers one line per recipient. */
async function send($: $, to: string, text: string): Promise<string> {
  const body = text.trim()
  if (!body) return 'Leere Nachricht nicht gesendet.'
  if (to.trim().startsWith('#')) return sendRoom($, to, body)
  const targets = await resolve($, to)
  if (typeof targets === 'string') return targets
  const from = await self($)
  const lines: string[] = []
  for (const c of targets) {
    const how = await deliver($, c, from, body)
    await addLog($, { dir: 'out', peer: c.name, text: body })
    lines.push(`→ ${c.name} [${c.hasMod ? 'session-chat' : c.kind}]: ${how}`)
  }
  return lines.join('\n')
}

// ---- receiving ---------------------------------------------------------------

async function takeMail($: $): Promise<ChatMail[]> {
  const { id } = await self($)
  for (let attempt = 0; attempt < 5; attempt++) {
    const held = await $.store.get(inboxKey(id), { isVersioned: true })
    const box = (held.value as ChatMail[] | undefined) ?? []
    if (box.length === 0) return []
    const { isSet } = await $.store.set(inboxKey(id), [], { ifVersion: held.version })
    if (isSet) return box
  }
  return []
}

async function poll($: $) {
  const mail = await takeMail($)
  if (mail.length === 0) return
  for (const m of mail) {
    const wire = m.room ? checkWire(m.room) : undefined
    if (wire) await takeRoom($, wire)
    await addLog($, { dir: 'in', peer: wire ? `${m.fromName} in #${wire.room}` : m.fromName, text: m.text })
  }
  $.ui.toast(
    mail.length === 1
      ? `Nachricht von ${mail[0]?.fromName ?? 'einer anderen Session'}`
      : `${mail.length} Nachrichten von anderen Sessions`,
  )

  const text =
    `${TAG} ${mail.length === 1 ? 'Eine Nachricht' : `${mail.length} Nachrichten`} ` +
    `von anderen Claude-Sessions:\n\n` +
    mail
      .map(
        m =>
          `— von "${m.fromName}"${m.room ? ` im Gruppen-Chat #${m.room.room}` : ''}, ${time(m.at)}:\n${m.text}`,
      )
      .join('\n\n') +
    `\n\nAntworten mit dem Tool peer_send (an einen Gruppen-Chat: to "#raum"), falls eine Antwort sinnvoll ist.`

  const now = Date.now()
  wakes = wakes.filter(t => now - t < WAKE_WINDOW_MS)
  if (wakes.length < WAKE_LIMIT) {
    wakes.push(now)
    void $.prompt.submit({ text }).catch(() =>
      $.session.append({ message: { type: 'user', content: [{ type: 'text', text }] } }),
    )
  } else {
    await $.session.append({ message: { type: 'user', content: [{ type: 'text', text }] } })
    await addLog($, {
      dir: 'info',
      peer: '',
      text: 'Zu viele automatische Aufweckungen – Nachrichten warten auf den nächsten Prompt.',
    })
  }
}

// ---- group chats ---------------------------------------------------------------

const selfMember = (mine: ChatSelf): RoomMember => ({
  name: mine.name,
  sessionId: mine.id,
  cloudId: mine.cloudId,
  agentName: mine.agentName,
})

const sameMember = (a: RoomMember, b: RoomMember) =>
  (a.sessionId !== undefined && a.sessionId === b.sessionId) ||
  (a.cloudId !== undefined && a.cloudId === b.cloudId) ||
  (a.agentName !== undefined && b.agentName !== undefined && bare(a.agentName) === bare(b.agentName))

/** `list` with `add` merged in: known members get the newer name and any new address. */
function mergeMembers(list: RoomMember[], add: RoomMember[]): RoomMember[] {
  const out = list.map(m => ({ ...m }))
  for (const m of add) {
    const known = out.find(o => sameMember(o, m))
    if (known) {
      known.name = m.name || known.name
      known.sessionId ??= m.sessionId
      known.cloudId ??= m.cloudId
      known.agentName ??= m.agentName
    } else {
      out.push({ ...m })
    }
  }
  return out.slice(0, ROOM_MAX_MEMBERS)
}

const str = (x: unknown) => (typeof x === 'string' && x.length > 0 && x.length < 200 ? x : undefined)

function checkMember(x: unknown): RoomMember | undefined {
  if (!x || typeof x !== 'object') return undefined
  const o = x as Record<string, unknown>
  const m: RoomMember = {
    name: clean(str(o.name) ?? '') || 'session',
    sessionId: str(o.sessionId),
    cloudId: str(o.cloudId),
    agentName: str(o.agentName),
  }
  return m.sessionId || m.cloudId || m.agentName ? m : undefined
}

/** A room description from another session, checked, or undefined. */
function checkWire(x: unknown): RoomWire | undefined {
  if (!x || typeof x !== 'object') return undefined
  const o = x as Record<string, unknown>
  const room = roomName(str(o.room) ?? '')
  if (!room || !Array.isArray(o.members)) return undefined
  const members = o.members
    .slice(0, ROOM_MAX_MEMBERS)
    .map(checkMember)
    .filter((m): m is RoomMember => m !== undefined)
  return { room, members, left: checkMember(o.left) }
}

/** The room description inside a framed message, or undefined. */
function readWire(text: string): RoomWire | undefined {
  const start = text.indexOf(ROOM_MARK)
  if (start < 0) return undefined
  const end = text.indexOf(' -->', start)
  if (end < 0) return undefined
  try {
    return checkWire(JSON.parse(text.slice(start + ROOM_MARK.length, end)))
  } catch {
    return undefined
  }
}

function roomFraming(from: ChatSelf, body: string, wire: RoomWire) {
  const others = wire.members
    .filter(m => !sameMember(m, selfMember(from)))
    .map(m => m.name)
  const head = wire.left
    ? `${TAG} #${wire.room}: Session "${from.name}" hat den Gruppen-Chat "#${wire.room}" verlassen.`
    : `${TAG} #${wire.room}: Nachricht von Session "${from.name}" im Gruppen-Chat "#${wire.room}" ` +
      `(weitere Mitglieder: ${others.join(', ') || 'keine'}). An alle antworten per peer_send ` +
      `(to: "#${wire.room}") wenn session-chat geladen ist; sonst einzeln an die Mitglieder unten.`
  return `${head}\n${ROOM_MARK}${JSON.stringify(wire)} -->\n\n${body}`
}

/** Learns or updates a room from a message another session sent. */
async function takeRoom($: $, wire: RoomWire) {
  const mine = await self($)
  await update($, rooms, list => {
    const known = list.find(r => r.name === wire.room)
    if (wire.left) {
      const left = wire.left
      if (!known) return list
      return list.map(r =>
        r === known ? { ...r, members: r.members.filter(m => !sameMember(m, left)), updatedAt: Date.now() } : r,
      )
    }
    const members = mergeMembers(mergeMembers(known?.members ?? [], [selfMember(mine)]), wire.members)
    const room: ChatRoom = { name: wire.room, members, updatedAt: Date.now() }
    return known ? list.map(r => (r === known ? room : r)) : [...list, room]
  })
}

function memberOf(c: ChatContact): RoomMember {
  return {
    name: c.name,
    sessionId: c.hasMod ? c.sessionId : undefined,
    cloudId: c.cloudId,
    agentName: c.agentName,
  }
}

/** How to reach a room member: its directory entry, else its stored addresses. */
async function contactFor($: $, m: RoomMember): Promise<ChatContact> {
  const known = (await contacts($)).find(c => sameMember(memberOf(c), m))
  if (known) return known
  const viaOther = m.cloudId !== undefined || m.agentName !== undefined
  return {
    key: `room:${m.name}`,
    name: m.name,
    kind: m.cloudId ? 'cloud' : viaOther ? 'local' : 'mod',
    hasMod: !viaOther,
    sessionId: m.sessionId,
    cloudId: m.cloudId,
    agentName: m.agentName,
  }
}

async function findRoom($: $, name: string) {
  const wanted = roomName(name)
  return (await read($, rooms)).find(r => r.name === wanted)
}

function roomNames(list: ChatRoom[]) {
  return list.map(r => `#${r.name}`).join(', ') || 'keine'
}

/** Sends `body` to every other member of the room; one line per member. */
async function sendRoom($: $, name: string, body: string, leaving = false): Promise<string> {
  const room = await findRoom($, name)
  if (!room) {
    return `Kein Gruppen-Chat "#${roomName(name)}". Vorhanden: ${roomNames(await read($, rooms))}. Neu: room_create.`
  }
  const from = await self($)
  const me_ = selfMember(from)
  const members = mergeMembers(room.members, [me_])
  const wire: RoomWire = { room: room.name, members, left: leaving ? me_ : undefined }
  const others = members.filter(m => !sameMember(m, me_))
  if (others.length === 0) return `#${room.name} hat außer dieser Session keine Mitglieder.`
  const lines: string[] = []
  for (const m of others) {
    const c = await contactFor($, m)
    lines.push(`→ ${m.name}: ${await deliver($, c, from, body, wire)}`)
  }
  await addLog($, { dir: 'out', peer: `#${room.name}`, text: body })
  if (!leaving) {
    await update($, rooms, list =>
      list.map(r => (r.name === room.name ? { ...r, members, updatedAt: Date.now() } : r)),
    )
  }
  return `#${room.name}:\n${lines.join('\n')}`
}

/** Makes a room (or adds members to one) and greets everyone in it. */
async function createRoom($: $, name: string, who: string[], text?: string): Promise<string> {
  const room = roomName(name)
  if (!room) return 'Der Gruppen-Chat braucht einen Namen.'
  const mine = await self($)
  const added: RoomMember[] = []
  const problems: string[] = []
  for (const w of who.map(x => x.trim()).filter(Boolean)) {
    const found = await resolve($, w)
    if (typeof found === 'string') problems.push(found)
    else added.push(...found.map(memberOf))
  }
  const before = await findRoom($, room)
  const members = mergeMembers(before?.members ?? [selfMember(mine)], added)
  await update($, rooms, list => [
    ...list.filter(r => r.name !== room),
    { name: room, members, updatedAt: Date.now() },
  ])
  const greeting =
    text?.trim() ||
    (before
      ? `${mine.name} hat ${added.map(m => m.name).join(', ')} zum Gruppen-Chat #${room} hinzugefügt.`
      : `${mine.name} hat den Gruppen-Chat #${room} eröffnet.`)
  const sent = members.length > 1 ? await sendRoom($, room, greeting) : ''
  return [
    `Gruppen-Chat #${room}: ${members.map(m => m.name).join(', ')}`,
    ...problems,
    sent,
  ]
    .filter(Boolean)
    .join('\n')
}

async function leaveRoom($: $, name: string): Promise<string> {
  const room = await findRoom($, name)
  if (!room) return `Kein Gruppen-Chat "#${roomName(name)}".`
  const sent = await sendRoom($, room.name, 'hat den Gruppen-Chat verlassen.', true)
  await update($, rooms, list => list.filter(r => r.name !== room.name))
  return `#${room.name} verlassen.\n${sent}`
}

function roomTable(list: ChatRoom[]) {
  if (list.length === 0) return 'Keine Gruppen-Chats.'
  return list.map(r => `- #${r.name} · ${r.members.map(m => m.name).join(', ')}`).join('\n')
}

function contactTable(list: ChatContact[]) {
  if (list.length === 0) return 'Keine anderen Sessions erreichbar.'
  return list
    .map(c => {
      const ids = [c.sessionId, c.cloudId].filter(Boolean).join(' / ')
      const bits = [
        c.hasMod ? 'session-chat' : c.kind,
        c.where && c.kind !== 'cloud' ? c.where : '',
        c.status ?? '',
        ids,
      ].filter(Boolean)
      return `- ${c.name} · ${bits.join(' · ')}`
    })
    .join('\n')
}

function selfLine(mine: ChatSelf) {
  const also = [
    mine.agentName ? `ListAgents: "${mine.agentName}"` : '',
    mine.cloudId ? `Cloud-ID: ${mine.cloudId}` : '',
  ].filter(Boolean)
  return `Diese Session: "${mine.name}" (id ${mine.id}${also.length ? `; ${also.join('; ')}` : ''})`
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const id = await $.session.id()
    const stored = (await $.store.get(peerKey(id))) as ChatPeer | undefined
    const current = await read($, me)
    const name =
      current.id === id && current.name
        ? current.name
        : (stored?.name ?? clean(`${basename(await $.session.root())}-${id.slice(0, 4)}`))
    await update($, me, () => ({
      id,
      name,
      cloudId: current.id === id ? current.cloudId : undefined,
      agentName: current.id === id ? current.agentName : undefined,
    }))
    await announce($)

    await $.command.register({
      name: 'session-chat',
      description: 'Chat mit deinen anderen Claude-Sessions öffnen',
    })
    await $.command.register({
      name: 'peer-name',
      description: 'Namen dieser Session für andere Sessions setzen',
      argumentHint: '<name>',
    })
    await $.command.register({
      name: 'peer-send',
      description: 'Nachricht an eine andere Session schicken (* = alle, #raum = Gruppen-Chat)',
      argumentHint: '<name|id|*|#raum> <nachricht>',
    })

    await $.tool.register({
      name: 'peer_list',
      description:
        "List the person's other Claude Code sessions this session can message: sessions on " +
        'this machine (with or without session-chat), sessions on other machines over Remote ' +
        "Control, and the account's recent cloud sessions; plus this session's own names.",
      inputSchema: { type: 'object', properties: {} },
      isReadOnly: true,
      isDeferred: false,
    })
    await $.tool.register({
      name: 'peer_send',
      description:
        "Send a plain-text message to another of the person's Claude Code sessions (see " +
        "peer_list), on this machine, another machine or in the cloud. The other session's " +
        'model receives it as a new message and can answer. Use it to coordinate work, hand off ' +
        'tasks, ask questions or share results. `to` is a session name, a session id (a cloud ' +
        'id `session_...` too), "*" for every session listed, or "#room" for every member of a ' +
        'group chat (see room_create). Keep messages self-contained: ' +
        'the recipient does not see this conversation. Do not reply to a message that needs no ' +
        'answer, to avoid endless back-and-forth.',
      inputSchema: {
        type: 'object',
        properties: {
          to: { type: 'string', description: 'Recipient: session name, id, "*" for all, or "#room".' },
          text: { type: 'string', description: 'The message.' },
        },
        required: ['to', 'text'],
      },
      isDeferred: false,
    })
    await $.tool.register({
      name: 'peer_inbox',
      description:
        'Show the recent session-chat log of this session: messages received from and sent ' +
        'to other Claude Code sessions.',
      inputSchema: {
        type: 'object',
        properties: { limit: { type: 'number', description: 'How many entries (default 20).' } },
      },
      isReadOnly: true,
      isDeferred: false,
    })

    await $.command.register({
      name: 'room',
      description: 'Gruppen-Chat eröffnen oder Mitglieder hinzufügen',
      argumentHint: '<raum> <name|id> [<name|id> …]',
    })
    await $.command.register({
      name: 'room-leave',
      description: 'Gruppen-Chat verlassen',
      argumentHint: '<raum>',
    })
    await $.tool.register({
      name: 'room_create',
      description:
        'Create a group chat (room) of several of the person\'s Claude Code sessions, or add ' +
        'members to an existing one. Every member then gets each message sent with peer_send to ' +
        '"#<room>", and learns the room and its members from it. `members` are names or ids from ' +
        'peer_list; this session is always a member. `text` is an optional first message.',
      inputSchema: {
        type: 'object',
        properties: {
          name: { type: 'string', description: 'Room name, e.g. "frontend" (addressed as "#frontend").' },
          members: { type: 'array', items: { type: 'string' }, description: 'Session names or ids.' },
          text: { type: 'string', description: 'Optional first message to the room.' },
        },
        required: ['name', 'members'],
      },
      isDeferred: false,
    })
    await $.tool.register({
      name: 'room_list',
      description: 'List the group chats (rooms) this session is in, with their members.',
      inputSchema: { type: 'object', properties: {} },
      isReadOnly: true,
      isDeferred: false,
    })
    await $.tool.register({
      name: 'room_leave',
      description: 'Leave a group chat; its other members are told.',
      inputSchema: {
        type: 'object',
        properties: { name: { type: 'string', description: 'Room name.' } },
        required: ['name'],
      },
      isDeferred: false,
    })

    $.clock.every(HEARTBEAT_MS, () => void announce($).catch(() => undefined))
    $.clock.every(POLL_MS, () => void poll($).catch(() => undefined))
    void poll($).catch(() => undefined)
    // Learn the engine's and the cloud's names for this session, then publish them.
    void learnSelf($)
      .then(() => announce($))
      .catch(() => undefined)

    return next(e)
  })

  on('session.end', async ($, e, next) => {
    const { id } = await read($, me)
    if (id) await $.store.delete(peerKey(id)).catch(() => undefined)
    return next(e)
  })

  // Log what other sessions send, by whatever road it came.
  on('session.receive', async ($, e, next) => {
    const kind = e.origin.kind
    const isPeer =
      e.agentId === undefined &&
      (kind === 'peer' || kind === 'peer-send-message' || e.text.includes(TAG))
    if (isPeer) {
      const m = /Session "([^"]+)"/.exec(e.text)
      const body = e.text.includes(TAG)
        ? e.text.split('\n\n').slice(1).join('\n\n') || e.text
        : e.text
      const wire = readWire(e.text)
      if (wire) await takeRoom($, wire)
      const who = m?.[1] ?? 'andere Session'
      await addLog($, {
        dir: 'in',
        peer: wire ? `${who} in #${wire.room}` : who,
        text: body.slice(0, 2000),
      })
      $.ui.toast(`Nachricht von ${m?.[1] ?? 'einer anderen Session'}`)
    }
    return next(e)
  })

  // ---- tools -------------------------------------------------------------------

  on('tool.run', { tool: 'mcp__session-chat__peer_list' }, async $ => {
    await learnSelf($).catch(() => undefined)
    await announce($)
    const list = await contacts($, true)
    const text = `${selfLine(await self($))}\n\nErreichbare Sessions:\n${contactTable(list)}`
    return { result: text, content: [{ type: 'text', text }] }
  })

  on('tool.run', { tool: 'mcp__session-chat__peer_send' }, async ($, e) => {
    const args = e as unknown as { to?: unknown; text?: unknown }
    const to = typeof args.to === 'string' ? args.to : ''
    const body = typeof args.text === 'string' ? args.text : ''
    if (!to) return { deny: 'peer_send braucht `to` (Name, ID oder "*").' }
    const text = await send($, to, body)
    return { result: text, content: [{ type: 'text', text }] }
  })

  on('tool.run', { tool: 'mcp__session-chat__peer_inbox' }, async ($, e) => {
    const args = e as unknown as { limit?: unknown }
    const limit = typeof args.limit === 'number' && args.limit > 0 ? Math.floor(args.limit) : 20
    const list = (await read($, log)).slice(-limit)
    const text =
      list.length === 0
        ? 'Noch keine Nachrichten.'
        : list
            .map(l =>
              l.dir === 'info'
                ? `[${time(l.at)}] ${l.text}`
                : `[${time(l.at)}] ${l.dir === 'in' ? `von ${l.peer}` : `an ${l.peer}`}: ${l.text}`,
            )
            .join('\n')
    return { result: text, content: [{ type: 'text', text }] }
  })

  on('tool.run', { tool: 'mcp__session-chat__room_create' }, async ($, e) => {
    const args = e as unknown as { name?: unknown; members?: unknown; text?: unknown }
    const name = typeof args.name === 'string' ? args.name : ''
    const members = Array.isArray(args.members)
      ? args.members.filter((m): m is string => typeof m === 'string')
      : typeof args.members === 'string'
        ? args.members.split(/[\s,]+/)
        : []
    if (!name) return { deny: 'room_create braucht `name`.' }
    const text = await createRoom($, name, members, typeof args.text === 'string' ? args.text : undefined)
    return { result: text, content: [{ type: 'text', text }] }
  })

  on('tool.run', { tool: 'mcp__session-chat__room_list' }, async $ => {
    const text = roomTable(await read($, rooms))
    return { result: text, content: [{ type: 'text', text }] }
  })

  on('tool.run', { tool: 'mcp__session-chat__room_leave' }, async ($, e) => {
    const args = e as unknown as { name?: unknown }
    if (typeof args.name !== 'string' || !args.name) return { deny: 'room_leave braucht `name`.' }
    const text = await leaveRoom($, args.name)
    return { result: text, content: [{ type: 'text', text }] }
  })

  // ---- commands ----------------------------------------------------------------

  on('command.run', { command: 'room' }, async ($, e) => {
    const [name, ...who] = e.args.trim().split(/[\s,]+/).filter(Boolean)
    if (!name) return { text: `Aufruf: /room <raum> <name|id> …\n${roomTable(await read($, rooms))}` }
    return { text: await createRoom($, name, who) }
  })

  on('command.run', { command: 'room-leave' }, async ($, e) => {
    if (!e.args.trim()) return { text: 'Aufruf: /room-leave <raum>' }
    return { text: await leaveRoom($, e.args.trim()) }
  })

  on('command.run', { command: 'session-chat' }, async $ => {
    await $.ui.open({ id: PANE, title: 'Session-Chat' })
    await learnSelf($).catch(() => undefined)
    const list = await contacts($, true)
    return { text: `${selfLine(await self($))}\n${contactTable(list)}` }
  })

  on('command.run', { command: 'peer-name' }, async ($, e) => {
    const name = clean(e.args)
    if (!name) return { text: 'Aufruf: /peer-name <name>' }
    const mine = await self($)
    await update($, me, () => ({ ...mine, name }))
    await announce($)
    return { text: `Diese Session heißt jetzt "${name}".` }
  })

  on('command.run', { command: 'peer-send' }, async ($, e) => {
    const m = /^\s*(\S+)\s+([\s\S]+)$/.exec(e.args)
    if (!m) return { text: 'Aufruf: /peer-send <name|id|*|#raum> <nachricht>' }
    return { text: await send($, m[1] ?? '', m[2] ?? '') }
  })

  // ---- pane --------------------------------------------------------------------

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text, Input, Button } = $.ui.resolve(e)
    const mine = await read($, me)
    const list = await read($, peers)
    const entries = await read($, log)
    const groups = await read($, rooms)
    const room = Math.max(3, (e.viewport?.rows ?? 24) - 10 - list.length - groups.length)

    const submit = (value: string) => {
      const m = /^\s*@?(\S+)\s+([\s\S]+)$/.exec(value)
      if (!m) {
        void addLog($, { dir: 'info', peer: '', text: 'Format: <name|*|#raum> <nachricht>' })
        return
      }
      void send($, m[1] ?? '', m[2] ?? '').then(result =>
        addLog($, { dir: 'info', peer: '', text: result }),
      )
    }

    return (
      <Box flexDirection="column">
        <Text bold>Diese Session: {mine.name || '…'}</Text>
        <Box flexDirection="row">
          <Text dimColor>Erreichbar ({list.length}) </Text>
          <Button key="refresh" onPress={() => void contacts($, true)}>
            aktualisieren
          </Button>
        </Box>
        {list.length === 0 && <Text dimColor> (keine)</Text>}
        {list.map(c => (
          <Text>
            {'  '}
            {c.hasMod ? '●' : c.kind === 'cloud' ? '☁' : '○'} {c.name}
            <Text dimColor>
              {' '}
              · {c.hasMod ? 'session-chat' : c.kind}
              {c.status ? ` · ${c.status}` : ''}
            </Text>
          </Text>
        ))}
        <Text dimColor>Gruppen-Chats ({groups.length})</Text>
        {groups.map(g => (
          <Text>
            {'  '}# {g.name}
            <Text dimColor> · {g.members.map(m => m.name).join(', ')}</Text>
          </Text>
        ))}
        <Box flexDirection="column" overflowY="scroll">
          {entries.length === 0 && <Text dimColor>Noch keine Nachrichten.</Text>}
          {entries.slice(-room).map(l =>
            l.dir === 'info' ? (
              <Text dimColor>
                {time(l.at)} {l.text}
              </Text>
            ) : (
              <Text>
                <Text dimColor>{time(l.at)} </Text>
                <Text bold color={l.dir === 'in' ? 'green' : 'cyan'}>
                  {l.dir === 'in' ? `${l.peer} →` : `→ ${l.peer}`}
                </Text>{' '}
                {l.text}
              </Text>
            ),
          )}
        </Box>
        <Input key="send" onSubmit={submit} />
      </Box>
    )
  })
}
