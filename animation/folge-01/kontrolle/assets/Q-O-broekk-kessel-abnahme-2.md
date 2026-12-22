# Asset-Abnahme Q v2 und O v2 (Brökk ohne Kessel, Kessel)

Geprüft wurde Branch `claude/beerenkrieg-assets`, Commit ed1ee6a.

So bin ich vorgegangen:
- Die Montage habe ich selbst zusammengesetzt: Körper, dann Unterarm(e), gedreht um die Drehpunkte aus der JSON, dann die Ärmel-Überlage.
- Vorn bei 0/24/48°, im Profil bei 0/40/82°, auf Blau #6E96C8.
- Die Prüfbilder der Werkstatt zeigen dasselbe.
- Den Kessel habe ich 2- bis 4-fach ohne Glättung auf Blau und Gold angesehen.

Bilder:
- `Q2_vorn_eigene_montage_0_24_48.png`
- `Q2_profil_eigene_montage_0_40_82.png`
- `O2_kessel42_haufen_4fach.png`
- `O2_kessel_rand_2fach.png`

## Punkte 1–6

| Nr. | Auftrag | Ist v2 | Urteil |
|---|---|---|---|
| 1 | Q vorn: Hemdflächen neben der Schürze im Cel-Look | Hemdgelb mit Schattenstufe und Faltenlinien. Der Querbalken unter dem Kragen ist weg. Unten bleibt eine gerade Polygonkante zur Hüfte; in der Totalen fällt sie nicht auf. | erfüllt |
| 2 | Q vorn: Ellbogen ohne Spalt, Spitze und lose Linie | **Nicht erfüllt**, siehe unten | Mangel |
| 3 | Q Profil: Rumpf Cel, Schürze Stoff, Riemen angeschlossen | Kein Verlauf mehr. Der Latz hat Textur, der Riemen hängt mit Knopf an der Schulter. Vor dem Bauch steht aber weiter eine **große flache Ockerfläche** mit senkrechter Kante und rechtwinkliger Stufe über dem Gürtel (Unterkante x≈210–460, y≈1050–1150). | teilweise |
| 4 | Q Profil: Ellbogen als Fläche, Loch zu | Kein Loch mehr, aber neue Fehler, siehe unten | Mangel |
| 5 | O: Naht verblenden | Bei 2-fach ist nur noch ein sehr schwacher senkrechter Strukturwechsel zu ahnen | erfüllt |
| 6 | O: zweiter Henkel | Beide Ringe sind da | erfüllt |

## Mängel im Einzelnen

### Q vorn: Ellbogen (`Q2_vorn_eigene_montage_0_24_48.png`)

- **Hautstreifen in allen Winkeln.** Unter dem Ärmelumschlag liegt ein flacher, rosafarbener Streifen mit gerader, harter Oberkante (beide Arme, y≈730–750). Darunter zieht eine dünne schwarze Bogenlinie quer über den Unterarm. Das ist die „lose Linie“ aus v1; sie liegt jetzt sogar in der Haltung 0° im Bild.
- **Bei 24° und 48° steht am inneren Ellbogen ein Hautdreieck** über die Überlage hinaus.
- **Am rechten Arm öffnet sich bei 48° eine blaue Kerbe** zwischen Überlage und Unterarm.
- Die Überlage deckt den Ansatz also nicht bei jedem Winkel, wie es das README verspricht.

### Q Profil (`Q2_profil_eigene_montage_0_40_82.png`)

- Bei 40° und 82° liegt am Ellbogen ein **dunkleres, hart abgesetztes Hautdreieck**.
- Unter dem Ärmelumschlag hängt ein **brauner Fetzen**, daneben eine lose Linie.
- Dazu kommt die Ockerfläche aus Punkt 3.

### O: übersehene Fehler (Nachtrag)

Diese Fehler waren **schon in v1 vorhanden** und sind mir dort entgangen; ich habe die Öffnung damals als OK bewertet. Ich trage sie hier nach.

- **`kessel_42_v9` (Einst. 84):**
  - Der Beerenhaufen besteht aus versetzten Streifen mit waagerechten Schnittkanten.
  - Zwei schwarze Querstriche laufen durch die Beeren.
  - Rund 13 700 Pixel im Haufen sind durchsichtig; Blau scheint durch die Beeren.
  - Über dem Haufen schweben schwarze Splitter.
- **`kessel_v9`:**
  - Über der Öffnung schweben graue Splitter (Reste der Hände bzw. des Hintergrunds).
  - Zwischen Öffnung und Rand scheint links ein blauer Schlitz durch.
  - Beide Henkelringe hängen mit einer Lücke frei neben dem Rand statt in einer Öse.
- README: Die Maße stehen dort als 527×650 und 607×650. Tatsächlich sind es 627×527 und 627×607.

## Urteile

- **Q vorn: NICHT ABGENOMMEN** (nur noch der Ellbogen).
- **Q Profil: NICHT ABGENOMMEN.** **Für Halbtotalen reicht es nicht**: Die Ockerfläche und das Ellbogendreieck sind bei halber Bildhöhe klar zu sehen. „Nah nur Vorderansicht“ hilft deshalb nicht. Vertretbar wäre das Profil nur in der Totale (Figur ≤ ⅓ Bildhöhe) und mit dem Arm in Haltung 0°.
- **O `kessel_v9`: ABGENOMMEN mit Auflage** (Punkt 9).
- **O `kessel_42_v9`: NICHT ABGENOMMEN.**

## Anweisungen an die Asset-Werkstatt

**Q vorn**

7. Den rosa Hautstreifen und die schwarze Bogenlinie unter dem Umschlag entfernen.
   - Die Überlage nach unten verlängern, sodass ihre untere Tuschekante den Unterarm-Ansatz rund abschließt.
   - Den Unterarm oben mit einer runden Kuppe (Haut + eine Schattenstufe) unter der Überlage enden lassen.
   - Prüfung: bei 0/±24/±48° kein Hautdreieck außerhalb der Überlage und keine Kerbe.

**Q Profil**

8. Gleiche Lösung am Ellbogen; den braunen Fetzen entfernen.
   - Die Ockerfläche vor dem Bauch als Hemd mit Faltenlinien und gebogener Unterkante malen (wie Punkt 1 vorn).
   - Andernfalls diese Fläche dem Latz zuschlagen und dessen Textur fortsetzen.

**O**

9. `kessel_v9`:
   - Die schwebenden Splitter über der Öffnung löschen.
   - Den blauen Schlitz zwischen Öffnung und Rand mit Randfarbe schließen.
   - Die Henkelringe in je eine kleine Öse am Rand einhängen (Kontakt ohne Lücke).
10. `kessel_42_v9`:
    - Den Beerenhaufen neu aufbauen, aus ganzen Beeren und ohne Streifenversatz.
    - Ohne Querstriche, ohne transparente Löcher (Alpha im Haufen 255), ohne schwebende Splitter.
    - Prüfung 4-fach auf Blau.
11. README: die Maße korrigieren.
