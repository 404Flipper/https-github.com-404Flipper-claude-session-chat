# Block 08 v1: Erstprüfung (Einst. 80–86, Finale)

Geprüft: Branch `claude/beerenkrieg-studio`, Commit e3287ea, `ergebnis/block-08/v1/block-08.mp4` (35 s). Prüfgrundlage: `block-06-08-vorab.md`.

Messungen:
- `zeiten.json`, mpdecimate, ebur128.
- Mittlere Bildfarbe je Einstellung (64×36), Ausschnitte.

Bilder: `block-08-v1/`.

## A) Kurzurteil

**FREIGABE mit Auflage** (1 Sollte). Synchro, Kontinuität und Finale stimmen. Nur das Abendlicht in 82/83 fällt aus der Reihe.

## B) Schwerpunkte

| Punkt | Befund | Urteil |
|---|---|---|
| Abendgold | Am Stamm (80, 84, 85) einheitlich warm: Rot−Blau im Mittel 35–37, Himmel 20–30. **In 82/83 (HG10) ist der Himmel fast neutral bis kühl** (Himmel Rot−Blau ≈ 10), das Bild insgesamt heller und blasser. | Sollte |
| 80 Brökk | Totale, Figur < ⅓ Bildhöhe, Hängend-Asset mit Spritzern, Cali von hinten, Kessel steht | OK |
| 81 Pip | an den Wurzeln, kein Satz, Kessel steht | OK |
| 82 Toni | Profil, trauriges Asset, Mund geschlossen. Die Verschmierung der Brille ist in dieser Größe kaum zu erkennen (Brille auf der Stirn). | OK (Hinweis) |
| 83 Max | Von hinten, Drehung der ganzen Figur, keine Kopfdrehung zum Gesicht. 3 + 1 = **4 Büschel**. Erster Satz im Bild ohne Gesicht, zweiter Off und kursiv. | OK |
| 84 | Totale mit Pip, Brökk, Fenja und Cali. Der volle Kessel `kessel_42` steht zwischen den Wurzeln, alle sind unverletzt, Cali ist Off. | OK |
| 85 | Kamera in die Krone. Selin mit lila Haut im Laub, die Augen öffnen sich, das Leuchten ist orange. Der Baum ist unverwandelt. | OK |
| 86 | B2 v5 bildfüllend, Iris orange mit Leuchten, Rand gefüllt, ENDE | OK |
| Bewegung | 358 von 840 Bildern verschieden, also ≈ 10/s (viele Holds, passend zum ruhigen Finale) | OK |
| Ton | −16,2 LUFS, Spitze −3,3 dBFS | OK |

## C) Anweisung ans Studio

```
[Folge 1 · Einst. 82, 83 · Sollte]
Ist: Der HG10-Himmel ist fast neutral bzw. kühl, das Bild heller als die Stamm-Einstellungen
     (Himmel Rot−Blau ≈ 10 statt 20–30).
Soll: Dasselbe Abendgold-Grading wie in 80/84 (Wärme 1,35), Himmel warm, Fels im Gegenlicht etwas dunkler.
Prüfung: mittlere Farbe des oberen Bildsechstels, Rot−Blau ≥ 20.
```

## D) Urteil

**Block 08 v1: FREIGABE mit Auflage** (Grading 82/83).

## Nachprüfung v2 (Commit 39f51f5)

| Punkt | Befund | Urteil |
|---|---|---|
| Grading 82/83 | Rot−Blau im oberen Sechstel 21,9 bzw. 22,2 (80/84: 19,8 bzw. 20,0); gesamt warm. Das Abendgold ist durchgehend. | erfüllt |
| **Rechter Bildrand 82/83** | Die HG10-Kulisse **endet bei x≈1770–1790 mit einer harten senkrechten Kante**. Rechts davon steht nur Himmelsfarbe, Fels und Boden fehlen. Bild `v2_e82_e83_rechter_rand.png`. **Das war schon in v1 so; ich habe es in der Erstprüfung übersehen.** | Muss |
| Ton | −16,2 LUFS, Spitze −3,3 dBFS | OK |

```
[Folge 1 · Einst. 82, 83 · Muss]
Ist: Die Kulisse HG10 endet rechts bei x≈1770–1790 mit senkrechter Kante, dahinter nur Himmel.
Soll: Die Kulisse bis zum rechten Bildrand füllen: Asset D etwas größer skalieren oder den Ausschnitt nach links verschieben.
      Fels und Boden laufen aus dem Bild.
Prüfung: Spalte x 1900–1919 bei 11,5 s und 16 s enthält Fels bzw. Boden.
```

**Block 08 v2: Nacharbeit** (nur dieser eine Punkt; ein neuer Durchlauf von 82/83 genügt).

