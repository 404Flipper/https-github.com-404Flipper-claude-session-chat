# Block 06 v1: Erstprüfung (Einst. 56–68 mit 59a, 60a, 61a)

Geprüft wurde Branch `claude/beerenkrieg-studio`, Commit b6f8be8, Datei `ergebnis/block-06/v1/block-06.mp4` (69,0 s). Prüfgrundlage: `block-06-08-vorab.md`.

Messungen:
- Szenenschnitte, `zeiten.json`, mpdecimate, ebur128.
- Je Einstellung Mittelbilder und Ausschnitte bis 4-fach.

Bilder: `block-06-v1/`.

## A) Kurzurteil

**Nacharbeit.** Es gibt 3 Muss-Punkte, alle in 57, 58 und 61, dazu 4 Sollte. Die Synchro ist durchgehend sauber, ebenso der Ton und die Kontinuität von Brille, Büscheln und Trank. 59 ist ein Platzhalter und wird nicht bewertet.

## B) Allgemein

| Punkt | Messung | Urteil |
|---|---|---|
| Dauern | 4,5,5,4,3,4,2,6,2,5,5,5,5,4,5,5 s = 69 s, wie `zeiten.json` | OK |
| Bewegung | 835 von 1656 Bildern sind verschieden, also ≈ 12/s | OK |
| Ton | −16,3 LUFS, Spitze −2,6 dBFS | OK |
| Synchro | 57 Gesicht am Boden; 58 kein Kopf; 60, 63, 64 Profil; 65 Schnitt unter der Nase; 67 Figur < ⅕; 68 von hinten, Off kursiv | OK |
| 56 Fenja ohne Flecken | ja | OK |
| 62/63 Brille | Profil bzw. klein, Brillen-Asset H | OK |
| 65 Pip gibt keinen Trank | ja | OK |
| 67 Grimm trägt Toni | nur Totale, `_klein`, Figur < ⅕ | OK |
| 68 Büschel | 3 am Gürtel + 2 an Schnüren = 5 | OK |
| 60a Cali-Augen `--cel` | graue Augen, Cel-Flächen, Ränder gedeckt | OK |

## C) Mängel

| Einst. | Kategorie | Befund | Schwere |
|---|---|---|---|
| 57 | Auflage Asset L | **Die Füße sind nicht vollständig abgedeckt.** Zwischen den Grashalmen ist die rosa Fußsohle bzw. der Unterschenkel klar zu sehen (bei 6,5 s, x≈1100–1200, y≈960–1020). Bild `e57_fuesse_4fach`. | Muss |
| 58 | Asset-Einsatz / Kontinuität | **Das Hängend-Asset Q v3 in Nahaufnahme.** Abgenommen war es nur für die Totale 40. Hier sind die flachen, rosafarbenen Unterarm-Lappen mit Vektorkontur bildgroß zu sehen (`e58_unterarm`). Außerdem sind **auf der Schürze keine Spritzer zu erkennen**, nur die Stofftextur (`e58_schuerze`); laut Vorab sind die Spritzer ab 58 Pflicht. | Muss |
| 61 | Kontinuität | **Der Kessel fehlt.** In 57, 60 und 64 steht er links zwischen den Wurzeln. In 61 steht Cali genau an dieser Stelle, und der Kessel ist entfernt. Er gehört **hinter** Cali (Ebene tiefer), nicht weg. Teilweise verdeckt ist in Ordnung, ganz weg ist ein Bruch. Bild `e60_e61_kessel`. | Muss |
| 60 | Achse | Fenja ruft „Rechts! Der Goblin!“, blickt im Profil aber **nach links** (die NOTIZ sagt rechts) | Sollte |
| 59a, 61a | Stil | Das Geröll besteht aus gleichförmigen, flachen grauen Klecksen, gleichmäßig über die Wiese gestreut. Es wirkt wie ein Muster, nicht wie eine Halde, und es gibt keinen Steinschatten. | Sollte |
| 57 | Stil | Das Grasbüschel ist ein sattgrünes Vektorbüschel mit harten Spitzen; es hebt sich vom gemalten Gras ab. Daneben schwebt ein weißer Glitzer-Stern. | Sollte |
| 56 | Stil | Die fallenden Fiederblätter sind kleine Doppelpfeil-Zeichen („»“), keine Blätter | Sollte |
| 61 | Notlösung | Der Wurfarm v2 sitzt als einzelner Ärmel neben der Kapuze, ohne Schulteransatz (wie 48, Kann) | Kann |

