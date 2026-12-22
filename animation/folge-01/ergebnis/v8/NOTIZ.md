# Beerenkrieg F01 – Prolog · Lieferung v8 (Konturen)

**Anlass:** Konturprüfung der Kontrolle (`kontrolle/v6-konturen.md`, 12 Punkte) und die Ergänzung zu Einst. 5 (v7-Nachprüfung). Grundlage ist v7. **Alle Zeiten sind unverändert:** Schnitte 6/11/17/22 s, Dauer 27,0 s, Untertitel, Satzstellen, Ton aus v7.
**Datei:** `beerenkrieg-f01-prolog-v8.mp4` · 1920×1080 · 24 fps · 18,6 MB · ohne Sprechausgabe.
**Prüfausschnitte:** `pruefausschnitte_4fach/` mit 16 Ausschnitten in 4-facher Vergrößerung. Der Dateiname enthält Punkt, Einstellung, Zeit und Pixelbereich.
**Szenen:** `szenen/v8/`.

## Werkstatt: neue, automatische Konturregeln
- **Farbe transparenter Pixel** (`farbe_ausbluten`): gilt jetzt für *alle* geladenen Ebenen und Figuren. Transparente Pixel bekommen die Farbe des nächsten deckenden Pixels, so entstehen beim Skalieren und Verformen keine grauen oder weißen Säume mehr.
- `alpha_einziehen: n`: zieht das Alpha um n px nach innen.
- `kante_haerten: n`: Die weiche Alpha-Kante wird höchstens etwa n px breit.
- `tuschelinie: {farbe, breite, deckkraft}`: Tuschelinie innen an der Kontur.
- `lichtkante_oben: {farbe, breite}`: gemalte Lichtkante nur an der Oberseite (z. B. Felsgrat).
- `saum_aus_unten: Anteil` (bei `silhouette_muster`): kein Lichtsaum und kein Lichthof an der Kontaktfläche, also an den Sohlen.
- `lichter_max: 235` für Ebenen: Aufhellung mit weichem Knie, farbtonerhaltend nach dem hellsten Kanal. Kein Gelbstich, die Beerenkonturen bleiben.
- `rueck_retusche.py`:
  - `auffuellen_flach`: flache Lederfarbe mit einer Schattenstufe; die Außenkontur bleibt.
  - `kopf_bogen`: Die Kapuze wird hinten als runder Bogen mit Tuschelinie geschlossen.

## Punkt für Punkt
| Nr | Stelle | Umsetzung |
|---|---|---|
| 1 Muss | Einst. 1, linker Kronenrand | Die Baumebene ist links um 200 px verbreitert (`alter-baum-totale_01_baum_v8.png`). Am linken Rand ist Laub aus der Krone selbst (gleiches Licht) als unregelmäßig gezackter Rand über die alte Schnittkante hinaus ergänzt. Der alte, hellere Himmel in den Laublücken ist entfernt; dort zeigt sich der neue Himmel. Zweige sind nicht ergänzt, nur Laub. Prüfausschnitte bei 0,5, 3,0 und 5,8 s. |
| 2 Muss | Fliegende Blätter (Einst. 1 und 4) | Entfernt (Effekt `partikel` gestrichen). Einst. 4 hat dadurch 44 eigene Bilder in 5 s (8,8/s). |
| 3 Muss | Einst. 3, Wimpel | Das Tuch ist 12 px nach links gesetzt und überlappt den Mast. Der rote Rest am Pfahl ist mit Pfahltextur übermalt (`wiese-mauer-baum_01_land_v8.png`). |
| 4 Muss | Einst. 5, Doppelkante am Grat | **Himmel ohne den alten v1-Fels** (der war die Ursache des blaugrauen Streifens und der hellen Umrisslinie): `donnerfelsen_00_himmel_ohne_fels.png`. **Fels-Ebene:** Dunst und Saum entfernt (`donnerfelsen_05_fels_sauber.png`), Alpha um 4 px eingezogen, Lichtkante #FFAD66 mit 2,5 px auf die Oberseite gemalt. |
| 5 Sollte | Einst. 2, Stiel | Blattstück und Hintergrund über den Stielen sind entfernt; ein eng gezeichneter Stiel führt bis zum Aufhängepunkt (`vogelbeerbaum-nah_bueschel_v8.png`). |
| 6 Sollte | Einst. 2, überstrahltes Büschel | `lichter_max: 235` mit farbtonerhaltendem Knie. 0,5 % der Bildpunkte liegen über 235, die Beerenkonturen sind sichtbar. |
| 7 Sollte | Einst. 3, Mauerende | Der rötliche Fleck im Gras ist mit Grastextur übermalt, das Mauer-Alpha ist um 2 px eingezogen. |
| 8 Sollte | Einst. 4, Kapuzenöffnung | Der Wangenrest ist übermalt; die Kapuze ist hinten als runder Bogen mit Tuschelinie geschlossen (`cali_rueck34_v8.png`). |
| 9 Sollte | Einst. 4, Stiefelschäfte | Flach im Lederbraun des Sheets mit einer Schattenstufe, ohne Schnürung; die Außenkontur ist durchgezogen. |
| 10 Sollte | Einst. 5, Felsstück | Die Kante folgt der Felskontur. Die Kante ist auf 2 px gehärtet, darüber liegt Himmel (kein blaugrauer Keil mehr, weil der alte Fels aus dem Himmel entfernt ist). |
| 11 Sollte | Einst. 5, Sohlen | `saum_aus_unten: 0.06`: kein Lichtsaum und kein Lichthof an den Sohlen. |
| 12 Sollte | Einst. 1, Kronenrand | `kante_haerten: 2` und eine Tuschelinie #2F3A24 mit 1,5 px auf der ganzen Baumebene. |

## Gemessen
- Schnitte bei 6 / 11 / 17 / 22 s.
- Eigene Bilder in 5 s:

  | Einst. | Eigene Bilder | Art |
  |---|---|---|
  | 1 | 113 | Kamerafahrt |
  | 2 | 61 | |
  | 3 | 119 | Kamerafahrt |
  | 4 | 44 | |
  | 5 | 34 | |

## Offen
- Punkt 1: überstehende *Zweige* sind nicht ergänzt (nur Laub); das ginge nur mit Neuzeichnen.
- Punkt 5: Der neue Stiel ist eine gezeichnete Linie, glatter als die gemalten Stiele.
- Der Pfahlkopf in Einst. 3 ist nach der Übermalung leicht verdoppelt; das sieht man nur in starker Vergrößerung.
