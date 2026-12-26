# Beerenkrieg F01 – Prolog · v7 mit Filmmusik, Runde 8: ohne Satzlücken

**Grundlage:** Runde 6 (a4d61ff, freigegeben). **Anlass:** Serienregel vom 26.12. „keine Satzlücken“
(`animation/SERIENREGELN-entscheidungen.md`, Commit 304250b). In Auftrag gegeben hat die Fassung die Koordination (session_01LN3e8m1vGvDKvgv5PA1HVi).
**Datei:** `beerenkrieg-f01-prolog-v7-musik-8.mp4`, Videostrom MD5-gleich mit v7, ohne Stimmen.

## Geändert (`song.js`)
- Ducking von Musik und Atmo unter den Satzfenstern abgeschaltet (`SATZLUECKEN=1` baut Runde 6 nach).
- Statischer Ausgleich je Abschnitt misst jetzt die ganze Spur, nicht mehr nur außerhalb der Sätze; neue Werte
  +4,1 / −2,5 / +2,4 / 0 / −0,7 / +1,5 / −2,6 dB (≤ 3 dB/s). Kompression 2:1 nimmt nur noch Trommel und Donner aus (größte Absenkung 2,9 dB).
- Musik, Atmo, Effekte und Treffer sind unverändert; die Melodien liegen weiter in den Satzlücken (Handwerk, keine Prüfbedingung mehr).

## Messung am MP4 (gemessen, nicht gehört; `einheitlich.txt`, `messung.txt`)
| | Runde 6 | Runde 8 |
|---|---|---|
| Integriert | −16,0 LUFS | **−16,0 LUFS** |
| True Peak | −1,6 dBTP | **−1,4 dBTP** |
| LRA | 6,2 LU | **4,4 LU** |
| Kurzzeit-Spanne 3–26 s | 7,3 LU | **5,6 LU** |
| Absenkung unter den Sätzen | 7,1–10,6 dB | 0,9–3,7 dB (entfällt laut Regel) |
| Donner 2 über Trommel | 4,3 dB | **5,1 dB** |
| Trefferpunkte | 8/8 | **8/8** auf ±0 ms |

Je Einstellung: E1 −17,1 · E2 −15,9 · E3 −14,6 · E4 −15,7 · E5 −18,1 LUFS.

**Effekte:** Gegen die gleichzeitige Musik (Fx − Musik) liegen alle Effekte höchstens 1 dB neben Runde 6, mit einer Ausnahme:
Glitzern 2,9/5,7/7,3, Banner 1,9/−0,4/−2,3, Umhang 3,0/0,2, Donner 1 +3,2 dB. Donner 2 hat −2,8 dB, weil der Orchesterschlag dort Teil des Treffers ist.
Gegen „1 s davor“ fallen Glitzern 1/2, Banner 2 und Umhang 2 auf 30–51 % des Runde-6-Werts. Das liegt nicht am Effekt: In Runde 6 lag in dieser Sekunde
die abgesenkte Satzlücke (m2, c3, c4 enden kurz vor diesen Effekten), das Bett davor war also künstlich leise.
