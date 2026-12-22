# Beerenkrieg F01 – Prolog · v7 mit Filmmusik (Musikabteilung)

**Bild:** Studio-Lieferung v7 (`ergebnis/v7/`, Commit 229fe51), unverändert übernommen (`-c:v copy`).
**Ton:** neu: Filmmusik 1M1–1M4 + Atmo + Soundeffekte des Studios. **Ohne Off-Stimmen** (die Aufnahmen stehen noch aus).
**Datei:** `beerenkrieg-f01-prolog-v7-musik.mp4` · 1920×1080 · 24 fps · 27,0 s · AAC 256k 48 kHz.
**Neu bauen:** im Projektordner `STEMS=1 node song.js`, dann `node ../../../musik/werkzeuge/messung.js`; Zusammenlegen: `ffmpeg -i ../../ergebnis/v7/beerenkrieg-f01-prolog-v7.mp4 -i out/music.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k out.mp4`.

## Platz für die Stimmen (Ducking ohne Stimmspur)

Die Stimmen fehlen, die Musik lässt ihnen trotzdem Platz. Das Ducking hängt nicht an der Stimmspur, sondern an einer
stillen Hüllkurve aus den geplanten Satzzeiten in `score.js` (`musik.voFenster`, aus `vo[].at`/`vo[].dur`,
0,08 s Vorlauf, 0,05 s Nachlauf). Unter jedem Satz taucht die Musik um ≈ 10,5 dB ab (depth 0,7), Atmo und Effekte wie
bisher um ≈ 5 dB (depth 0,45). Unter einem Satz spielt keine Melodie: die Melodien liegen in den Lücken zwischen den Sätzen,
und ihre Zeiten sind aus den Satzzeiten abgeleitet.

Der Master wird an einer Referenzmischung **mit** den Platzhalter-Stimmen (`assets/vo`) auf −16 LUFS eingemessen.
Die Tonspur ohne Stimme bekommt dieselbe Verstärkung und liegt deshalb bei −19,8 LUFS. Legt man später
die echten Aufnahmen in Platzhalter-Lautstärke darauf, sitzt der Mix bei etwa −16 LUFS, ohne dass neu gemischt werden muss.
`MIT_STIMME=1 node song.js` schreibt die Referenz `out/music_mit_stimme.wav`.

## Cues (alle Zeiten aus `score.js` abgeleitet)

| Cue | Zeit | Motiv | Trefferpunkte |
|---|---|---|---|
| 1M1 Der Alte Baum | 0–11 s | Liegeton D, Harfe, Hauptthema Flöte 2,95–6,65 s (Lücke c1→m2), Antwort Streicher 8,60–11,0 s | Taiko + Chor + Braam auf Trommelschlag `ev.drum` 3,75 s; Harfe auf Schnitt 6,05 s |
| 1M2 Niemandsland | 11–17 s | Spiccato-Ostinato Dm→B→C→Dm mit Crescendo, Shepard steigend, Tremolo-Liegeton | Ostinato auf Schnitt 11,0 s; Bass-Verdichtung 15,5 s |
| 1M3 Wacht vom Hain | 17–21,75 s | hell F→C, Wacht-Motiv Flöte ab 19,91 s (nach c4), leicht links | Harfe auf Umhang-Böen 17,2 / 19,9 s; der erste Donner bricht das Motiv bei 21,55 s ab |
| 1M4 Donnersippe | 21,75–27 s | Donner gehört zuerst dem Grollen; Braam + tiefer Chor (D2/A2, unter der Stimmlage) ab +0,5 s; Taiko-Puls leicht rechts bis 0,45 s vor Donner 2 (Luft) | leiser Taiko auf Donner 1 `ev.thunder[0]` 21,75 s; Orchesterschlag + Chor auf Donner 2 `ev.thunder[1]` 25,95 s |

## Messwerte (gemessen, nicht gehört)

- **Lautheit fertiges MP4:** −19,8 LUFS integriert, LRA 10,4 LU, **True Peak −1,5 dBTP** (ffmpeg ebur128). Referenz mit Platzhalter-Stimmen: −16,0 LUFS. v7-Original zum Vergleich: −16,1 LUFS mit LRA 7,9 LU.
- **Pegel je Einstellung, Abstand Musik/Stimme, Musik/Effekte, Trefferpunkte:** `messung.txt`. Kurz:
  - Musik unter den geplanten Sätzen 17,7–28,6 dB unter der Platzhalter-Stimme (Ziel ≥ 10 dB).
  - Alle 8 Trefferpunkte auf ±1 Bild (größte Abweichung −40 ms beim Ostinato auf 11,0 s: das Messfenster fängt das Einschwingen der Streicherfläche; der erste Spiccato steht im Code auf 11,000 s).
  - Effekt gegen Musik: Trommelschlag +2,2 dB, Glitzern +3,1/+6,5/+7,0 dB, Donner 2 +1,2 dB, Donner 1 −2,5 dB, Banner −0,2/−2,7/−4,1 dB, Umhang −1,7/−5,4 dB.
- **Spektrogramm:** `spektrogramm.png` (Mischung). Die waagrechte Linie bei ≈ 1,15 kHz ist ein Darstellungsfehler der logarithmischen Achse von ffmpeg. In einer linearen Vergrößerung (12–16 s, 500–2000 Hz) von Mischung und v7-Original ist dort kein Ton zu sehen.

## Offen, nicht gemessen

- Klang und Stimmung sind nicht gehört; ob es nach 90er-Fantasy-Anime klingt, entscheidet das Ohr.
- Die Platzhalter-Stimmen geben nur den Pegel vor. Sind die echten Aufnahmen deutlich leiser oder lauter, verschiebt sich der Abstand.
- Umhang-Böe 2 (20,1–20,9 s) liegt 5,4 dB unter der Musik (Wacht-Motiv). Das Flattern ist leise angelegt; der Wind trägt die Böe.
