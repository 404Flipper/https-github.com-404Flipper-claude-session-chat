# Beerenkrieg F01 – Prolog · Runde 13: ein eigener Klangraum je Gesamtszene

**Wunsch von Sir (28.12.):** „Der Ton ist mir etwas eindimensional – bitte diverser gestalten und der Stimmung der einzelnen Gesamtszenen (die dasselbe Thema haben) anpassen.“
**Grundlage:** Runde 12 (7e9effd, KI-Musik mit Leitmotiven, von Sir übernommen). Musik, Leitmotive und Effekte sind unverändert.
**Vorschau für Sir:** `beerenkrieg-f01-prolog-v7-musik-13.mp4`, ohne Stimmen, Videostrom MD5-gleich mit v7. **Nur intern:** `intern/`.

## Ursache des Eindimensionalen
1. Derselbe Synth-Wind lief durch alle Szenen, nur lauter oder leiser.
2. Der Ausgleich für die einheitliche Lautstärke hat auch den Charakter der Szenen eingeebnet.

## Was neu ist (`song.js`, Abschnitt „Klangräume je Gesamtszene“)
| Gesamtszene | Einst. | Klangraum (ElevenLabs, `assets/ki/atmo-*.flac`, Prompts `atmo-prompts.tsv`) | Weite | Lautstärke-Charakter |
|---|---|---|---|---|
| Der Alte Baum | 1–2 | nah und warm: Blätter, Grillen, ferne Vögel im Morgengrauen | eng (0,6) | −2 dB, intim |
| Niemandsland | 3 | karg und hohl: böiger kalter Wind, knarzendes Holz | normal | 0 dB |
| Hain der Wacht | 4 | hell und luftig: Laub, Singvögel | weit (2,2) | −1 dB, leicht |
| Donnersippe | 5 | dunkel und schwer: heulender Sturm, grollender Himmel | breit (1,7) | +1,5 dB, schwer |

- Die Klangräume sind an den Schnitten 0,25 s übergeblendet; der Wind kommt weiter von links (rechter Kanal −2,5 dB). Der Synth-Wind ist um rund 9 dB zurückgenommen und trägt nur noch die Böen.
- Die Sprachband-Absenkung der Musik ist leicht vertieft (Niemandsland −6, Hain −17,5, Donnersippe −18,5 dB), damit die Stimme gegen das ganze Bett (Musik, Klangraum, Wind, Effekte) vorn bleibt.
- Vor Donner 2 holen auch Klangraum und Wind 0,3 s Luft (−8 dB), wie die Motive.

## Messung (gemessen, nicht gehört)
- **Klang je Szene** (`szenen-klang.txt`), Runde 12 → 13: Niemandsland Tiefanteil 12 → 26 % (hohl) · Hain Hochanteil 37 → 42 %, Stereobreite −4,2 → −2,1 dB (weit) · Donnersippe Tiefanteil 38 → 53 % (schwer) · Baum Stereobreite −4,0 → −5,1 dB (eng).
- MP4: **−16,1 LUFS, LRA 3,6 LU** (R12 2,7), TP −2,3 dBTP, nach AAC 128k −2,0. Die Kurzzeit-Spanne 3–26 s beträgt 7,5 LU (R12 4,8): Die Szenen haben jetzt wieder eigene Lautstärke-Charaktere.
- Pegelsprung an den Schnitten (0,5 s vor gegen nach): 6 s −1,0 · 11 s +0,5 · 17 s +1,1 · 22 s +3,4 dB (R12: −0,9 / +1,5 / +0,5 / +4,1); bei 22 s ist es der gewollte Einsatz der Donnersippe.
- Treffer gegen 0,3 s davor (`vor-den-treffern.txt`): alle auf oder über R12 (Trommel 5,8 · Glitzern 6,5/5,7/7,6 · Donner 1 5,0 · Donner 2 11,1 dB).
- Stimme (Platzhalter, intern) gegen das gesamte Bett im Sprachband: c1 16,7 · m2 10,3 · c3 10,5 · c4 10,1 · m5 10,6 dB.
