# Sonderprüfung Konturen – Folge 1, Prolog · v6

Geprüft: `ergebnis/v6/beerenkrieg-f01-prolog-v6.mp4` (Branch `claude/beerenkrieg-studio`, Commit 8d903dc), **nur Konturen**: Outlines, Freistellungskanten, Verformung, Nähte, Inpainting, Tuschelinien, Kompression, Untertitel, Übergänge auf Zweien. Auftrag von Phil über die Koordination.

**Methode:** Je Einstellung Anfang, Mitte und Ende, dazu die bewegten Teile (Büschel, Wimpel, Banner, Umhang, Haar, Beutel). Insgesamt 42 Ausschnitte von je 200×150 px, 4-fach ohne Glättung vergrößert (Nearest Neighbor). Für die Übergänge auf Zweien habe ich je 24 aufeinanderfolgende Bilder von Büschel (E2), Wimpel (E3), Umhangsaum (E4) und Max' Haar (E5) verglichen. Gesucht waren Mischbilder (Ghosting) und Sprünge.
Ausschnitte: `v6-konturen/` (Dateiname = Nummer, Einstellung, Stelle, Zeitpunkt). Koordinaten in Pixeln des 1920×1080-Bildes, x von links, y von oben.

## A) Kurzurteil

13 Konturbefunde, davon **4 × Muss** (schon in normaler Größe sichtbar) und **9 × Sollte** (erst in der Vergrößerung deutlich). Sauber sind: Tuschelinien der Figuren (Cali, Max), der Umhangsaum in der Bewegung, das Banner, die Untertitel und die Kompression an Kanten. Übergänge auf Zweien: **kein Ghosting**, keine Mischbilder, keine springenden Kanten.

## B) Befunde

