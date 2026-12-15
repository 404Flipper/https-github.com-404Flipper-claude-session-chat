import { expect, mock, test } from 'claude-code/testing'

const ME = 'aaaaaaaa-1111-2222-3333-444444444444'
const BOB = 'bbbbbbbb-1111-2222-3333-444444444444'

test('peer_send falls back to the mailbox and the recipient picks it up', async ($, on) => {
  const clock = mock.clock(on, { now: Date.now() })
  const now = Date.now()
  mock.store(on, {
    [`peer:${BOB}`]: { id: BOB, name: 'bob', root: '/b', lastSeen: now },
    [`inbox:${ME}`]: [{ at: now, fromId: BOB, fromName: 'bob', text: 'Antwort' }],
  })
  const prompts: string[] = []
  on('prompt.submit', (_, e) => {
    prompts.push(e.text)
    return { text: e.text }
  })
  on('session.id', () => ({ value: ME }))
  on('session.root', () => ({ value: '/work/alpha' }))
  on('command.register', (_, e) => ({ value: { command: e.name } }))
  on('tool.register', (_, e) => ({ value: { tool: `mcp__session-chat__${e.name}` } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('ui.toast', () => ({ value: undefined }))
  // The engine's directories: one session on this machine without the mod,
  // and one cloud session.
  on('tool.list', () => ({
    value: [
      { name: 'ListAgents', description: '', mcp: false },
      { name: 'mcp__claude-code-remote__list_sessions', description: '', mcp: true },
      { name: 'mcp__claude-code-remote__send_message', description: '', mcp: true },
    ],
  }))
  const cloudSent: string[] = []
  on('tool.call', (_, e) => {
    const t = String(e.tool)
    if (t === 'ListAgents') {
      return {
        result: {
          listing: 'This session is alpha [aaaaaa] — the name other sessions use',
          sections: [{ kind: 'sessions', total: 1, rows: [{ name: 'carol', ref: 'cc1234' }] }],
        },
      }
    }
    if (t === 'mcp__claude-code-remote__list_sessions') {
      return {
        result: JSON.stringify({
          ccr: { data: [{ id: 'session_CLOUD1', title: 'Cloud Worker', session_status: 'SESSION_STATUS_RUNNING', updated_at: new Date().toISOString(), status_bucket: 'SESSION_STATUS_BUCKET_WORKING' }] },
        }),
      }
    }
    if (t === 'mcp__claude-code-remote__send_message') {
      cloudSent.push(String((e as Record<string, unknown>).session_id))
      return { result: 'delivered' }
    }
    return { deny: 'unexpected tool ' + t }
  })
  const sent: string[] = []
  on('session.send', (_, e) => {
    sent.push(e.text)
    return { isDelivered: false, reason: 'not reachable' }
  })

  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })

  const list = await $.tool.call({ tool: 'mcp__session-chat__peer_list' })
  expect(String(list.result)).toContain('bob')
  expect(String(list.result)).toContain('alpha-aaaa')
  expect(String(list.result)).toContain('carol')
  expect(String(list.result)).toContain('Cloud-Worker')

  const ran = await $.tool.call({ tool: 'mcp__session-chat__peer_send', to: 'bob', text: 'Hallo Bob' })
  expect(String(ran.result)).toContain('im Postfach abgelegt')
  expect(sent.length).toBe(1)

  const log = await $.tool.call({ tool: 'mcp__session-chat__peer_inbox' })
  expect(String(log.result)).toContain('an bob: Hallo Bob')
  expect(String(log.result)).toContain('von bob: Antwort')

  // A session on this machine without the mod, through SendMessage.
  const toCarol = await $.tool.call({ tool: 'mcp__session-chat__peer_send', to: 'carol', text: 'x' })
  expect(sent.length).toBe(2)
  expect(String(toCarol.result)).toContain('carol')

  // A cloud session: engine delivery refused, so claude-code-remote's send_message.
  const toCloud = await $.tool.call({ tool: 'mcp__session-chat__peer_send', to: 'Cloud-Worker', text: 'y' })
  expect(String(toCloud.result)).toContain('send_message')
  expect(cloudSent).toEqual(['session_CLOUD1'])

  const unknown = await $.tool.call({ tool: 'mcp__session-chat__peer_send', to: 'dave', text: 'x' })
  expect(String(unknown.result)).toContain('Keine Session namens')

  // The mailbox was handed to the model as a prompt at start, and emptied.
  expect(prompts.join('')).toContain('Antwort')
  await clock.advance(3_500)
  expect(prompts.length).toBe(1)
})

test('group chats: create, send to every member, learn a room from a message, leave', async ($, on) => {
  const clock = mock.clock(on, { now: Date.now() })
  const now = Date.now()
  mock.store(on, {
    [`peer:${BOB}`]: { id: BOB, name: 'bob', root: '/b', lastSeen: now },
    // A message from bob for a room this session does not know yet.
    [`inbox:${ME}`]: [
      {
        at: now,
        fromId: BOB,
        fromName: 'bob',
        text: 'Willkommen',
        room: {
          room: 'design',
          members: [
            { name: 'bob', sessionId: BOB },
            { name: 'eve', cloudId: 'session_EVE' },
          ],
        },
      },
    ],
  })
  const prompts: string[] = []
  on('prompt.submit', (_, e) => {
    prompts.push(e.text)
    return { text: e.text }
  })
  on('session.id', () => ({ value: ME }))
  on('session.root', () => ({ value: '/work/alpha' }))
  on('command.register', (_, e) => ({ value: { command: e.name } }))
  on('tool.register', (_, e) => ({ value: { tool: `mcp__session-chat__${e.name}` } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  on('ui.toast', () => ({ value: undefined }))
  on('tool.list', () => ({
    value: [
      { name: 'mcp__claude-code-remote__list_sessions', description: '', mcp: true },
      { name: 'mcp__claude-code-remote__send_message', description: '', mcp: true },
    ],
  }))
  const cloudSent: { id: string; text: string }[] = []
  on('tool.call', (_, e) => {
    const t = String(e.tool)
    const a = e as Record<string, unknown>
    if (t === 'mcp__claude-code-remote__list_sessions') {
      return {
        result: JSON.stringify({
          ccr: { data: [{ id: 'session_CLOUD1', title: 'Cloud Worker', updated_at: new Date().toISOString() }] },
        }),
      }
    }
    if (t === 'mcp__claude-code-remote__send_message') {
      cloudSent.push({ id: String(a.session_id), text: String(a.message) })
      return { result: 'delivered' }
    }
    return { deny: 'unexpected tool ' + t }
  })
  const toBob: string[] = []
  on('session.send', (_, e) => {
    if (e.to === BOB) toBob.push(e.text)
    return { isDelivered: false, reason: 'not reachable' }
  })

  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })

  // The room bob wrote from was learned from the mailbox.
  await clock.advance(3_500)
  let rooms = await $.tool.call({ tool: 'mcp__session-chat__room_list' })
  expect(String(rooms.result)).toContain('#design')
  expect(String(rooms.result)).toContain('eve')
  expect(prompts.join('')).toContain('Gruppen-Chat #design')

  // A new room with bob (mailbox) and a cloud session (send_message).
  const made = await $.tool.call({
    tool: 'mcp__session-chat__room_create',
    name: 'Team',
    members: ['bob', 'Cloud-Worker'],
  })
  expect(String(made.result)).toContain('#team')
  expect(String(made.result)).toContain('im Postfach abgelegt')
  expect(cloudSent.map(c => c.id)).toEqual(['session_CLOUD1'])
  expect(cloudSent[0]?.text).toContain('<!--session-chat-room ')
  expect(cloudSent[0]?.text).toContain('peer_send (to: "#team")')

  // peer_send to "#team" reaches both again.
  const sent = await $.tool.call({ tool: 'mcp__session-chat__peer_send', to: '#team', text: 'Status?' })
  expect(String(sent.result)).toContain('bob')
  expect(String(sent.result)).toContain('Cloud-Worker')
  expect(cloudSent.length).toBe(2)
  expect(toBob.length).toBe(2)
  expect(toBob[0]).toContain('hat den Gruppen-Chat #team eröffnet.')
  expect(toBob[1]).toContain('"room":"team"')
  expect(toBob[1]).toContain('Status?')

  // Replying to the design room reaches eve over the cloud with the addresses bob gave.
  await $.tool.call({ tool: 'mcp__session-chat__peer_send', to: '#design', text: 'Hallo' })
  expect(cloudSent.at(-1)?.id).toBe('session_EVE')

  const unknown = await $.tool.call({ tool: 'mcp__session-chat__peer_send', to: '#nix', text: 'x' })
  expect(String(unknown.result)).toContain('Kein Gruppen-Chat')

  const left = await $.tool.call({ tool: 'mcp__session-chat__room_leave', name: 'team' })
  expect(String(left.result)).toContain('verlassen')
  expect(cloudSent.at(-1)?.text).toContain('verlassen')
  rooms = await $.tool.call({ tool: 'mcp__session-chat__room_list' })
  expect(String(rooms.result)).not.toContain('#team')
})
