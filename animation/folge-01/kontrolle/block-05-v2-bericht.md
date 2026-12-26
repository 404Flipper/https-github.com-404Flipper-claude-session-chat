# Block 05 v2: Nachprüfung (Einst. 44–55a)

Geprüft: Branch `claude/beerenkrieg-studio`, Commit 58dca56, `ergebnis/block-05/v2/block-05.mp4` (69,0 s).
- Die Schnitte entsprechen v1: Zusatzschnitte bei 61,4 und 61,5 s sind die Flashes in 55.
- Messungen: ebur128, Bildfolgen und Ausschnitte, Helligkeitsmessung an der Faust in 53.

Bilder: `block-05-v2/`.

## A) Kurzurteil

**Block 05 v2: FREIGABE mit Auflage.** Alle 4 Muss-Punkte sind behoben, ebenso 5 von 6 Sollte-Punkten. Offen sind zwei Sollte-Punkte in Einst. 53: Die Zündschnur ist nicht zu sehen, und das Büschel in der Faust ist dunkel statt orange.

## B) Befunde aus v1

| Nr. | Einst. | Befund v1 | v2 (Ist) | Urteil |
|---|---|---|---|---|
| 1 Muss | 53 | Büschel 5 statt 6 | Vor dem Wurf 5 am Gürtel (3 oben, 2 an Schnüren) + 1 in der Faust = 6. Nach dem Wurf 5. | erfüllt |
| 2 Muss | 53 | Ausholen nicht lesbar | Arm unten (50,1 s) → waagerecht (50,7) → 150° über dem Kopf (51,3), Hold bis 53,0, dann vor mit Speedlines; das Büschel fliegt als Smear davon. Klar lesbar, Takt nach C. | erfüllt |
| 3 Muss | 53 | Brett-Rückansicht, Papierweiß | Asset C, kein Papierweiß | erfüllt |
| 4 Muss | 44a, 44b, 51, 55a | HG8-Ebenenrest | Land v9, kein Block am linken Rand (7,0 s; 67,9 s) | erfüllt |
| 5 Sollte | 47 | HG12-Streifen, Pupille | Augen aus Asset A (grau), kein Randstreifen. Die Pupille ist bei 23,5 s sichtbar enger als bei 21,0 s, mit Speedlines. | erfüllt |
| 6 Sollte | 48 | Wurfarm als Rohr | Robenärmel mit Falten und Glockenöffnung, Faust mit Beere (Asset E). Ausholen und Wurf lesbar, Treffer-Flash am Stamm. Siehe C (Kann). | erfüllt |
| 7 Sollte | 44a/44b | Strom flach | Drei Blautöne, Strömungsstriche, Gischt an Grimm, an den Trittsteinen und am Ufer. Liest sich als Strom. | erfüllt |
| 8 Sollte | 50a | Achse, Papierweiß | Grimm blickt nach links und rutscht nach rechts zurück, Furchen darunter. Kein Papierweiß. | erfüllt |
| 9 Sollte | 55a | Druckwelle ohne Gras | Ring mit hellem Band und radialen Halmstrichen; das Gras wirkt umgelegt | erfüllt |
| 10 Sollte | alle | Ton, Untertitel | −16,3 LUFS, Spitze −2,6 dBFS; Untertitel nach Standard | erfüllt |

## C) Neu bzw. offen

| Einst. | Befund | Schwere |
|---|---|---|
| 53 | **Zündschnur bzw. Glimmen nicht zu sehen.** Im Hold 51,3–53,0 s gibt es an der Faust weder einen hellen Punkt noch Glitzer; die Höchsthelligkeit im Ausschnitt um die Faust bleibt in allen 42 Bildern bei Summe ≤ 627. Laut NOTIZ „Glitzer alle 0,25 s“. | Sollte |
| 53 | Das **Büschel in der Faust ist dunkel grau-violett**, die Büschel am Gürtel sind orange. Kontinuität der Beerenfarbe. | Sollte |
| 48 | Der Ärmel ist eine flache Trapezform mit geraden Tuschelinien. Bei 90–150° ist der gerade Ansatz kurz neben der Robenkante zu sehen. | Kann |

## D) Anweisungen ans Studio

```
[Folge 1 · Einst. 53 · Sollte]
Ist: Im Hold (51,3–53,0 s) ist an der Faust keine Zündschnur und kein Glimmen zu sehen.
Soll: Eine kurze Zündschnur (Tuschestrich, 20–30 px) aus dem Büschel,
      an der Spitze ein orange-gelber Funke, der alle 0,25 s zwischen zwei Größen wechselt.
Prüfung: 4-fach-Ausschnitt um die Faust bei 52,0 und 52,25 s.

[Folge 1 · Einst. 53 · Sollte]
Ist: Das Büschel in der Faust ist dunkel grau-violett.
Soll: Dieselbe Orange-Beerenfarbe wie die Büschel am Gürtel
      (Asset max_rueck_v9_rarm_bueschel ohne Abdunklung bzw. Tönung).
```

## E) Urteil

**Block 05 v2: FREIGABE mit Auflage** (die beiden Sollte-Punkte in 53; ein neuer Durchlauf nur von 53 genügt).

## F) Nachprüfung v3, Einst. 53 (Commit 1ff5f0d)

| Punkt | Befund | Urteil |
|---|---|---|
| a) Glimmen | Bei 51,5 / 52,0 / 52,25 / 52,5 s sitzt am Büschel ein orange-gelber Funke, der zwischen zwei Größen wechselt. Klar sichtbar. Bild `v3_e53_glimmen.png`. | erfüllt |
| b) Büschelfarbe | Orange wie am Gürtel | erfüllt |
| Zählung | Nach dem Wurf 3 + 2 = 5 am Gürtel | OK |
| Ton | −16,3 LUFS, Spitze −2,6 dBFS | OK |

**Block 05 v3: FREIGEGEBEN** (Kann aus v2 zum Ärmel in 48 bleibt optional).


## Korrektur (26.12.)

Meine Sollte-Anweisung in C/D, eine **sichtbare** Zündschnur mit Glimmen in 53 nachzurüsten, war falsch. Ich hatte sie aus der Studio-NOTIZ übernommen, statt im Drehbuch nachzusehen. Laut Drehbuch ist die Zündschnur in 53 und 74 nur ein Geräusch („SFX: Zündschnur“). Neue Kontinuitätsregel (von Sir bemerkt): Beerenbüschel haben **keine** sichtbare Zündschnur und keinen Glimmpunkt. Das Glimmen aus v3 wird entfernt; die Nachprüfung folgt mit der neuen Lieferung.
