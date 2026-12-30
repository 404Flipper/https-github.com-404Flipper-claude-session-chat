# Beerenkrieg F01 – Prolog · Runde 14: vielfältigere Komposition

**Wunsch von Sir (30.12.):** Die Musik selbst (die Komposition) soll vielfältiger werden. ElevenLabs-Erzeugung von Sir ausdrücklich freigegeben.
**Grundlage:** Runde 13 (Klangräume je Szene). Klangräume, Leitmotive, Effekte und Sprachband-Absenkung sind übernommen, nur die KI-Komposition ist neu.
**Vorschau für Sir:** `beerenkrieg-f01-prolog-v7-musik-14.mp4`, ohne Stimmen, Videostrom MD5 = v7. **Nur intern:** `intern/`.
**Zurück zur abgenommenen Komposition:** `MUSIK_R12=1 node song.js`.

## Die neue Komposition
Abschnittsplan (`assets/ki/musik-prolog-plan.json`) mit eigenem Tempo, eigener Rhythmik und Besetzung je Szene, in D-Dorisch:
Baum frei ohne Puls (Bambusflöte, Koto-Harfe) · Beeren wiegender Dreiertakt (Celesta, Pizzicato) · Niemandsland treibender 6/8-Marsch (Staccato-Streicher, Wirbel, Taiko) ·
Hain heller Volkstanz (Rahmentrommel, gezupfte Streicher, Holzbläser) · Donnersippe schwer im halben Tempo (tiefes Blech, Männerchor-Summen, Taiko) · Höhepunkt mit vollem Orchester und Chor.
Drei Fassungen erzeugt, eine davon wegen Ratenbegrenzung einzeln nachgeholt. Fassung a fiel weg: schon am Baum laut (−15 LUFS), kein Aufbau, B♭-Färbung. Fassung c fiel weg: gleichmäßiger Anstieg ohne Szenen-Akzente. **Genommen: b**, um 0,2 s vorgezogen.
Dann liegen ihre Akzente auf Donner 2 (±0 ms), den Banner-Böen 11,6 / 13,9 s (+45 / −60 ms) und Glitzern 9,0 s (+120 ms).
Die Komposition ist rund 8 dB heißer gemischt als R12 und deshalb mit −8 dB eingesetzt; im Hain zusätzlich −3,5 dB, weil sie dort dicht ist und einen Schlag (+11 dB) in Calis Satz c4 hat.
Glitzern 2, Umhang-Böe 2, die Streicher-Antwort (+6,5 dB) und der tiefe Ruf (+2 dB) sind angehoben, damit sie gegen die lebhaftere Musik bestehen.

## Messung (gemessen, nicht gehört)
- **Tempo und Puls je Abschnitt** (`tempo-je-abschnitt.txt`): R12 lief überall auf ähnlichem Puls (60/90 bpm); R14 ist am Baum frei, im Niemandsland treibend bei ≈ 146 bpm, am Höhepunkt schwer bei ≈ 55 bpm. Den geplanten Tanzrhythmus im Hain zeigt die Messung **nicht** eindeutig.
- **Ehrlich:** Nach Frequenzanteilen und Stereobreite unterscheidet sich die rohe neue Komposition zwischen den Szenen **nicht stärker** als die alte; sie ist im Mittenbereich dichter. Der hörbare Unterschied liegt, wenn überhaupt, in Rhythmus und Besetzung. Das entscheidet das Ohr.
- MP4: −16,0 LUFS, LRA 5,0 (R13 3,6), TP −2,0 dBTP, nach AAC 128k −1,5.
- Pegelsprung an den Schnitten: 6 s −1,3 · 11 s −2,6 · 17 s +1,5 · 22 s +5,9 dB (Donnersippe, gewollt).
- Treffer gegen 0,3 s davor (`vor-den-treffern.txt`): alle auf oder über R13 außer Banner 3 (4,4 → 4,1 dB).
- Stimme (Platzhalter, intern) gegen das gesamte Bett: c1 18,6 · m2 16,1 · c3 13,2 · c4 10,7 · m5 11,0 dB.
- Leitmotive über der KI-Musik (> 250 Hz): Baum-Thema +4,0 · Antwort +0,5 · Wacht +7,8 · Ruf tief +2,0 · Ruf auf Donner 2 −0,5 dB.
