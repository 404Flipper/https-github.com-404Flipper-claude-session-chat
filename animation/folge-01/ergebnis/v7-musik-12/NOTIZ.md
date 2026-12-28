# Beerenkrieg F01 – Prolog · Runde 12: KI-Musik mit den Leitmotiven (nachgearbeitet)

## Nacharbeit nach `kontrolle/v7-musik-8-bericht.md`, Abschnitt Runde 12
- **Auflage 1 (Luft vor den Treffern):** Die Motive sind 0,3 s vor Trommel, Glitzern 1–3 und Donner 1 um 12 dB abgesenkt, mit weichen Rampen (−6 dB reichten nicht). Zusätzlich ist der Anfang des Wacht-Motivs während der Umhang-Böe 2 um 4 dB leiser.
  Spitze gegen 0,3 s davor, R11 → R12 (`vor-den-treffern.txt`): Trommel 4,3 → 5,0 · Glitzern 5,8/3,2/5,6 → 5,6/5,1/6,0 · Banner 3 5,0 → 4,5 · Umhang 2 3,2 → 3,0 · Donner 1 5,1 → 5,0 · Donner 2 10,9 → 10,7 dB.
- **Auflage 2:** Die Baum-Flöte ist bei 6,3–6,65 s um 3 dB abgesenkt. Die Wacht-Flöte bei 19,5–19,9 s: Dort ist die Motivspur gemessen still (−120 dB). Das Wacht-Motiv beginnt erst bei 19,91 s, nach Calis Satz (Ende 19,81 s). Es gibt nichts abzusenken.
- **Auflage 3:** Der große Ruf setzt bereits genau bei 25,95 s ein (Donner 2), nach Max' letztem Wort (25,76 s). Zwischen 25,0 und 25,95 s ist die Motivspur still (−120 dB). In Max' Satz liegt von den Motiven nur der tiefe Ruf (D2/F2) mit −34,7 dB.
- Vermutung zu 2 und 3: Die Messung über die Differenz R12 − R11 enthält auch die gesenkte Limiter-Grenze (−2,5 statt −1,5 dBTP), die die ganze Spur leicht verändert.
- Neu gemessen: −16,2 LUFS, LRA 2,7, TP −2,2 dBTP; Stimme gegen Musik im Sprachband 18,4 / 10,7 / 10,5 / 10,5 / 10,4 dB.

---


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
