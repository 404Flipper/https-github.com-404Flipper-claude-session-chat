/** A session that runs session-chat, as it announces itself in the shared store. */
export type ChatPeer = {
  id: string
  name: string
  root: string
  lastSeen: number
  /** Its cloud or Remote Control id (`session_...`), when it has one. */
  cloudId?: string
  /** The name the engine's ListAgents shows it under, when known. */
  agentName?: string
}

/**
 * One session this session can reach, from any source:
 * `mod` (runs session-chat on this machine), `local` (any session ListAgents
 * lists: on this machine or over Remote Control), `cloud` (a cloud session of
 * the account, from claude-code-remote's list_sessions).
 */
export type ChatContact = {
  key: string
  name: string
  kind: 'mod' | 'local' | 'cloud'
  hasMod: boolean
  /** Local session id, for a `mod` contact. */
  sessionId?: string
  /** Cloud or Remote Control id (`session_...`). */
  cloudId?: string
  /** The name to address it by through SendMessage / ListAgents. */
  agentName?: string
  where?: string
  status?: string
}

/** One line of this session's chat log. */
export type ChatEntry = {
  at: number
  dir: 'in' | 'out' | 'info'
  peer: string
  text: string
}

/** A message left in a peer's mailbox when direct delivery is not possible. */
export type ChatMail = {
  at: number
  fromId: string
  fromName: string
  text: string
}

/** How this session is known to the others. */
export type ChatSelf = {
  id: string
  name: string
  cloudId?: string
  agentName?: string
}

declare module 'claude-code' {
  interface PluginState {
    'session-chat': {
      log: Shaped<ChatEntry[]>
      peers: Shaped<ChatContact[]>
      me: Shaped<ChatSelf>
    }
  }
}