## Nachprüfung v3 (Commit f65e23e)

| Punkt | Befund | Urteil |
|---|---|---|
| Rechter Rand 82/83 | Fels läuft aus dem Bild: In der Spalte x 1900–1919 sind bei 9,5 / 11,5 / 13,5 / 16 / 19,5 s ca. 480–500 Zeilen Fels | erfüllt |
| **Linke untere Ecke 82/83** | Durch die Verschiebung ist jetzt **links unten der Boden offen**. Von x 0 bis ca. 210–500 reicht die Himmelsfarbe bis an den unteren Bildrand (mittlere Farbe unten links gleich der Himmelsfarbe oben). Der Hügel endet mit einer weichen Kuppe im Bild. Bild `v3_e82_linke_ecke.png`. | Muss |
| Ton | −16,2 LUFS, Spitze −3,3 dBFS | OK |

```
[Folge 1 · Einst. 82, 83 · Muss]
Ist: Links unten ist kein Boden; die Himmelsfarbe reicht bis an den unteren Bildrand (x 0 bis ca. 210–500).
Soll: Asset D so skalieren, dass es BEIDE Seitenränder füllt (bei Zentrum 0,68 ca. 10–15 % größer),
      oder links eine Bodenebene (Wiese bzw. Hang aus Land v9) unter den Hügel legen.
Prüfung: Spalten x 0–19 und x 1900–1919, unteres Drittel: kein Himmelston.
```

**Block 08 v3: Nacharbeit** (nur dieser Punkt).

## Nachprüfung v4 (Commit 286176e)

| Punkt | Befund | Urteil |
|---|---|---|
| Ränder über die Fahrt | Bei 9,2 / 10,5 / 12 / 13,8 / 14,2 / 16 / 18 / 19,8 s ist in den Randspalten links und rechts (unteres Drittel) und in der untersten Bildzeile **kein Himmelston** zu messen (Anteil 0 %). Alle Ränder sind gefüllt. | erfüllt |
| **Maßstab 83** | Durch Asset D +25 % und Toni in Brusthöhe am Grat ist **Toni jetzt größer als Max**, obwohl Max näher an der Kamera steht. Tonis Kopf ist ca. 150 px hoch, der von Max ca. 100 px (Faktor ≈ 1,5). Im Sheet ist Max größer als Toni, und Max steht vorn. Die Perspektive kehrt sich also um, und Toni wirkt riesig. Fass und Toni sind auch gegenüber 82 v3 stark vergrößert. Bild `v4_e80_82_83_84.png`. | Muss |
| 82 allein | Als nähere Einstellung (Toni ohne Bezugsfigur) für sich vertretbar | OK |
| Ton | unverändert (−16,2 LUFS, Spitze −3,3 dBFS) | OK |

```
[Folge 1 · Einst. 83 (und 82 für die Anschlussgröße) · Muss]
Ist: Toni (hinten am Grat) ist ca. 1,5× so groß wie Max (vorn).
Soll: Toni und Fass wieder auf die Größe von v3 setzen (nur die Kulisse +25 %), oder Max so vergrößern,
      dass sein Kopf ≥ 1,2× Tonis Kopf ist (Max steht näher). Fußlinie von Max am unteren Bildrand.
Prüfung: Kopfhöhen messen, Max > Toni.
```

**Block 08 v4: Nacharbeit** (nur Maßstab 83, die Ränder sind gelöst).

## Nachprüfung v5 (Commit 6156fac)

| Punkt | Befund | Urteil |
|---|---|---|
| Maßstab 83 | Max vorn ist jetzt deutlich größer als Toni am Grat (Kopf laut Studio 135 zu 95 px, nach Augenmaß bestätigt). Toni steht hinter der Gratkante, der Unterkörper ist verdeckt. Der Faktor ≈ 0,7 passt zu einer Tiefe von einigen Schritten bis zum Grat. | erfüllt |
| Verhältnis zu 80/84 | Andere Einstellungsgrößen (Totale am Stamm gegen Halbnahe am Fels), also keine Anschlussgröße. Die Proportionen zwischen den Figuren (Max > Toni) entsprechen dem Sheet. | OK |
| Abweichung von der Anordnung | Toni steht auf 70 % statt 100 % der v3-Größe. Das ist begründet und von der Koordination gebilligt; mit Max als Bezug ist es richtig. | OK |
| Ränder | Bei 9,2 / 12 / 14,2 / 16 / 19,8 s kein Himmelston an den Rändern und an der Unterkante | erfüllt |
| Ton | −16,2 LUFS, Spitze −3,3 dBFS | OK |

**Block 08 v5: FREIGEGEBEN.**
