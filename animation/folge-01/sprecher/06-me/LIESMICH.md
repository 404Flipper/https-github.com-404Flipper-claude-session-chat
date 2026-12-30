# Sprecherpaket Folge 1 · Teil 6: Ton ohne Sprache (M&E)

Musikabteilung, 30.12.2026. Grundlage ist die Gesamtfassung **v12** (Studio, 5b67c0f), Prolog jetzt in **Runde 14** (Musikabteilung dc3959c, Entscheidung Sir 30.12.). Blöcke, Länge und Nullpunkt sind unverändert.

## Dateien
Alle Dateien: FLAC, 48 kHz, 24 bit, Stereo, **438,167 s = 10 516 Bilder bei 24 fps**, Start bei Timecode 00:00:00:00 wie die Bildvorlage.

| Datei | Inhalt | integriert | True Peak |
|---|---|---|---|
| `F01_ME_gesamt.flac` | fertige Mischung aus Musik und Effekten, ohne Stimmen: Prolog Runde 14 (verlustfreie Mischung) + Blöcke wie in v12 | −16,0 LUFS | −2,4 dBTP |
| `F01_ME_musik.flac` | Musik: Prolog-Filmmusik (KI-Musik + Leitmotive), Blockmusik (Akkordbett und Puls) | −16,9 LUFS | −2,5 dBTP |
| `F01_ME_atmo.flac` | Atmo: Wind, Grillen, Blätter, Klangbetten der Blöcke | −19,2 LUFS | −4,9 dBTP |
| `F01_ME_effekte.flac` | Geräusche: Trommel, Glitzern, Banner, Umhang, Donner, Würfe, Explosionen … | −15,5 LUFS | −2,1 dBTP |
| `F01_ME_rest.flac` | Rest des Begrenzers der Block-Normierung, damit die Summe exakt aufgeht | −31,5 LUFS | −9,1 dBTP |
| `F01_ME_einstellungen.csv` | 95 Einstellungen mit Timecode Ein/Aus, Atmo und Geräuschen | | |
| `me-messung.json` | Messwerte | | |

**Musik + Atmo + Effekte + Rest = Gesamt** (größte Abweichung 1,5·10⁻⁸). Der Rest liegt 20,4 dB unter der Gesamtmischung. Im Prolog ist er praktisch null (−140 dB), weil dort auch die Kompressor- und Begrenzerkurve des Masters auf jeden Stem übertragen wird.
In den Blöcken stammt er fast nur aus Geräuschspitzen,
an denen der Begrenzer der Blöcke bis zu 21,6 dB eingreift (Energie zu 83 % über 8 kHz). Wer nur Musik, Atmo und Effekte mischt, hört an diesen Stellen etwas
offenere Spitzen als in v12. Die Lautheit bleibt gleich.

**Geprüft:** Ab 27,0 s (Blöcke) sind alle Stems sampelgleich mit dem abgenommenen Stand (Runde-12-Prolog). Die Blockmischung deckt sich mit dem Ton von v12 bis auf die AAC-Codierung der Videos
(−17,1 / −18,8 dB Rest), ohne Versatz (0 Samples). Das Prolog-Neurendern ist bitgleich mit Runde 14: Neu codiert ergibt es denselben Ton wie das freigegebene MP4 (dc3959c).
Die Gesamtfassung mit dem Prolog in Runde 14 liefert das Studio (v13 oder später); bis dahin weicht der Prolog in v12 (Runde 12) von dieser M&E ab.

## Wie es gebaut ist (wiederholbar)
- Blöcke: `animation/musik/werkzeuge/me_stems_bloecke.py`, im Ordner `animation/werkzeuge` eines Checkouts von v12 (5b67c0f). Es nutzt `block_ton` des Studios
  und wendet jede Verstärkungskurve (Treffer-Platz, Ausgleich, gleichmaessig, Blenden, Normierung) identisch auf jeden Stem an. Den Begrenzer-Versatz
  (48 Samples = 1 ms) und die Begrenzer-Reduktion überträgt es als Kurve.
- Prolog: `song.js` im Stand dc3959c mit `animation/musik/werkzeuge/me_prolog_r14_stems.patch` (Stem-Ausgabe `me-*.wav`): dieselben Verstärkungskurven (Abschnittsausgleich,
  Kompression, Hochpass, Blenden) und die Verstärkung des Masters je Sample (Drive × Kompressor × Begrenzer). Aufruf `STEMS=1 node song.js`.
  (Der Runde-12-Stand ist mit `me_prolog_r12_stems.patch` auf 7e9effd wiederholbar.)
- Zusammensetzen: `animation/musik/werkzeuge/me_stems_gesamt.py <prolog-out> <prolog-out>/music.wav <block-ordner> <ausgabe>`.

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

## Hinweis zum Prolog
Sir hat am 30.12. **Runde 14** für den Prolog entschieden (vorher Runde 12, 28.12.). Die Stems sind damit neu gerechnet; nur die ersten 27,0 s haben sich geändert.
