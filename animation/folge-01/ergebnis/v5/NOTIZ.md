# Beerenkrieg F01 – Prolog, Einstellungen 1–5 · Lieferung v5 (Feinschliff)

**Anlass:** v3-Bericht der Kontrolle („Freigegeben mit Auflagen“, `kontrolle/v3-bericht.md`). Die Koordination hatte den Feinschliff als „v4“ erbeten. `ergebnis/v4/` enthält aber schon meine Umsetzung des v2-Berichts; sie war gepusht, bevor der v3-Bericht hier ankam. Deshalb liegt diese Runde als **v5** vor. v1 bis v4 bleiben unverändert.

**Datei:** `beerenkrieg-f01-prolog-v5.mp4` · 1920×1080 · 24 fps · 27,0 s · H.264 CRF 23 · 18,7 MB · **ohne Sprechausgabe** (Vorgabe von Phil): Untertitel aktiv, Bett unter den Sätzen abgesenkt.
**Szenen:** `szenen/v5/` (unverändert gegenüber v4; e01 und e03 wurden mit den neuen Requisiten und dem neuen Baum neu gerendert).
**Keyframes:** `keyframes/` mit den Prüfzeiten 0,5 / 6,5 / 10,8 / 16,8 / 19,5 / 22,75 / 24,5 s und weiteren.

## Auflagen aus dem v3-Bericht
| Nr | Punkt | Stand |
|---|---|---|
| 1 Sollte | Einst. 5, Max nach `einst5-muster.py` | Schon in v4 erledigt: Variante `silhouette_muster` mit #261822, Linien 30 %, Lichtsaum #FFD696 links und oben, Beeren #782816, Lichthof 35 %, kein Korn auf der Figur (Maske), Höhe 55 % der Bildhöhe. |
| 2 Sollte | Einst. 5, Sonne | Schon in v4 erledigt: Sonnenscheibe tief links, 7,7 % der Bildbreite, goldener Himmel. **0,6 % der Bildpunkte über 235** (Standbild 24,5 s). |
| 3 Sollte | Einst. 4, weißer Keil zwischen den Stiefeln | Schon in v4 erledigt: Papierreste unterhalb von 82 % der Figurhöhe sind transparent (`papier_weg_ab`). Bei 19,5 s in 3-facher Vergrößerung geprüft: kein Keil. |
| 4 Sollte | Filmkorn halbieren | Schon in v4 erledigt (0,035 → 0,0175 in allen Einstellungen). |
| 5 Kann | Einst. 5, Geräusch bei 22,75 s | **Neu:** Das erste Donnergrollen beginnt 0,7 s vor dem Satz (22,05 s) und klingt schnell ab (0,7 s statt 2,4 s). Gemessen: Bett 22,45–22,70 s −19,8 dB, Satzbeginn 22,75–23,05 s −23,7 dB. An der Einsatzstelle liegt also nichts mehr über dem abgesenkten Bett. |
| 6 Kann | Einst. 3, Banner und Wimpel | **Neu:** Pinseltextur (kurze, schräge Striche, ±10 % Helligkeit) und eine diagonale Schattenfalte. |
| 7 Kann | Einst. 1, Kronenrand | **Neu:** Blattbüschel aus dem Kroneninneren sind über den Rand gesetzt; der glatte Kreisbogen ist leicht aufgelockert. Zweige stehen nicht über, das ginge nur mit Neuzeichnen. |

## Gemessen
- Schnitte bei 6 / 11 / 17 / 22 s.
- Eigene Bilder pro 5 s:

  | Einst. | Eigene Bilder | Art |
  |---|---|---|
  | 1 | 113 | Kamerafahrt |
  | 2 | 61 | |
  | 3 | 119 | Kamerafahrt |
  | 4 | 61 | |
  | 5 | 34 | ruhige Schleife, nur Haar, Weste und Beutel |

- Lautheit −16,1 LUFS.

## Off-Sätze (für Phils Aufnahmen; Zeiten unverändert)
| Satz | Sprecher | Start | Dauer (TTS-Referenz) |
|---|---|---|---|
| Das ist der Alte Baum. | Cali | 1,30 s | 1,35 s |
| Wer ihn hält, hat Munition. | Max | 6,90 s | 1,57 s |
| Wer ihn verliert, hat nichts. | Cali | 12,40 s | 1,45 s |
| Früher gab es nur eine Armee. | Cali | 18,00 s | 1,81 s |
| Meine Armee. Und mein kleiner Bruder war der Beste darin. | Max | 22,75 s | 3,01 s |

## Offen
- Echte Rückansicht von Cali und überstehende Zweige am Kronenrand: nur mit neuen Zeichnungen (`gemini` mit Schlüssel).
- Einst. 2: Die Helligkeit liegt 7 % unter Einst. 1 (Ziel ±5 %).
