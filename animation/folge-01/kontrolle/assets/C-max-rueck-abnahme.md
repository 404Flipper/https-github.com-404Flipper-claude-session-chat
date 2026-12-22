# Asset-Abnahme C – Max von hinten

Geprüft: `max_rueck_v9.png`, `max_rueck_v9_ohne_rarm.png` + `max_rueck_v9_rarm.png`, `max_rueck_silhouette_v9.png` (Branch `claude/beerenkrieg-assets`, Commit e8f8ae4) und die Tafel C. Alle Fassungen lagen auf Blau (Taghimmel). Die Arm-Variante habe ich um den Drehpunkt [0,707; 0,276] bei 0°, 90° und 150° gegen den Körper gelegt (4-fach ohne Glättung). Bilder: `C_rueck_silhouette_arm90.png`, `C_arm_probe_0-90-150.png`.

| Fassung | Rückansicht lesbar | Kontur / Papierweiß | Sheet | Urteil |
|---|---|---|---|---|
| max_rueck_v9 | **ja, sofort**: Hinterkopf mit Haarschopf, Ohren seitlich, Weste mit Rückennaht, Fersen an den Stiefeln, keine Hände von vorn | sauber, 0 Pixel über 240 | Haarfarbe und Weste wie im Sheet, 2 Büschel seitlich, grüne Haut | **ABGENOMMEN** |
| max_rueck_silhouette_v9 | ja: Kopfform, Ohren, Büschel im Gegenlicht | sauber, warmer Lichtsaum; die 4,6 % halbtransparenten Pixel sind der Lichthof | Umriss wie oben | **ABGENOMMEN** |
| Arm-Variante (ohne_rarm + rarm) | Körper ja | **Schulter nicht sauber** (siehe unten) | – | **NICHT ABGENOMMEN** |

Kann-Hinweis zu max_rueck_v9: Der Hinterkopf wirkt durch die gleichmäßigen Strähnenlinien etwas wie eine Haube. 2–3 Strähnen, die über den Umriss hinausstehen, würden ihn lockern. Seil und Beutel des Sheets fehlen; von hinten ist das vertretbar.

## Arm-Variante: Befunde

1. **0°:** An der Schulteroberkante überlagern sich die Konturen von Arm und Körper zu einer kleinen **Doppelkante mit Stufe**.
2. **90° und 150°:** Der Arm setzt mit einer **Spitze** an. Darunter öffnet sich ein **Keil, durch den der Himmel scheint**; die Schulter hat kein Gelenk.
3. **90°:** Der Arm ragt **über die Leinwand hinaus** und wird am rechten Rand **abgeschnitten**, die Hand fehlt (der Arm hat dieselbe Leinwandgröße wie der Körper).
4. Der Arm ist ein steifes Polygon ohne Ellbogen und ohne Faltenlinie im Ärmel.

Anweisungen an die Asset-Werkstatt:
1. Auf `max_rueck_v9_ohne_rarm.png` eine runde **Schulterkappe** malen: Kreis mit Ärmelfarbe und Tuschelinie, Mittelpunkt = Drehpunkt, Radius ≈ halbe Armbreite. Den Arm oben rund statt spitz abschließen, sodass er bei jedem Winkel unter der Kappe liegt.
2. Die Leinwand des Arms (und für die Figur) so groß machen, dass der Arm bei 0–180° ganz hineinpasst (mindestens Drehpunkt ± Armlänge).
3. Den Arm in Oberarm und Unterarm teilen (Ellbogen als zweites Pendel) oder wenigstens eine Ärmelfalte und eine geschlossene Faust zeichnen. Für 53 die Faust mit Büschel als eigene Variante anlegen.
4. Prüfung: bei 0°, 45°, 90°, 135° und 150° auf Blau, 4-fach: keine Lücke, keine Doppelkante an der Schulter, Hand vollständig.

## Welche Fassung gilt wo

| Einst. | Fassung | Begründung |
|---|---|---|
| 15, 22, 25, 35, 68 | max_rueck_v9 | Halbtotale bzw. Totale bei Tag |
| 76, 83 | max_rueck_v9 | Teil E/F, ins Abendlicht grädieren |
| 70 (Off, „Max ungeschützt, aus der Nähe“) | max_rueck_v9, nah | kein Gesicht; Licht Teil E |
| 27 („Donnersippe! Zum Baum!“, Arm hoch) | **Arm-Variante nach Korrektur**, Arm 150°, mit Speedlines | Die Silhouette passt nicht: Teil B ist Tageslicht, Gegenlicht wäre ein Lichtbruch |
| 53 (Wurf) | **Arm-Variante nach Korrektur** mit Büschel in der Faust: 0° → 150° Ausholen mit Hold → nach vorn | Ausholen muss lesbar sein (Block 05 Muss 2). Bis die Korrektur abgenommen ist: max_rueck_v9 und Wurf außerhalb des Bildes ist keine Lösung, also warten. |
| 69, 74 | optional Silhouette | nur wenn das Bild Gegenlicht hat (Teil E, tiefe Sonne) |

Kontinuität für 53: Die Rückansicht zeigt 2 Büschel seitlich. Für die Zählung 5 am Gürtel + 1 in der Hand müssen in 53 mindestens 3 weitere Büschel am Gürtel lesbar sein (über die Hüften verteilt) oder die Zählung über die Vorderansicht in 51/52 erfolgen. Ich empfehle zusätzlich eine Variante mit 5 sichtbaren Büscheln.