| Nr | Einst. · Zeit | Koordinaten (x, y) | Kategorie | Ist | Schwere |
|---|---|---|---|---|---|
| 1 | E1 · 0,5 s (bis 6 s, wandert mit dem Zoom) | linker Kronenrand x≈565, y 375–525 (bei 3,0 s x≈485) | Freistellungskante | Die Krone endet links in einer **geraden senkrechten Schnittkante**: der Bildrand der Referenz `vogelbeerbaum-nah.jpg`. Ohne Kontur, weich auslaufend. In normaler Größe als „abgeschnittene“ Krone erkennbar. Ausschnitt 01. | Muss |
| 2 | E1 · alle | gesamter Kronenrand, z. B. oben x 860–1060, y 15–165 bei 5,8 s | Freistellungskante | Kronenrand weich verwischt (Übergang ca. 4–6 px), keine Kontur, als Kuppel geglättet. Ausschnitt 02. | Sollte |
| 3 | E1, E4 · durchgehend | z. B. x≈847, y≈143 bei 0,5 s; über Cali x 674–697, y 524–532 bei 17,3 s | Effekt / Fleck | Die fliegenden Blätter und Beeren sind **flache Ovale mit Ring-Kontur** (dunkelgrau, rot, gelbgrün). In normaler Größe wirken sie wie Staub- oder Schmutzflecken auf dem Bild. Auf Calis Robe sieht ein gelbgrünes Oval wie ein Renderfehler aus. Ausschnitte 03, 10. | Muss |
| 4 | E3 · 11,3 s (bis ca. 13 s im Bild) | Mast x 1210–1253, Wimpel ab x≈1265, y≈265 | Naht / Ebene | Der **Wimpel hängt nicht am Mast**: Zwischen Mast und Tuch ist eine Lücke von ca. 12 px. Darunter liegt am Mast ein **roter, verschmierter Rest** des alten, wegretuschierten Wimpels (x 1247–1265, y 305–342). Ausschnitt 06. | Muss |
| 5 | E5 · 22–27 s | Felsoberkante x 1480–1920, y≈630–700 (bei 24,5 s) | Freistellungskante | Entlang der Felsoberkante läuft eine **Doppelkante**: oben ein heller cremefarbener Saum mit ausgefranstem Rand, darunter ein blaugrauer Streifen. Der Fels wirkt wie mit Rand ausgeschnitten. In normaler Größe als heller Strich auf dem Grat sichtbar. Ausschnitt 13. | Muss |
| 6 | E2 · 6–11 s, wandert mit | Stiel des freigestellten Büschels x 955–985, y 172–215 (bei 6,5 s) | Freistellungssaum / Warp | Um den Stiel ist ein **dunkles, kantiges Stück Hintergrund** mit ausgeschnitten. Es pendelt mit dem Büschel über das helle Büschel dahinter. Ausschnitt 04. | Sollte |
| 7 | E2 · 6–11 s | oberes Hintergrund-Büschel x 875–1075, y 60–200 | Überstrahlung | Das Büschel hinter dem freigestellten ist **überstrahlt**: gelbe Lichter ausgebrannt, Beerenkonturen weg, daneben ein hart begrenztes dunkelgrünes Loch. Wirkt neben dem scharfen Vordergrund-Büschel verschmiert. Ausschnitt 05. | Sollte |
| 8 | E3 · 11,3–12,5 s | rechtes Mauerende x≈990–1017, y 795–835 | Inpainting / Ebenennaht | Am rechten Mauerende liegt im Gras ein **rötlich-brauner Schmierfleck**, oben auf der Mauerkante ein heller Saum. Das sind Reste der Trennung von Mauer- und Land-Ebene. Ausschnitt 07. | Sollte |
| 9 | E4 · 17–22 s | Kapuzenöffnung x 782–792, y 307–327 | Retusche | Ein **hautfarbener Streifen mit hellen Sprenkeln** (Rest der übermalten Wange) mit treppiger Kante. Ausschnitt 08. | Sollte |
| 10 | E4 · 17–22 s | Stiefelschäfte x 717–750, y 667–692 | Retusche | Die Medianfilter-Retusche der Schnürung ist als **verwischte, fusselige Fläche** sichtbar, mit ausgefransten Rändern am inneren Schaft beider Stiefel. Ausschnitt 09. | Sollte |
| 11 | E5 · 22–27 s | links neben dem vorderen Stiefel x≈1467–1500, y 708–728 | Naht eingesetztes Stück | Das Felsstück endet mit einer **weichen senkrechten Kante**, darüber ein blaugrauer Rest der fernen Ebene. Ausschnitt 11. | Sollte |
| 12 | E5 · 22–27 s | unter den Sohlen x 1503–1570, y 708–742 | Lichtsaum | Der Lichtsaum läuft **auch unter den Sohlen** zwischen Stiefel und Fels entlang. Dadurch wirken die Füße wieder leicht aufgesetzt. Ausschnitt 12. | Sollte |
| 13 | E1 · 0–6 s | Krone, Lücken im Laub | Freistellung | In den Laublücken scheint der Himmel der Original-Referenz in Weißblau durch. Er passt farblich, ist an der linken Kante aber heller als der neue Himmel (zu sehen in Ausschnitt 01). Wird mit Nr. 1 behoben. | Sollte |

**Ohne Befund (OK):** Max' Silhouette und Haar (sauberer Umriss, gleichmäßiger Lichtsaum, Ausschnitt OK_e5_haar), Calis Robe und Saum in der Bewegung (geschlossene Tuschelinien, keine gedehnten Pixel über 3 aufeinanderfolgende Bilder, OK_e4_saum-3-bilder), Banner (OK_e3_banner), Wimpel bei 14,0 und 16,8 s ab dem Tuch, Steinmauer selbst, Baum am Horizont (E3), Untertitel (gleichmäßige schwarze Kontur, keine Treppen, OK_untertitel), Kompression (keine Blockbildung oder Ringing an Kanten erkennbar).

