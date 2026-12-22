# Block 08 v4 – nur 82/83

Anlass: Kontrolle (Bericht b6a260a) und Koordination. Durch die Kameraverschiebung in v3 war in 82/83 links unten der Boden offen: Der Himmelston reichte von x 0 bis ca. 210–500 an den unteren Rand. **Muss.**

Änderung (nur 82 und 83, alle anderen Einstellungen sind aus dem Zwischenstand unverändert):
- **Asset D** (`donnerfelsen_05_fels_v9`, abgenommen) ist um **25 %** größer, verankert am rechten Rand. Die Box ist jetzt [0,094, 0,528, 1,0, 1,466]. Damit läuft der Fels rechts weiterhin aus dem Bild, und links reicht der Hügel bis an den Bildrand.
- Toni und das Fass stehen auf dem Fels und sind mitskaliert.
- Das **Kamerazentrum** liegt bei y 0,82 (82) bzw. 0,84 (83). Bisher waren es 0,62 bzw. 0,64. Dadurch reicht der Boden links bis über das untere Drittel.
- Max steht in 83 vorn und ist um denselben Bildbetrag versetzt. Er steht wie in v3 vor dem Fels, von hinten gesehen, und der Kopf ist unverändert klein.

Prüfung: Je Einstellung gibt es 5 Zeitpunkte über die ganze Kamerafahrt (0 / 1,2 / 2,5 / 3,7 / 4,9 s). Geprüft sind die Spalten x 0–19 und x 1900–1919 im unteren Drittel (y ≥ 720), Schwelle Farbabstand < 40 zum Himmel. Ergebnis: **0 Himmelspixel** in allen 10 Bildern. Die Keyframes liegen in `keyframes/`.

Ton: −16,2 LUFS, True Peak −3,3 dBTP, Absenkung unter den Sätzen mindestens 12,8 dB.
