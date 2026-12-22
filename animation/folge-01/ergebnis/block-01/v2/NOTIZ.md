# Block 01 – v2 (Einst. 6–10)

Anlass: `kontrolle/block-01-v1-bericht.md` (Punkte 1–10). Schnitte, Dauern und Untertitelzeiten sind unverändert.
Datei: `block-01.mp4` (23 s). Ton: −16,7 LUFS, True Peak −2,6 dBTP, Bett unter jedem Satz mindestens 9,5 dB tiefer. Die Messung je Satz steht in `ton_pruefung.json`. Prüfausschnitte liegen in `pruefausschnitte_4fach/`.

| Nr | Umsetzung |
|---|---|
| 1 Muss | Einst. 6: Das abgenommene Asset E `assets/korrigiert/cali_hand_beere.png` ist eingesetzt, ohne Ausschnitt. Die Extra-Beere fällt weg. |
| 2 Muss | Einst. 7: Das Papierweiß ist in der Bibliothek entfernt, in `figuren/max/max_ansicht2.png` und `max_ansicht1.png`. Weiße Inseln unterhalb des Kopfes sind jetzt transparent. Bei 7,5 s ist zwischen den Seilen Hintergrund zu sehen. |
| 3 Muss | Einst. 8: Neu ist der Augenausschnitt aus dem abgenommenen Asset A `cali_front_v9.png`, größer skaliert, sodass er alle Ränder auch bei Zoom 1,0 überdeckt. |
| 4 Muss | Einst. 10: Der Boden ist in der Baumebene entfernt (Bibliothek). Die Silhouette endet an der Wurzellinie (Ausschnitt bis 0,848), und der Fuß liegt knapp unter dem Bildrand. So gibt es keinen Teller und keinen Saum. Der Bodenschatten des Prologs liegt jetzt als eigene Ebene vor (`alter-baum-totale_03_bodenschatten.png`). |
| 5 Sollte | Einst. 10: Die Titelkarte `titel` aus effekte_kampf kommt mit dem Orchesterschlag (1,0 s), mittig über dem Baum. |
| 6 Sollte | Untertitel nach dem Werkstatt-Standard: Inter SemiBold 46 px, Kontur 3 px, Off kursiv. |
| 7 Sollte | Einst. 6: alpha_einziehen 3. Die Hand ist so skaliert, dass sie den linken Rand überdeckt und kein Hain-Saum bleibt. |
| 8 Sollte | Einst. 9: Der Ausschnitt ist höher skaliert, kein HG12-Streifen an der Oberkante. Nase und Mund bleiben außerhalb. |
| 9 Sollte | Ton nach dem festen Standard in ton.py: Bett und Musik −9 dB unter jedem Satz, lineare Normierung, Limiter mit Überabtastung. |
| D | Einst. 7: abgenommenes HG10-Asset `donnerfelsen_05_fels_v9.png` eingesetzt (auch schon in den Szenen von Block 02/03 getauscht). |
| 10 Kann | Richtigstellung: In Einst. 7 ist `max_ansicht2.png` eingesetzt. Laut Kontrolle zeigt diese Datei die Vorderansicht. |
