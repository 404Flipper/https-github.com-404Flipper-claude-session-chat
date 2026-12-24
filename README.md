# Soundboard

Einmal drücken startet einen Sound, nochmal drücken blendet ihn aus. Drücken während des Fade-outs holt ihn zurück.

## Starten

```
cd soundboard
npm start          # http://localhost:8080, Node genügt, nichts zu installieren
```

Für Handy und Tablet den Ordner auf einen beliebigen statischen HTTPS-Webspace legen und „Zum Startbildschirm“ wählen. Nach dem ersten Besuch läuft alles außer YouTube offline. Ein Doppelklick auf `index.html` reicht nicht, Browser sperren dort Module und YouTube.

Tasten: `1`–`0` und `Q`–`O` für die Pads, `Esc` stoppt alles.

## Eigene Sounds

Datei (WAV oder MP3) nach `sounds/` legen und in `sounds/sounds.json` eintragen:

```json
{"id": "tusch", "name": "Tusch", "category": "Effekte", "file": "tusch.wav", "hue": 60, "loop": false}
```

`hue` ist der Farbton (0–360). Eine neue Kategorie entsteht durch ihren Namen. Neue Dateien erscheinen nach dem zweiten Laden, weil die App zuerst aus dem Speicher startet.

## YouTube-Pads

Sie nutzen den offiziellen eingebetteten Player. Daraus folgt:

- Internet ist nötig, und das Video bleibt sichtbar (Vorgabe von YouTube).
- Start und Fades sind weniger präzise als bei lokalen Sounds: YouTube bietet nur 100 Lautstärkestufen.
- iPhone und iPad erlauben Webseiten keine Lautstärkeänderung an Videos. Dort endet ein YouTube-Pad nach der Fade-Zeit abrupt. Experimentelle Abhilfe: [Safari-Skript](safari/README.md).
- Manche Videos sind vom Rechteinhaber fürs Einbetten gesperrt; das Pad zeigt das an.

## Aufbau

| Datei | Aufgabe |
|---|---|
| `js/audio/engine.js` | AudioContext, Master, Begrenzer, alle Kanäle |
| `js/audio/channel.js` | Zustände und Tastenlogik, gemeinsam für alle Sounds |
| `js/audio/buffer-channel.js` | Lokale Sounds über Web Audio |
| `js/audio/youtube-channel.js` | YouTube-Player mit derselben Bedienung |
| `js/audio/unlock.js` | Tonfreigabe des Browsers, iPhone-Stummschalter |
| `js/audio/fade.js` | Fade-Rechnung |
| `js/ui/pad.js`, `js/app.js` | Oberfläche |
| `js/settings.js` | Speicherung im Browser |
| `tools/generate-sounds.mjs` | erzeugt die mitgelieferten Sounds (selbst synthetisiert) |

Tests: `npm test`, dazu `npm run test:browser` (braucht Playwright, YouTube ist darin nachgestellt).

Schrift: Familjen Grotesk, SIL Open Font License (`fonts/OFL.txt`).
