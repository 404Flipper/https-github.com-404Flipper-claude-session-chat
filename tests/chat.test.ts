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
