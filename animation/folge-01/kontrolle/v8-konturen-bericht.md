# Nachprüfung Konturen – Folge 1, Prolog · v8

Geprüft: `ergebnis/v8/beerenkrieg-f01-prolog-v8.mp4` (Branch `claude/beerenkrieg-studio`, Commit 5967017) gegen `v6-konturen.md` samt v7-Nachtrag. Ich habe eigene Ausschnitte an denselben Stellen wie in v6 gezogen, 4-fach ohne Glättung, und nicht nur die Ausschnitte des Studios verwendet. Zusätzlich habe ich die ganzen Bilder bei 0,5, 5,8 und 24,5 s auf neue Fehler abgesucht. Ausschnitte: `v8-konturen/`.

## Befunde aus v6/v7

| Nr | Stelle | Status | Befund v8 |
|---|---|---|---|
| 1 Muss | E1 linker Kronenrand | **teilweise** | Die gerade Schnittkante ist weg, der Rand ist unregelmäßig, der alte Himmel in den Lücken ist entfernt. **Neu:** Das ergänzte Laub zeigt am Rand **waagerechte, kammartige Schlieren**, gleich lange „Finger“ wie bei gezogenen Randpixeln, z. B. x 450–520, y 380–520 bei 0,5 s (Ausschnitt 01). Erst in der Vergrößerung deutlich, aber eine Schmierstelle. |
| 2 Muss | Fliegende Ovale | **erfüllt** | Keine Partikel mehr in E1 und E4, Calis Robe ist sauber. |
| 3 Muss | E3 Wimpel am Mast | **erfüllt** | Das Tuch sitzt am Mast, der rote Rest ist übermalt. Wie vom Studio gemeldet, ist der Pfahlkopf leicht verdoppelt: links oben eine zweite Kontur und lose dunkle Pixel (x 1215–1230, y 260–290), nur in der Vergrößerung (Ausschnitt 03). |
| 4 Muss | E5 Doppelkante Grat | **erfüllt** | Rechts (x 1700–1900) und links (x 1200–1400) gibt es eine einzige warme Lichtkante, keinen blaugrauen Streifen. |
| 5 Sollte | E2 Stiel | **erfüllt, mit Hinweis** | Kein dunkles Stück mehr. Der neue Stiel ist eine gerade, gleich dicke graue Linie über dem Hintergrund-Büschel und wirkt wie ein Stab (x≈960–975, y 115–215, Ausschnitt 05). |
| 6 Sollte | E2 überstrahltes Büschel | **erfüllt** | Beerenkonturen sichtbar, kein Gelbstich. |
| 7 Sollte | E3 Mauerende | **erfüllt** | Kein Rotfleck, Mauerkante ohne hellen Saum. |
| 8 Sollte | E4 Kapuze | **erfüllt** | Kapuze hinten geschlossen, glatte Tuschelinie, kein Wangenrest. |
| 9 Sollte | E4 Stiefel | **erfüllt** | Flach mit einer Schattenstufe, Kontur geschlossen. |
| 10 Sollte | E5 Felsstück | **erfüllt** | Die Kante folgt der Felskontur, kein blaugrauer Keil. |
| 11 Sollte | E5 Sohlen | **erfüllt** | Kein Lichtsaum mehr zwischen Sohle und Fels. |
| 12 Sollte | E1 Kronenrand oben | **erfüllt** | Harte Kante mit dunkler Tuschelinie. |

## Neue Befunde in v8

| Nr | Einst. · Zeit | Koordinaten | Ist | Schwere |
|---|---|---|---|---|
| N1 | E1 · 0–6 s (bei 0,5 s gemessen) | Baumfuß: linkes Ende x≈723–733, rechtes Ende x≈1210–1217, y 830–862 | Unter dem Stamm liegt eine **flache Erdscheibe mit unscharf abgeschnittenen senkrechten Enden**, der Rest des Bodens der Baumebene. Auch in normaler Größe als „Teller“ unter dem Baum sichtbar. Ausschnitte N1 links und rechts. | Muss |
| N2 | E5 · 22–27 s (bei 24,5 s) | ferner Höhenzug x 780–840, y 855–885 | Im fernen Höhenzug sitzt eine **rechteckige Stufe mit senkrechten Kanten**. Sie ist ein Rest vom Entfernen des alten v1-Felsens aus dem Himmel; in v7 lag an dieser Stelle noch die Felskante. In normaler Größe links unter dem Untertitel sichtbar. Ausschnitt N2. | Muss |

