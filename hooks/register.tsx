import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { ChatContact, ChatEntry, ChatMail, ChatPeer, ChatSelf } from '../types'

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
const me = atom({ plugin: 'session-chat', key: 'me' } as const, { id: '', name: '' } as ChatSelf, {
  shape: 'me-2',
})

const peerKey = (id: string) => `peer:${id}`
const inboxKey = (id: string) => `inbox:${id}`

// Module variables start over at each reload.
let wakes: number[] = []
let directory: { at: number; list: ChatContact[] } | undefined
let toolNames: Set<string> | undefined
let toolNamesAt = 0

const basename = (path: string) => path.split(/[\\/]/).filter(Boolean).pop() ?? 'session'

const clean = (name: string) =>
  name
    .trim()
    .replace(/\s+/g, '-')
    .replace(/[^\p{L}\p{N}._-]/gu, '')
    .slice(0, 40)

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
// Tolerates text around it, such as an envelope the host wraps a result in.
function parseJson(text: string): unknown {
  const end = text.lastIndexOf('}')
  for (let start = text.indexOf('{'); start >= 0 && start < end; start = text.indexOf('{', start + 1)) {
    try {
      return JSON.parse(text.slice(start, end + 1))
    } catch {
      // try the next opening brace
    }
  }
  return undefined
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

// Tools (MCP servers above all) can connect after the session starts, so the
// list is read again when it is old or lacks the tool asked for.
async function hasTool($: $, name: string) {
  const now = Date.now()
  if (!toolNames || !toolNames.has(name) || now - toolNamesAt > 30_000) {
    try {
      toolNames = new Set((await $.tool.list()).map(t => t.name))
      toolNamesAt = now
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
    // "This session is <name> — the name …" or "This session is <id>. Other …"
    const m = /This session is (.+?)(?: [—-] the name|\. Other sessions)/.exec(listed.text)
    const named = m?.[1]?.trim()
    if (named && !named.startsWith('session_')) agentName = named
    else if (named && !cloudId) cloudId = named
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

  const bare = (name?: string) => name?.split(' [')[0]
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

function framing(from: ChatSelf, body: string) {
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

async function deliver($: $, c: ChatContact, from: ChatSelf, body: string): Promise<string> {
  const text = framing(from, body)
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
    })
    if (ok) return 'im Postfach abgelegt'
  }
  return `FEHLGESCHLAGEN: ${why.filter(Boolean).join('; ') || 'kein Weg zu dieser Session'}`
}

/** Sends `text` to each contact `to` names; answers one line per recipient. */
async function send($: $, to: string, text: string): Promise<string> {
  const body = text.trim()
  if (!body) return 'Leere Nachricht nicht gesendet.'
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
  for (const m of mail) await addLog($, { dir: 'in', peer: m.fromName, text: m.text })
  $.ui.toast(
    mail.length === 1
      ? `Nachricht von ${mail[0]?.fromName ?? 'einer anderen Session'}`
      : `${mail.length} Nachrichten von anderen Sessions`,
  )

  const text =
    `${TAG} ${mail.length === 1 ? 'Eine Nachricht' : `${mail.length} Nachrichten`} ` +
    `von anderen Claude-Sessions:\n\n` +
    mail.map(m => `— von "${m.fromName}", ${time(m.at)}:\n${m.text}`).join('\n\n') +
    `\n\nAntworten mit dem Tool peer_send, falls eine Antwort sinnvoll ist.`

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
      description: 'Nachricht an eine andere Session schicken (* = alle)',
      argumentHint: '<name|id|*> <nachricht>',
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
        'id `session_...` too), or "*" for every session listed. Keep messages self-contained: ' +
        'the recipient does not see this conversation. Do not reply to a message that needs no ' +
        'answer, to avoid endless back-and-forth.',
      inputSchema: {
        type: 'object',
        properties: {
          to: { type: 'string', description: 'Recipient: session name, id, or "*" for all.' },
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
      await addLog($, { dir: 'in', peer: m?.[1] ?? 'andere Session', text: body.slice(0, 2000) })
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

  // ---- commands ----------------------------------------------------------------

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
    if (!m) return { text: 'Aufruf: /peer-send <name|id|*> <nachricht>' }
    return { text: await send($, m[1] ?? '', m[2] ?? '') }
  })

  // ---- pane --------------------------------------------------------------------

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e) => {
    const { Box, Text, Input, Button } = $.ui.resolve(e)
    const mine = await read($, me)
    const list = await read($, peers)
    const entries = await read($, log)
    const room = Math.max(3, (e.viewport?.rows ?? 24) - 9 - list.length)

    const submit = (value: string) => {
      const m = /^\s*@?(\S+)\s+([\s\S]+)$/.exec(value)
      if (!m) {
        void addLog($, { dir: 'info', peer: '', text: 'Format: <name|*> <nachricht>' })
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
