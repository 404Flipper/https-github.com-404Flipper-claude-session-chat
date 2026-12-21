# Beerenkrieg F01 – Prolog, Einstellungen 1–5 · Lieferung v4

**Anlass:** v2-Bericht der Kontrolle (`kontrolle/v2-bericht.md`) und die vorgezogene Korrektur zu Einst. 5 (`kontrolle/v1-vergleich/einst5-muster.py`). Die Koordination hatte das Ergebnis unter `ergebnis/v3/` erbeten. Dort lag aber schon meine erste Umsetzung des v1-Berichts, gepusht, bevor dieser Auftrag hier ankam. Damit v1 bis v3 unverändert bleiben, liegt diese Runde als **v4** vor.

**Datei:** `beerenkrieg-f01-prolog-v4.mp4` · 1920×1080 · 24 fps · 27,0 s · H.264 CRF 23 · **18,7 MB**
**Ohne Sprache** (Vorgabe von Sir): Atmo und Musik bleiben, die Untertitel stehen im Bild, unter den Sätzen ist der Ton abgesenkt.
**Szenen:** `szenen/v4/`. **Keyframes:** `keyframes/` zu den Prüfzeiten 0,5 / 6,5 / 10,8 / 16,8 / 19,5 / 24,5 s, dazu Trommelschlag 3,79 s, Glitzern 9,17 s, Anfang und Ende jeder Einstellung.

## Umsetzung
| Nr | Punkt | Stand und Messung |
|---|---|---|
| 1 Muss | Einst. 5, Max nach Muster | Erledigt mit der neuen Variante `silhouette_muster` in der Werkstatt; sie übernimmt die Werte aus `einst5-muster.py` 1:1. **Quelle** `max_ansicht2.png`, nicht gespiegelt, Blick nach links. **Füllung** #261822, Sheet-Linien innen mit 30 %. **Lichtsaum** #FFD696 nur zur Sonne (links, leicht oben). **Lichthof** 35 % hinter der Figur. **Beerendolden** #782816. **Größe** 55 % der Bildhöhe, Fußpunkt x=1330, y≈846, auf der Felskante (36 px tiefer als das Muster, damit beide Füße auf dem Fels stehen). **Kein Korn** auf der Figur (neu: `ohne_korn`). **Auf Zweien** bewegen sich nur Haarspitzen, Westensaum und Beutel (neu: `wind_bereiche`), der Körper steht. Gemessen: 34 eigene Bilder in 5 s, also eine ruhige Schleife. |
| 2 Muss | Einst. 4, Cali | Dreiviertel-Rückansicht aus `cali_ansicht2.png` (Profil, gespiegelt, Kopf nach rechts). Gesicht, Mütze und Mützenlinie, Tunika, Gürtel, Tasche, Hände und Schleuder sind übermalt; Ärmel und Robe sind geschlossen. **Stiefel:** Schnürung entfernt (Medianfilter-Retusche im Leder), Schaftnaht hinten eingezeichnet, Papierreste zwischen den Stiefeln entfernt. Kopf nach rechts: Da die Figur aus dem Profil kommt, ist die Drehung schon da. Das Ohr ragt aus der Kapuze, das zweite Ohr ist verdeckt. Bei 19,5 s sind keine Schnürsenkel und keine Daumen zu sehen. |
| 3 Sollte | Einst. 2 | Kamera-Zoom 1,5: Der Hintergrund ist 3,0-fach vergrößert, das Büschel 2,9-fach. **Pendelweg 67 px = 3,5 %** der Bildbreite (Schwerpunkt der Beeren, auf Zweien). Helligkeit: Baumflächen ohne Himmel im Mittel 141 gegenüber 152 in Einst. 1, also −7 %. Das Ziel ±5 % ist knapp verfehlt; heller ging nicht, ohne dass der Himmel ausbrennt. Glitzer bei 9,0, 9,5 und 10,25 s. |
| 4 Sollte | Einst. 5, Sonne | Himmel, Sonnenscheibe (148 px = 7,7 % der Bildbreite, tief links) und Gewitterwand stammen aus v1 (`kulissen-ebenen/donnerfelsen_00_himmel.png`). Davor liegt der rote Felshang aus `wiese-mauer-baum.jpg` (3-fach, im Gegenlicht abgedunkelt, mit Lichtkante oben; `donnerfelsen_01_fels.png`). **0,6 % der Bildpunkte über 235.** |
| 5 Sollte | Einst. 4, Laub | Drei Tiefenebenen: hinten kleine, blasse, warme Tupfen; in der Mitte mittlere; vorn große, kühle, dunkle Büschel. Die Lichtung rechts ist hell (seit v3). |
| 6 Sollte | Sätze in der NOTIZ | Siehe Tabelle unten. |
| 7 Kann | Banner/Wimpel mit Textur | Nicht umgesetzt. |
| 8 Kann | Kronenrand Einst. 1 | Nicht umgesetzt. |
| 9 Kann | Filmkorn halbieren | Erledigt (`korn` 0,035 → 0,0175 in allen Einstellungen). |

## Gemessen
- Schnitte bei 6 / 11 / 17 / 22 s.
- Eigene Bilder pro 5 s:

  | Einst. | Eigene Bilder | pro Sekunde | Art |
  |---|---|---|---|
  | 1 | 113 | ~23 | Kamerafahrt |
  | 2 | 61 | 12 | |
  | 3 | 119 | ~24 | Kamerafahrt |
  | 4 | 61 | 12 | |
  | 5 | 34 | ~7 | ruhige Schleife |

- Lautheit −16,1 LUFS (ohne Sprache), MP4 18,7 MB.

## Off-Sätze (TTS-Referenz, nicht im Video)
| Satz | Sprecher | Start | Dauer | LUFS | Grundton |
|---|---|---|---|---|---|
| Das ist der Alte Baum. | Cali | 1,30 s | 1,35 s | −18,2 | 213 Hz |
| Wer ihn hält, hat Munition. | Max | 6,90 s | 1,57 s | −14,3 | 140 Hz |
| Wer ihn verliert, hat nichts. | Cali | 12,40 s | 1,45 s | −17,9 | 213 Hz |
| Früher gab es nur eine Armee. | Cali | 18,00 s | 1,81 s | −18,4 | 221 Hz |
| Meine Armee. Und mein kleiner Bruder war der Beste darin. | Max | 22,75 s | 3,01 s | −13,1 | 141 Hz |

## Offen
- **Cali:** Die Rückansicht bleibt eine Retusche des Profils. Ein echter Rücken mit Kapuzenversatz und vergrößertem rechtem Ohr bräuchte eine neue Zeichnung (`gemini` mit API-Schlüssel). Die Stiefel zeigen weiterhin die Fußform aus dem Profil; die Spitzen ragen nach rechts.
- **Einst. 2:** Die Helligkeit liegt 7 % unter Einst. 1; das Ziel war ±5 %.
- **Einst. 5:** Der vordere Fuß steht an der Abbruchkante leicht über dem Hang.
- Die Kann-Punkte 7 und 8 sind offen.