**Übergänge auf Zweien (gemessen):**

| Stelle | Änderung zwischen den Bildern | Mischbilder |
|---|---|---|
| Büschel E2 | 0 / 18–27 im Wechsel | 0 |
| Umhangsaum E4 | 0 / 1,7–7,9 im Wechsel | 0 |
| Haar E5 | 0 / 1,1–3,8 im Wechsel | 0 |
| Wimpel E3 | jedes Bild 11–17 | 0 (Kamerafahrt auf Einsen) |

Die Zeichnungen wechseln sauber alle 2 Bilder, es gibt keine überblendeten Zwischenbilder und damit kein Ghosting. Die größten Sprünge hat das Büschel (Pendelweg auf Zweien). Sie sind gewollt und erzeugen keine doppelten Kanten.

## C) Anweisungen ans Animationsstudio (zum Kopieren)

```
[Folge 1 · Einst. 1 · Muss]  Befund 1 (+13)
Ist: Linker Kronenrand ist die gerade senkrechte Bildkante der Referenz (x≈565 bei 0,5 s, y 375–525), ohne Kontur, weich; in den Laublücken der alte, hellere Himmel.
Soll: Den linken Kronenrand in alter-baum-totale_01_baum.png neu formen: Blattbüschel und 2–3 Zweige über die Schnittkante hinaus ergänzen (gespiegelte Stücke vom rechten Kronenrand der gleichen Ebene), Rand unregelmäßig wie rechts. Laublücken mit dem neuen Himmel einfärben bzw. transparent machen.
Prüfung: Ausschnitte bei 0,5 / 3,0 / 5,8 s, 4-fach: keine senkrechte gerade Kante, keine weißblauen Flecken heller als der Himmel.

[Folge 1 · Einst. 1 und 4 (überall, wo der Blätter-Effekt läuft) · Muss]  Befund 3
Ist: Fliegende Blätter/Beeren als flache Ovale mit Ring-Kontur; wirken wie Schmutz (z. B. x≈847,y≈143 bei 0,5 s; auf Calis Robe x 674–697,y 524–532 bei 17,3 s).
Soll: Entweder entfernen, oder als lesbare Blätter zeichnen (Fiederblatt-Form, 2 Farbtöne, Größe ≥ 14 px). Sie dürfen nicht über Figuren fliegen, also hinter die Figurenebene legen.
Prüfung: Standbilder 0,5 / 8,5 / 17,3 / 19,5 s in normaler Größe: kein Punkt, der als Fleck gelesen wird; nichts auf Calis Robe.

[Folge 1 · Einst. 3 · Muss]  Befund 4
Ist: Wimpel hat ca. 12 px Abstand zum Mast (x 1253→1265, y≈265 bei 11,3 s); darunter roter verschmierter Rest des alten Wimpels (x 1247–1265, y 305–342).
Soll: Wimpel-Requisite so setzen, dass die Mastseite des Tuchs den Mast um 2–3 px überlappt und mit dem Mast mitfährt (gleiche Ebene/Tiefe). Roten Rest in wiese-mauer-baum_01_land_ohne-wimpel.png mit Mastholz bzw. Gras übermalen.
Prüfung: Ausschnitt 11,3 s, 4-fach: Tuch sitzt am Mast, kein roter Fleck darunter.

[Folge 1 · Einst. 5 · Muss]  Befund 5
Ist: Doppelkante auf der Felsoberkante (x 1480–1920, y≈630–700 bei 24,5 s): heller cremefarbener Saum mit Fransen, darunter blaugrauer Streifen.
Soll: In donnerfelsen_01_fels.png die Alpha-Kante um 3–4 px nach innen ziehen (Saum der Referenz entfernen). Die „Lichtkante oben“ als gemalte Linie von 2–3 px in #FFAD66 auf den Fels setzen, nicht als Rest des Hintergrunds. Den blaugrauen Streifen im Himmel-Layer unter der Kante mit dem angrenzenden Himmel schließen.
Prüfung: Ausschnitt 24,5 s bei x 1700–1900, 4-fach: eine einzige warme Lichtlinie auf dem Grat, kein blaugrauer Streifen.

[Folge 1 · Einst. 2 · Sollte]  Befund 6
Ist: Dunkles kantiges Hintergrundstück um den Stiel des freigestellten Büschels (x 955–985, y 172–215), pendelt mit.
Soll: Maske von vogelbeerbaum-nah_bueschel.png am Stiel enger schneiden; nur Stiel und Zweiglein, Hintergrund transparent.
Prüfung: Ausschnitte 6,5 / 7,25 / 8,0 s, 4-fach: kein dunkler Fleck, der mit dem Stiel wandert.

[Folge 1 · Einst. 2 · Sollte]  Befund 7
Ist: Oberes Hintergrund-Büschel (x 875–1075, y 60–200) überstrahlt, Beerenkonturen weg.
Soll: Aufhellung (Faktor 1,18) dort per Maske zurücknehmen oder Lichter bei 235 begrenzen, sodass die Beerenkonturen sichtbar bleiben.
Prüfung: Ausschnitt 6,3 s, 4-fach: Beeren einzeln mit Kontur, kein Gelb über 245.

[Folge 1 · Einst. 3 · Sollte]  Befund 8
Ist: Rötlich-brauner Schmierfleck im Gras am rechten Mauerende (x≈990–1017, y 795–835 bei 11,3 s), heller Saum auf der Mauerkante.
Soll: Fleck in der Land-Ebene mit Grastextur übermalen; Alpha-Kante der Mauer-Ebene um 2 px einziehen.
Prüfung: Ausschnitt 11,3 s, 4-fach: Gras ohne Rotfleck, Mauerkante ohne hellen Saum.

[Folge 1 · Einst. 4 · Sollte]  Befund 9
Ist: Hautfarbener Streifen mit hellen Sprenkeln an der Kapuzenöffnung (x 782–792, y 307–327).
Soll: In cali_rueck34.png Rest der Wange entweder ganz mit Kapuzeninnen-Grau (Schattenstufe) übermalen oder als saubere Wangenlinie mit Kontur zeichnen.
Prüfung: Ausschnitt 19,5 s, 4-fach: keine Sprenkel, glatte Kante.

[Folge 1 · Einst. 4 · Sollte]  Befund 10
Ist: Verwischte, fusselige Retuschefläche an den Stiefelschäften (x 717–750, y 667–692).
Soll: Schäfte flach im Stiefelbraun des Sheets mit einer Schattenstufe übermalen, Schaftkontur als durchgehende Tuschelinie nachziehen.
Prüfung: Ausschnitt 19,5 s, 4-fach: Schäfte glatt, Kontur geschlossen.

[Folge 1 · Einst. 5 · Sollte]  Befund 11
Ist: Felsstück unter Max endet links mit weicher senkrechter Kante (x≈1467–1470, y 708–775), darüber blaugrauer Rest (x 1470–1500, y 708–728).
Soll: Linke Kante des Felsstücks der Felskontur folgen lassen (unregelmäßig), Rest mit Himmel schließen.
Prüfung: Ausschnitt 24,5 s, 4-fach: keine senkrechte Kante, kein blaugrauer Fleck.

[Folge 1 · Einst. 5 · Sollte]  Befund 12
Ist: Lichtsaum der Silhouette läuft auch unter den Sohlen (x 1503–1570, y 708–742).
Soll: Lichtsaum unten an den Sohlen auf 0 setzen (Maske: Saum nur oberhalb der Fußsohlenlinie).
Prüfung: Ausschnitt 24,5 s, 4-fach: Sohle liegt dunkel direkt auf dem Fels, kein heller Strich dazwischen.

[Folge 1 · Einst. 1 · Sollte]  Befund 2
Ist: Kronenrand weich verwischt (Übergang 4–6 px), ohne Kontur.
Soll: Alpha-Kante der Kronen-Ebene härten (Übergang ≤ 1–2 px) und eine dunkle Tuschelinie von 1–2 px in #2F3A24 entlang des Außenrands ziehen, unterbrochen wie bei Blattbüscheln.
Prüfung: Ausschnitt 5,8 s oben (x 860–1060, y 15–165), 4-fach: klarer Rand, kein Weichzeichner-Saum.
```

