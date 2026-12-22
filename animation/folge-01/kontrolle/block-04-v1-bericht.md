# Kontrollbericht – Folge 1, Block 04 (Einst. 34–43, Teil C) · v1

Geprüft: `ergebnis/block-04/v1/block-04.mp4` (Branch `claude/beerenkrieg-studio`, Commit cc2793b; 1920×1080, 24 fps, 49,0 s) mit NOTIZ.md und zeiten.json gegen PRODUKTIONSPLAN.md, Serienregel-Entscheidungen, Konturregeln und die Berichte zu Block 01–03. Geprüft habe ich je Einstellung Anfang, Mitte und Ende, vergrößerte Ausschnitte, Schnitte und Lautheit. Bilder: `block-04-v1/`.

## A) Kurzurteil

Gut gelöst:
- die Wacht am Stamm (38)
- Fenja im Profil (42)
- Cali von hinten (41)
- die winzige Donnersippe zu viert (43)
- alle Off-Sätze kursiv
- der Alte Baum unverändert

Es gibt **5 × Muss**:
- In 35 ist die Donnersippe nur zu dritt.
- Brökk stellt den Kessel in 40 nicht ab.
- In 36/37 stehen zwei Kulissenstücke mit harten Kanten.
- In 39 ist der Schleuderrest wieder da.

Dazu kommen **5 × Sollte**.

## B) Allgemein

| Punkt | Messung | Urteil |
|---|---|---|
| Schnitte und Dauern | 5,5,4,5,5,5,5,6,4,5 s = 49 s (Schnitt 40/41 wegen gleicher Kulisse nicht erkannt, im Bild vorhanden) | OK |
| Synchro | 35/38/43 Off (kursiv), 41 von hinten, 42 Profil ohne Mundbewegung, 34/40 Brökk im Profil (Bart), 37 Pip im Profil | OK |
| Kontinuität 43 | Donnersippe zu viert, winzig am Wiesenrand rechts | OK |
| Kontinuität 39 | Ein Beere in der Hand, „Sieben Beeren“ im Untertitel. Das widerspricht sich nicht. | OK |
| Seiten und Richtung | Wacht zieht nach rechts zum Baum (34, 36, 37), Donnersippe nach links (35) | OK |
| Licht Teil C | warm-neutral | OK |
| Ton | **−18,2 LUFS** (Ziel −16 ± 1), Spitze −1,5 dBFS | Sollte |
| Laufen | Gleiten statt Laufzyklus (vom Studio gemeldet) | Hinweis, siehe Sollte 9 |

## C) Mängel

| Einst. | Kategorie | Befund | Schwere |
|---|---|---|---|
| 35 | Kontinuität / Plan | **Nur drei** der Donnersippe im Bild (Grimm, Toni, Selin), Max fehlt, Untertitel „Vier gegen vier“. Plan: „Alle vier ziehen los: Grimm, Max, Toni, Selin“; Max spricht nur aus dem Off. Wenn hier schon drei gehen, verpufft die Pointe in 44 („Nur drei“). | Muss |
| 40 | Kontinuität | Brökk **hält den Kessel** bis zum Ende und stellt ihn nicht zwischen die Wurzeln. Laut Plan und Kontinuität steht der Kessel ab 40 dort. | Muss |
| 36 | Bildfehler | Links ein **dunkler Block mit weicher senkrechter Kante** (x 0–≈195, y≈390–600 bei 10,3 s), Rest einer Ebene. Bild `e36_dunkler-block`. | Muss |
| 37 | Bildfehler | Links oben ein **ausgeschnittenes Mauerstück mit harter rechter und unterer Kante** (x 0–≈430, y 0–≈330 bei 14,3 s). Bild `e37_mauerstueck`. | Muss |
| 39 | Serienregel | Der **Schleudergriff** steht wieder in Calis Faust, dasselbe Asset wie Einst. 6 (Block 01 Muss 1). Bild `e39_schleuderrest`. | Muss (Wiederholung) |
| 35 | Kulisse / Plan | Als Boden dient HG16, der **Staubboden in Aufsicht** ohne Horizont und Himmel. Die Figuren stehen in Seitenansicht darauf und wirken wie auf eine Textur geklebt. Plan: HG10 Donnerfelsen. | Sollte |
| 35 | Bewegung | Die Gruppe zieht nach links, **Grimm blickt dabei nach rechts**, er gleitet also rückwärts. | Sollte |
| 38 | Bildfehler | Pip ist am linken Rand angeschnitten und steht in der ersten Hälfte halb außerhalb des Bildes; seine Füße enden am Rand. | Kann |
| 36, 37 | Bewegung | Fenja „springt durchs Gras“ und Pip „rennt“: Beide gleiten aufrecht, ohne Sprung- oder Laufhaltung. Akzeptabel als Notlösung, wenn wenigstens ein Auf-und-Ab auf Zweien zu sehen ist (Rucksack hüpft, Fenja im Bogen). | Sollte |
| alle | Ton / Untertitel | −18,2 LUFS; Untertitel-Standard aus Block 01 noch offen | Sollte |

