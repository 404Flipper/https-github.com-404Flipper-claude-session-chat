# session-chat

Lässt alle deine Claude-Code-Sessions einander finden und sich Nachrichten schicken – auf demselben Rechner, auf anderen Rechnern (Remote Control) und in der Cloud.

## Wie Sessions gefunden werden
Die Mod führt drei Quellen zu einem Verzeichnis zusammen:
- **session-chat-Sessions** auf diesem Rechner (gemeinsamer Speicher der Mod, Heartbeat alle 15 s),
- **alle Sessions, die Claudes `ListAgents` kennt** – lokal und über Remote Control, auch ohne die Mod,
- **deine Cloud-Sessions** der letzten 3 Tage über `list_sessions` von claude-code-remote (wo dieses Tool verfügbar ist, z. B. in Cloud-Sessions).

## Wie Nachrichten zugestellt werden
Der Reihe nach, bis einer klappt: Claudes eingebaute Peer-Zustellung (per Session-ID, per ListAgents-Name, per Cloud-ID), dann `send_message` von claude-code-remote, zuletzt das Postfach im gemeinsamen Speicher (nur lokal). Jede Nachricht sagt der Empfängerin, wie sie antworten kann – auch wenn dort die Mod nicht läuft.
Schutz gegen Endlos-Pingpong: höchstens 12 automatische Aufweckungen über das Postfach in 10 Minuten.

## Gruppen-Chats
Mehrere Sessions lassen sich zu einem Gruppen-Chat (Raum) zusammenfassen: Eine Nachricht an `#raum` geht an alle Mitglieder, auf denselben Wegen wie eine Einzelnachricht. Jede Raum-Nachricht trägt den Namen des Raums und die Mitgliederliste mit allen Adressen mit – wer sie bekommt, kennt den Raum damit automatisch und kann allen antworten (mit session-chat per `peer_send` an `#raum`, ohne die Mod einzeln an die mitgelieferten Adressen). Wer einen Raum verlässt, wird bei den anderen ausgetragen.

## Für das Modell
- `peer_list` – erreichbare Sessions anzeigen
- `peer_send` – `{ to: "<name|id|session_…|*|#raum>", text }`
- `peer_inbox` – Verlauf
- `room_create` – `{ name, members: ["<name|id>", …], text? }` Gruppen-Chat eröffnen oder Mitglieder hinzufügen
- `room_list` – Gruppen-Chats und ihre Mitglieder
- `room_leave` – `{ name }`

## Für dich
- `/session-chat` – Chat-Pane öffnen (Eingabe: `<name|*|#raum> <nachricht>`)
- `/peer-name <name>` – Namen dieser Session setzen
- `/peer-send <name|id|*|#raum> <nachricht>`
- `/room <raum> <name|id> …` – Gruppen-Chat eröffnen oder erweitern
- `/room-leave <raum>`

## Installieren

Am Prompt einer Terminal-Session:

```
/plugin install session-chat --marketplace 404Flipper/claude-session-chat
```

Danach `y` (Marketplace hinzufügen) und den Scope **user** wählen – dann ist die Mod in jeder Session auf diesem Rechner aktiv.

Aus einer Shell:

```
claude plugin install session-chat --marketplace 404Flipper/claude-session-chat
```

In der Desktop-App: + neben dem Eingabefeld → Plugins → Add marketplace mit `404Flipper/claude-session-chat` → Add plugin.

Ein privates Repository installiert sich nur, wenn dein Rechner schon Zugangsdaten für github.com hat (SSH-Schlüssel oder `gh auth login` und `gh auth setup-git`).