## D) Urteil

**Nacharbeit (Konturen).** Die Freigabe von v6 für Bild, Ton und Timing bleibt bestehen. Für Phils Anspruch „nirgends Schmierstellen, auch nicht in der Vergrößerung“ müssen die 4 Muss-Befunde behoben werden. Die 9 Sollte-Befunde sind in einer Runde mit erledigt, weil fast alle in denselben Ebenen-PNGs liegen. Die Nachprüfung beschränkt sich auf die genannten Ausschnitte.

## Grenzen

- Stichproben: 42 Ausschnitte plus 4 Bildfolgen à 24 Bilder, keine lückenlose Prüfung jedes Bildpunkts.
- Die Koordinaten der Einstellungen 1 und 3 gelten für den genannten Zeitpunkt; durch Zoom bzw. Schwenk wandern die Stellen.
- Die Ausschnitte im Ordner sind PNG ohne Glättung. Die Montage-Vorschauen habe ich nicht abgelegt.

## Nachtrag: Einst. 5 in v7 (Commit 229fe51)

Laut Koordination ändert v7 gegenüber v6 nur Einst. 5. Die Einstellungen 1–4 gelten deshalb wie oben geprüft; Einst. 5 habe ich an v7 nachgeprüft: 22,3 / 24,5 / 26,4 s, 4-fach ohne Glättung. Ausschnitte `v6-konturen/v7_*.png`.