## Anweisungen ans Studio

```
[Folge 1 · Einst. 1 · Muss]  N1
Ist: Flache Erdscheibe unter dem Stamm mit unscharf abgeschnittenen senkrechten Enden (x≈723–733 und 1210–1217, y 830–862 bei 0,5 s).
Soll: Den Boden in alter-baum-totale_01_baum_v8.png unter der Wurzellinie entfernen (Alpha 0). Den Wurzelansatz mit Gras und Schatten aus alter-baum-totale_00_himmel-huegel.png in den Hügel übergehen lassen: weicher Bodenschatten als flache Schattenstufe, keine Kante.
Prüfung: Ausschnitte 0,5 und 5,8 s am Baumfuß, 4-fach: keine senkrechten Enden, kein Teller.

[Folge 1 · Einst. 5 · Muss]  N2
Ist: Rechteckige Stufe mit senkrechten Kanten im fernen Höhenzug (x 780–840, y 855–885 bei 24,5 s).
Soll: Den Höhenzug in donnerfelsen_00_himmel_ohne_fels.png an dieser Stelle als durchgehende, leicht gewellte Linie nachmalen (Farbe und Höhe wie links und rechts daneben).
Prüfung: Ausschnitt 24,5 s, 4-fach: keine senkrechte Kante im Höhenzug.

[Folge 1 · Einst. 1 · Sollte]  1 (Rest)
Ist: Waagerechte, kammartige Schlieren im ergänzten Laub am linken Kronenrand (x 450–520, y 380–520 bei 0,5 s; wandert mit dem Zoom).
Soll: Den Rand mit eingesetzten Laubbüscheln aus der Krone schließen (Stücke kopieren, drehen, mit Tuschelinie), nicht mit gezogenen Randpixeln. Gleich lange waagerechte Finger vermeiden.
Prüfung: Ausschnitte 0,5 / 3,0 / 5,8 s, 4-fach: keine parallelen waagerechten Streifen.

[Folge 1 · Einst. 3 · Kann]  3 (Rest)
Ist: Pfahlkopf leicht verdoppelt (zweite Kontur links oben, lose Pixel; x 1215–1230, y 260–290 bei 11,3 s).
Soll: Doppelte Kontur und lose Pixel übermalen, Pfahlkopf mit einer Kontur.
Prüfung: Ausschnitt 11,3 s, 4-fach.

[Folge 1 · Einst. 2 · Kann]  5 (Hinweis)
Ist: Stiel als gerade, gleich dicke graue Linie.
Soll: Stiel leicht gebogen, oben dünner, in Braungrün wie die gemalten Stiele.
Prüfung: Ausschnitt 6,5 s, 4-fach.
```

Fehlende Zweige an der Krone (vom Studio gemeldet) sind kein eigener Mangel, solange der Rand ohne Schlieren geschlossen ist.

## Urteil

**Nacharbeit, klein.** 11 der 12 Befunde aus v6/v7 sind erfüllt, Nr. 1 teilweise. Neu sind zwei Muss-Befunde (N1 Erdscheibe am Baumfuß, N2 Stufe im Höhenzug), beide in normaler Größe sichtbar und mit wenig Aufwand zu beheben. Die Nachprüfung beschränkt sich auf die vier genannten Ausschnitte (N1, N2, Nr. 1, Nr. 3). Block 01 kann parallel beginnen, aber erst nach den Konturregeln aus v8: Boden und Ränder freigestellter Ebenen gehören mit zur Prüfung.
