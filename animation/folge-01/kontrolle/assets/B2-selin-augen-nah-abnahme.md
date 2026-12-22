# Asset-Abnahme B2 – Selins Augen nah (für 86)

Geprüft: `selin_augen_nah_v9.png` (2400×1350, Commit 3bf23f9) mit Leucht- und Maskenebene, dazu die Tafel. Bilder: `B2_selin_augen_nah_halb.png`, `B2_iris_4fach.png`.

| Punkt | Ergebnis |
|---|---|
| Irisrand 4-fach | **frei von Treppen**, glatte Kanten, sauberer Glanzpunkt |
| Farben zu B | Iris orange mit dunklerer Oberhälfte, Pupille dunkelbraun: passt zu B |
| Haut lila | ja |
| Augenform | mandelförmig mit Wimpernflügel außen: OK |
| **Stil** | **passt nicht** zu den übrigen Assets und zum Sheet |
| Masken-Insel (Ansicht 1) | laut Commit entfernt, nicht gesondert nachgeprüft |

Zum Stil:
- Die Großaufnahme ist eine **glatte Vektorgrafik**: flache Flächen ohne Struktur, gleichmäßig dünne Linien, Brauen als gerade Balken, Haare als symmetrische Zackenreihe. Das ist genau der Clip-Art-Look, den Phil in v1 (Einst. 2, 4, 5) als „zu simpel“ abgelehnt hat.
- Im Sheet sind Selins Augen scharf geschnitten: kantige Brauen, die zur Nasenwurzel abfallen, kräftige obere Lidlinie mit Wimpern, Schraffur unter dem Auge, Sommersprossen und Strähnen über der Stirn.
- Bei 86 folgt die Großaufnahme direkt auf 85 (Sheet-Look). Der Bruch wäre auffällig.
- Außerdem endet das Bild unten mit leerer lila Fläche. Im Sheet sitzt der schwarze Schal bis knapp unter die Augen; bei 16:9 gehört er unten ins Bild (Synchro, Wiedererkennung).

**Urteil B2: NICHT ABGENOMMEN.**

Anweisungen an die Asset-Werkstatt:
1. Die Augenpartie aus `selin_ansicht1_v9.png` nehmen und hochskalieren (Lanczos oder Anime-Upscaler) statt sie neu als Vektor zu zeichnen. Danach **nur die Iris** durch die glatte neue Iris aus B2 ersetzen (Maske genau auf den Irisrand). So bleiben Brauen, Lidlinien, Wimpern, Schraffur, Sommersprossen und Strähnen im Sheet-Stil, und die Iris ist treppenfrei.
2. Die Tuschelinien nach dem Hochskalieren nachschärfen (eine Stufe), keine weichen Ränder.
3. Unten den schwarzen Schal bis etwa 20 % Bildhöhe ins Bild nehmen.
4. Prüfung: neben `selin_ansicht1_v9.png` gestellt, gleiche Linienführung; Irisrand 4-fach ohne Treppen; Schal sichtbar.