| Befund | Status in v7 | Befund v7 |
|---|---|---|
| 11 Felsstück-Naht (Sollte) | **teilweise** | Keine senkrechte Kante mehr; das Felsstück läuft schräg nach links aus und folgt dem Grat. **Offen:** ein schmaler, weicher, blaugrauer Keil zwischen Felsstück und Himmel bei x 1457–1500, y 708–735, unscharf auslaufend, in allen drei Zeitpunkten gleich. Das ist der Rest, den das Studio selbst als offen meldet. Ausschnitt v7_11. |
| 5 Doppelkante Felsoberkante (Muss) | **offen** | Unverändert: heller Saum mit Fransen und darunter ein blaugrauer Streifen entlang des Grats, rechts von Max (x 1700–1900, y≈630–700) und links unterhalb (x 1200–1400, y≈745–790). Ausschnitte v7_13, v7_13b. |
| 12 Lichtsaum unter den Sohlen (Sollte) | **offen** | Heller Strich weiter unter dem vorderen Stiefel (x 1497–1557, y 708–722). Ausschnitt v7_12. |

Zusätzliche Anweisung für v7:

```
[Folge 1 · Einst. 5 · Sollte]  Befund 11 (Rest)
Ist: blaugrauer, weich auslaufender Keil zwischen Felsstück und Himmel (x 1457–1500, y 708–735 bei 24,5 s).
Soll: Keil im Himmel-Layer donnerfelsen_00_himmel.png mit dem angrenzenden Himmelton (Creme-Gold) übermalen, harte Kante am Felsstück, kein Weichzeichner.
Prüfung: Ausschnitt 24,5 s, 4-fach: zwischen Fels und Himmel nur eine Kante, keine bläuliche Fläche.
```

Urteil unverändert: **Nacharbeit (Konturen)**. Die Muss-Befunde 1, 3, 4 (Einst. 1–4, v6) und 5 (Einst. 5, v7) sind offen.
