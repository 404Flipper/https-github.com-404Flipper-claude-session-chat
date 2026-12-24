# Safari-Skript: YouTube-Pads auf iPhone und iPad faden

Experiment. iOS ignoriert die Lautstärke von Videos. Dieses Skript leitet den Ton im YouTube-Player durch einen eigenen Regler, den die App steuert. Ob iOS den Ton dafür herausgibt, zeigt erst der Versuch auf dem Gerät.

## Einrichten (iOS 15.1 oder neuer)

1. Kostenlose App **Userscripts** (von Justin Wasack) aus dem App Store laden und einmal öffnen.
2. **Einstellungen → Safari → Erweiterungen → Userscripts** einschalten. Auf iOS 18 und neuer liegt Safari unter **Einstellungen → Apps**.
3. In Safari diese Adresse öffnen:
   `https://404flipper.github.io/https-github.com-404Flipper-claude-session-chat/safari/soundboard-fader.user.js`
4. In der Adresszeile auf das Symbol links tippen, **Userscripts** wählen, den Zugriff erlauben und die Installation bestätigen.
5. In Safari `https://www.youtube-nocookie.com/embed/jNQXAC9IVRw` öffnen, wieder **Userscripts** antippen und **Immer erlauben** wählen, nur für diese Website.

## Benutzen

1. Die App in **Safari** öffnen, nicht über das Symbol auf dem Home-Bildschirm.
2. Ein YouTube-Pad starten und nach jedem Neuladen einmal **direkt ins Video** tippen.
3. Steht auf dem Pad „Läuft, Safari-Skript regelt“, übernimmt das Skript den Fade.

| Anzeige auf dem Pad | Bedeutung |
|---|---|
| Läuft | Das Skript ist nicht aktiv. Schritte 2, 4 und 5 prüfen. Hilft das nicht, Userscripts testweise für alle Websites erlauben. |
| Läuft. Für den Fade einmal ins Video tippen | Skript bereit, die Berührung im Video fehlt noch |
| Läuft, Safari-Skript regelt | Der Fade läuft über das Skript |
| Skript bekommt keinen Ton | iOS gibt den Ton nicht heraus. Skript ausschalten und neu laden, dann spielt das Video wieder normal. |

## Entfernen

Skript in Userscripts ausschalten oder die Erweiterung in den Safari-Einstellungen deaktivieren.
