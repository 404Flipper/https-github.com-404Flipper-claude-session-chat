# Beerenkrieg F01 – Prolog · v7 mit Filmmusik, Runde 2 (nach `kontrolle/v7-musik-bericht.md`)

**Bild:** Studio v7 (229fe51), bitgleich übernommen (MD5 des Videostroms identisch mit `ergebnis/v7`).
**Ton:** Filmmusik 1M1–1M4 + Atmo + Soundeffekte, **ohne Off-Stimmen**. Ducking über die geplanten Satzzeiten
(`score.js` → `musik.voFenster` aus `vo[].at/dur`): Musik −10,5 dB, Atmo/Fx −5 dB unter jedem Satz. Der Master ist an einer
Referenz mit den Platzhalter-Stimmen auf −16 LUFS eingemessen; die Spur ohne Stimme hat dieselbe Verstärkung.
Die echten Aufnahmen kommen später ohne Neumischung darauf.
**Datei:** `beerenkrieg-f01-prolog-v7-musik-2.mp4` · 27,0 s · AAC 256k. Neu bauen: `STEMS=1 node song.js` und
`node ../../../musik/werkzeuge/messung.js` im Projektordner.

## Umgesetzt (Anweisungen der Kontrolle)

| Nr. | Anweisung | Umsetzung | Messung |
|---|---|---|---|
| 1 | Braam auf Trommelschlag streichen | Braam weg; Treffer = Taiko + Becken + kurzer Streicher-Swell (+ leiser Chor). Studio-Trommel −7 dB | Max 100-ms-RMS 3,6–4,2 s −13,9 dB, Donner 2 −10,7 dB → **3,2 dB** Abstand |
| 2 | Donner 2 lautester Moment | Orchesterschlag ×1,8, Chor ×1,5, Donnergrollen 2 und Sub-Boom angehoben | Donner 2 = Maximum des Prologs; TP gesamt −2,6 dBTP |
| 3 | Donner 1 hörbar, Wacht bricht ab | Grollen 1 +6 dB; Wacht-Motiv endet hart genau auf `ev.thunder[0]` | Fx − Musik **+3,4 dB** |
| 4 | Umhang-Böe 2 | Wacht-Flöte −4 dB, Umhang-Flattern +3,5 dB, Harfe auf der Böe −2,5 dB | Fx − Musik **+0,5 dB** (Böe 1: +4,1) |
| 5 | Wind von links | Grundwind rechts −3 dB, heller Hauch (3–9 kHz) links, Böen als eigene Schicht, die in 0,8 s von 40 % L nach 30 % R wandert; Blätter und eine Grille nach links; Harfe 1M1 in die Mitte (Baum) | Höhenband L−R: E1 +3,6 · E2 +2,1 · E3 +3,5 · E4 +3,7 · E5 +7,4 dB. Während jeder Böe fällt L−R in 0,8 s von ≈ +6 auf ≈ 0 dB |
| 6 (Kann) | Wind auf dem Donnerfelsen | Grundwind E5 ×1,67 | Höhenband E4 −38,3, E5 −44,2 dB (Abstand 5,9 dB statt 8; ohne Haar-Böen im Bild nicht weiter angehoben) |
| 7 (Kann) | Shepard raus, nichts vor dem Schnitt | Streicher-Crescendo + Paukenwirbel statt Shepard; Akkordflächen setzen auf dem Schnitt ein (kein Vorlauf); Ostinato und Wirbel enden 0,3 s vor dem Schnitt 17 s | stärkster Einsatz um 11 s: 10,950 s mit nur 2,2 dB Anstieg (Rauschen der Fläche), um 17 s: 16,990 s |
| 8 (Kann) | Endmischung nach den Aufnahmen | offen, nach Phils Aufnahmen | – |

## Messwerte (gemessen, nicht gehört)

- **MP4:** −19,3 LUFS, LRA 6,9 LU, True Peak −2,6 dBTP. Referenz mit Platzhalter-Stimmen −16,0 LUFS.
- **Trefferpunkte:** 8 von 8 auf ±0 ms, gemessen auf einer eigenen Messspur `out/stem-treffer.wav`, in der nur die
  Träger der Trefferpunkte liegen. Im Mix allein liefert die Einsatzerkennung zwischen gleichzeitig einschwingenden Flächen wechselnde Werte.
- **Musik unter den Sätzen:** 20,9–28,6 dB unter Platzhalter-Stimme.
- Alles Weitere: `messung.txt`.

## Offen

- Banner-Böe 3 (16,0–16,8 s) Fx − Musik −2,3 dB, Böe 2 −0,3 dB (dort trägt der Wind mit −23 bzw. −26 dB die Böe).
- Die Böen wandern im Höhenband bis zur Mitte, nicht messbar bis 30 % rechts: Der linke Grundhauch überwiegt.
- Ob es nach Lodoss/Escaflowne klingt, entscheidet das Ohr.
