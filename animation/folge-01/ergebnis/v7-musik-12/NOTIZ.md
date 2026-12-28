# Beerenkrieg F01 – Prolog · Runde 12: KI-Musik mit den Leitmotiven

**Auftrag von Sir (28.12.):** Leitmotive in die abgenommene KI-Musik (Runde 11) einbauen.
**Grundlage:** Runde 11 (a495c22, von Sir abgenommen). Die KI-Musik selbst ist unverändert; die Leitmotive liegen als eigene Stimmen darüber.
**Vorschau für Sir:** `beerenkrieg-f01-prolog-v7-musik-12.mp4`, ohne Stimmen, Videostrom MD5-gleich mit v7.
**Nur intern (Kontrolle):** `intern/pruef-mit-platzhalterstimme.mp4`, `intern/stimme-gegen-musik.txt`.
**Ohne Leitmotive bauen:** `LEITMOTIVE=0 node song.js`.

## Tonart geprüft
Gemessen: Die KI-Musik steht in jedem Abschnitt zu 94–97 % auf Tönen von D-Dorisch, mit Grundton D und Quinte A als stärksten Tönen.
Die Leitmotive aus `LEITMOTIVE.md` passen deshalb ohne Reibung.

## Die Motive (Zeiten aus `score.js`, alle Melodien in den Lücken zwischen den Sätzen)
| Motiv | Zeit | Klang | über der KI-Musik (> 250 Hz) |
|---|---|---|---|
| Der Alte Baum, Hauptthema | 2,95–6,65 s (zwischen c1 und m2) | Holzflöte, Mitte | +4,3 dB |
| Der Alte Baum, Antwort | 8,60–11,0 s (nach m2) | Streicher, mit Unteroktave | +2,4 dB |
| Wacht vom Hain | 19,91 s bis zum ersten Donner (21,75 s), der es abbricht | Flöte, leicht links | +5,9 dB |
| Donnersippe, Ruf | ab 22,25 s, D–F tief (D2/F2, nur tiefe Lage, weil er in Max' Satz hineinreicht) | Blech, leicht rechts | +1,1 dB |
| Donnersippe, Ruf groß | auf Donner 2 (25,95 s), eine Oktave höher mit Oktavverdopplung | Blech, im Orchesterschlag | −5,9 dB (als Teil des Höhepunkts) |

## Messung (gemessen, nicht gehört)
- MP4: **−16,1 LUFS, LRA 2,7, True Peak −2,2 dBTP**; nach AAC 128k −2,0 dBTP. Die Limiter-Grenze der KI-Fassung ist auf −2,5 dBTP gesenkt: Bei −1,5 dBTP schwang das dichte Blech am Höhepunkt nach AAC bis −0,5 dBTP über.
- Stimme gegen Musik im Sprachband (Platzhalter, intern): c1 18,4 · m2 10,7 · c3 10,5 · c4 10,5 · m5 10,4 dB (Ziel ≥ 10).
- Donner 2 liegt 4,6 dB über der Trommel. Alle Effekte erreichen mindestens 60 % ihres Abstands aus Runde 11 (`einheitlich.txt`).
