# Sprecherpaket Folge 1 · Teil 6: Ton ohne Sprache (M&E)

Musikabteilung, 30.12.2026. **Entscheidung Sir (30.12.):** Blöcke mit dem **ElevenLabs-Ton Fassung 5** (claude/beerenkrieg-elevenlabs 5634a21, Stems b5384fe),
Prolog mit der Musik **Runde 14** (Musikabteilung dc3959c). Bildvorlage Gesamtfassung v12/v13, Länge und Nullpunkt unverändert.

## Dateien
Alle Dateien: FLAC, 48 kHz, 24 bit, Stereo, **438,167 s = 10 516 Bilder bei 24 fps**, Start bei Timecode 00:00:00:00 wie die Bildvorlage.

| Datei | Inhalt | integriert | True Peak |
|---|---|---|---|
| `F01_ME_gesamt.flac` | fertige Mischung ohne Stimmen: Prolog Runde 14 (0–27,0 s) + ElevenLabs-Master Fassung 5 (ab 27,0 s) | −16,2 LUFS | −2,4 dBTP |
| `F01_ME_musik.flac` | Musik: Prolog-Filmmusik (KI-Musik + Leitmotive), ElevenLabs-Musik der Blöcke (11 Stücke) | −18,5 LUFS | −2,5 dBTP |
| `F01_ME_atmo.flac` | Atmo: Prolog-Wind und Klangräume, ElevenLabs-Flächen (Wiese, Fels, Graben, Rückblende, Abend) | −20,9 LUFS | −3,7 dBTP |
| `F01_ME_effekte.flac` | Geräusche: Prolog-Effekte, ElevenLabs-Effekte der Blöcke (51 Effekte, 68 Einsätze) | −17,6 LUFS | −3,0 dBTP |
| `F01_ME_rest.flac` | Rest des Begrenzers im ElevenLabs-Master, damit die Summe exakt aufgeht | −31,7 LUFS | −10,9 dBTP |
| `F01_ME_einstellungen.csv` | 95 Einstellungen mit Timecode Ein/Aus, Atmo, Geräuschen (Name@Sekunde ab Einstellungsbeginn) und Musikstück | | |
| `me-messung.json` | Messwerte | | |

**Musik + Atmo + Effekte + Rest = Gesamt** (exakt bis auf Rundung). Der Rest liegt 19,1 dB unter der Gesamtmischung.
Im Prolog ist er praktisch null (−140 dB), weil dort die Verstärkung des Masters je Sample auf jeden Stem übertragen wird.
In den Blöcken stammt er aus dem Begrenzer des ElevenLabs-Masters (bis 8,8 dB Reduktion an Geräuschspitzen). Wer nur Musik, Atmo und Effekte mischt,
hört dort etwas offenere Spitzen. Die Lautheit bleibt gleich.

**Geprüft:**
- Der ElevenLabs-Master ist aus den Stems nachgebaut wie in `mischen.py`: ab 27,0 s, die letzten 2,5 s ausgeblendet, derselbe Begrenzer.
  Gemessen −16,2 LUFS und −2,4 dBTP, das sind die Werte des Originals (`ton-elevenlabs/out/messung.json`).
- **Versatz 0 zum Bild:** Der Begrenzer verzögert den Master um 48 Samples (1 ms, gemessen). Der Master ist darum zurückgeschoben;
  Stems und Gesamt liegen sample-genau auf der Zeitleiste der ElevenLabs-Stems (Kreuzkorrelation: 0 Samples).
- Die ElevenLabs-Stems sind 16 Samples länger (438,167 s gerundet). Gekürzt auf 10 516 Bilder.
- Das Prolog-Neurendern ist bitgleich mit Runde 14: Neu codiert ergibt es denselben Ton wie das freigegebene MP4 (dc3959c).
- Das Studio legt `F01_ME_gesamt.flac` als Ton unter Bildvorlage und v13; damit sind beide bitgleich mit dieser M&E.

## Wie es gebaut ist (wiederholbar)
- `animation/musik/werkzeuge/me_stems_el.py <el-stems> <prolog-out> <ausgabe>`:
  - **Blöcke:** die drei ElevenLabs-Stems (vor dem Begrenzer, mit Master-Verstärkung), den Master daraus nachbauen und die Begrenzer-Reduktion als Kurve übertragen.
  - **Prolog:** `me-*.wav` und `music.wav` aus `song.js`.
- Prolog: `song.js` im Stand dc3959c mit `animation/musik/werkzeuge/me_prolog_r14_stems.patch` (Aufruf `STEMS=1 node song.js`).
  Er überträgt dieselben Verstärkungskurven (Abschnittsausgleich, Kompression, Hochpass, Blenden) und die Verstärkung des Masters je Sample (Drive × Kompressor × Begrenzer).
- Frühere Stände mit dem Werkstatt-Ton des Studios in den Blöcken: `me_stems_bloecke.py` + `me_stems_gesamt.py` (Commit 1f528e0 mit R14, davor R12).

## Pegelvorgabe für die Sprachaufnahme und die Endmischung
- **Aufnahme:** siehe `../07-technische-vorgaben.md` (Spitze etwa −12 dBFS, Rufe höchstens −6 dBFS, nichts begrenzt).
- **Endmischung (Ziel):** Gesamtprogramm **−16 LUFS ± 1**, True Peak **≤ −1 dBTP**. Die Sprache liegt **etwa 4–5 LU über der M&E** (Sprache allein gemessen).
  Gemessen an der Prolog-Probe mit Platzhalterstimmen: Sprache −13,5 LUFS, Bett −18,4 LUFS, Summe −15,3 LUFS. Danach wird die Summe gemeinsam auf −16 LUFS gebracht,
  ohne die M&E neu zu mischen. (Korrigiert am 30.12.: Mein erster Entwurf nannte −17 … −18 LUFS Dialogpegel; das ist zu leise, siehe `../07-technische-vorgaben.md`, Abschnitt 7.)
- **Hausregel Sprachverständlichkeit:** In jedem Satz liegt die Stimme im Sprachband 300–3400 Hz **mindestens 10 dB über dem ganzen Bett** (Musik + Atmo + Effekte).
  Satzlücken gibt es nicht mehr (Serienregel 26.12.): Reicht der Abstand nicht, wird zuerst die Stimme angehoben (TP ≤ −1). Eine feste Sprachband-Korrektur
  der Musik nur, wenn sie für den ganzen Block gleich bleibt (wie im Prolog); sonst entscheidet Sir (siehe `../07-technische-vorgaben.md`, Abschnitt 7).
- **Kopfhörer im Studio:** Sprecher hören die M&E-Gesamtmischung zur Orientierung etwa 10 dB leiser als die eigene Stimme, über geschlossene Kopfhörer,
  damit nichts ins Mikrofon übersprechen kann.

## Hinweis zu den Entscheidungen
Sir hat am 30.12. Runde 14 für den Prolog (vorher Runde 12) und den ElevenLabs-Ton Fassung 5 für die Blöcke (vorher Werkstatt-Ton des Studios) gewählt.