## D) Anweisungen ans Studio

```
[Folge 1 · Einst. 57 · Muss]
Ist: Zwischen den Grashalmen sind Pips Fuß und Unterschenkel zu sehen.
Soll: Das Grasbüschel deckt die Füße lückenlos ab: dichter, oder ein zweites Büschel dahinter.
      Alternativ die Bildkante so setzen, dass die Füße außerhalb liegen.
      Den Glitzer-Stern entfernen. Das Büschel im Gras-Ton der Kulisse malen (eine Schattenstufe).
Prüfung: 4-fach bei 5,0 / 6,5 / 8,5 s: kein Hautpixel links von Pips Hose.

[Folge 1 · Einst. 58 · Muss]
Ist: Brökk ab der Brust mit dem Hängend-Asset (nur für die Totale 40 freigegeben),
     Unterarm-Lappen groß im Bild; auf der Schürze keine Spritzer.
Soll: Den Ausschnitt so legen, dass die Unterarme außerhalb liegen (Schürze, Brust, Bart-Unterkante,
      Arme ab dem Ellbogen aus dem Bild), oder broekk_ansicht1_ohne_kessel_spritzer_v9 mit dem
      Sheet-Arm verwenden. Die Spritzer (Asset G) müssen sichtbar sein.
Prüfung: Bild bei 11 s, Spritzer erkennbar, kein Unterarm-Lappen.

[Folge 1 · Einst. 61 · Muss]
Ist: Der Kessel ist herausgenommen.
Soll: Der Kessel steht an der festen Position (kessel_position.json), eine Ebene HINTER Cali;
      Teilverdeckung durch Cali ist erlaubt. Oder Cali so weit nach rechts setzen, dass der Kessel daneben frei steht.
Prüfung: Bild bei 29,5 s, Kessel ganz oder teilweise sichtbar.

[Folge 1 · Einst. 60 · Sollte]
Ist: Fenja blickt beim Ruf „Rechts!“ nach links.
Soll: Spiegeln, Blick nach rechts (Richtung Geröllhalde bzw. Toni).

[Folge 1 · Einst. 59a, 61a · Sollte]
Ist: Das Geröll sind gleichförmige graue Kleckse, gleichmäßig verteilt.
Soll: Steine in 3–4 Größen und zwei Grautönen mit Schattenseite, zur Hangmitte dichter, unten ein Schuttkegel.

[Folge 1 · Einst. 56 · Sollte]
Ist: Die fallenden Blätter sind „»“-Zeichen.
Soll: Gemalte Fiederblättchen (2–3 Formen, grün mit dunklerer Mittelrippe), trudelnd auf Zweien.
```

## E) Urteil

**Block 06 v1: Nacharbeit** (3 Muss, 4 Sollte). 59 wird nach Abnahme des Duck-Assets geprüft.

## Antwort auf die Frage zu 61

Ja, die Herausnahme des Kessels ist ein Kontinuitätsbruch. Der Kessel steht in allen HG6-Einstellungen ab 40 sichtbar, also gehört er auch in 61 ins Bild. Die Lösung ist die Ebenenreihenfolge (Kessel hinter Cali), nicht das Entfernen.

Zur Zählung 6 → 5: Calis Beeren sind in 61 nicht als Zahl im Bild; die Zählung trägt nur der Ablauf (ein Wurf). Das ist ausreichend.