Hinweis: Die bekannten Asset-Fehler aus Block 02/03 (Gesichtsschatten, Selins Iris, Max-Rücken, HG10) kommen in diesem Block nicht vor. Selin ist in 35 klein, ihre Augen sind nicht beurteilbar.

## D) Anweisungen ans Studio (zum Kopieren)

```
[Folge 1 · Einst. 35 · Muss]
Ist: Nur Grimm, Toni und Selin ziehen los; Max fehlt im Bild.
Soll: Alle vier: Grimm vorn, Max von hinten oder klein im Hintergrund (kein Mund sichtbar), Toni, Selin. Max' Satz bleibt Off (kursiv).
Prüfung: Standbild 7,5 s: vier Figuren der Donnersippe.

[Folge 1 · Einst. 40 · Muss]
Ist: Brökk hält den Kessel bis zum Ende.
Soll: Brökk senkt den Kessel (Rig-Warp der Arme, 2 Zeichnungen) und stellt ihn zwischen die Wurzeln; ab ca. 32 s steht der Kessel allein auf dem Boden, Brökk richtet sich auf. Kessel-Asset und Position für alle weiteren Einstellungen am Stamm festhalten (41 ff.).
Prüfung: Standbild 33,8 s: Kessel steht auf dem Boden zwischen den Wurzeln.

[Folge 1 · Einst. 36 · Muss]
Ist: Dunkler Block mit weicher senkrechter Kante links (x 0–195, y 390–600 bei 10,3 s).
Soll: Den Ebenenrest entfernen (Graben- bzw. Wiesen-Ebene bis zum Rand füllen).
Prüfung: Standbild 10,3 s: kein Block am linken Rand.

[Folge 1 · Einst. 37 · Muss]
Ist: Ausgeschnittenes Mauerstück links oben mit harten Kanten (x 0–430, y 0–330 bei 14,3 s).
Soll: Mauer-Ebene entweder ganz zeigen (mit Fortsetzung zum Rand) oder ganz weglassen; keine harte Schnittkante im Bild.
Prüfung: Standbild 14,3 s.

[Folge 1 · Einst. 39 · Muss]
Schleudergriff in Calis Faust übermalen, wie Block 01 Anweisung 1; das korrigierte Hand-Asset in 6 und 39 verwenden.

[Folge 1 · Einst. 35 · Sollte]
Ist: Staubboden HG16 (Aufsicht) als Boden für Seitenansichten.
Soll: HG10 (Donnerfelsen, Tag) oder ein Ausschnitt der Wiese mit Horizont; die Figuren stehen auf einer Bodenlinie mit flachem Bodenschatten.

[Folge 1 · Einst. 35 · Sollte]
Ist: Grimm blickt nach rechts, die Gruppe zieht nach links.
Soll: Grimm gespiegelt, Blick in Laufrichtung (links).

[Folge 1 · Einst. 36, 37 · Sollte]
Ist: Fenja und Pip gleiten aufrecht.
Soll: Wenigstens Auf-und-Ab auf Zweien: Fenja in 2–3 flachen Bögen (Scheitel ≥ 8 % Bildhöhe), Pip mit Wippen um 1–2 % Bildhöhe im Schritttakt (4 Schritte/s) und hüpfendem Rucksack (Rig).
Prüfung: Die Figurenhöhe schwankt sichtbar zwischen den Bildern.

[Folge 1 · Block-Ton · Sollte]
Lautheit auf −16 LUFS ± 1 (jetzt −18,2), TP ≤ −1 dBTP.

[Folge 1 · alle · Sollte]
Untertitel-Standard wie Block 01.

[Folge 1 · Einst. 38 · Kann]
Pip ganz ins Bild holen, oder bewusst später von links hereinlaufen lassen.
```

Nicht ändern: 38 Aufstellung am Stamm, 41 Cali von hinten, 42 Fenja im Profil, 43 Donnersippe winzig zu viert, Schnitte und Untertitelzeiten.

## E) Urteil

**Nacharbeit.** Zwei Muss-Punkte betreffen die Kontinuität (vier in 35, Kessel in 40), zwei sind Kulissenreste (36, 37), einer wiederholt den Schleuderrest.

## Grenzen

Ton nicht gehört. Die Koordinaten gelten für die genannten Zeitpunkte.
