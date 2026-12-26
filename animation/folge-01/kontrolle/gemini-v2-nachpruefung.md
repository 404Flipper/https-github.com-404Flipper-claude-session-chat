# Gemini-Korrektur v2 (Commit 5672854): Nachprüfung 53, 54, 13, 14, 45

Gemessen habe ich ΔE (CIELAB) der Haarfarbe jeder Zeichnung gegen Zeichnung 0 und die lila Pixel an der Kante, dazu Ausschnitte auf Gold.

Bilder:
- `pilot-v1/v2_e053_z00_z16_z14.png`
- `gemini-13-14-45/v2_e014.png`
- `gemini-13-14-45/v2_e045_e013.png`

| Einst. | Farbkonstanz (ΔE Haar gegen Z. 0) | Saum | Weiteres | Urteil |
|---|---|---|---|---|
| 13 Pip | ≤ 4 in allen Zeichnungen | Der Magenta-Saum ist weg, ein feiner warmer Rand bleibt, unauffällig | Flaschenglas jetzt einheitlich | **FREIGEGEBEN** |
| 53 Max | Z. 0–6 ≤ 4; **Z. 7, 10–13, 17: 7–9; Z. 14–17 olivgraues Haar** (sichtbar) | Statt Magenta jetzt ein **orange-roter Halo** um Weste und Arme (Z. 16) | Beeren orange, das passt jetzt | **Muss** (Haar, Halo) |
| 54 Büschel | – | sauber | Jetzt orange; Fiederblatt und Glanzpunkte bleiben (Sollte aus v1, nicht Muss) | **FREIGEGEBEN** (Sollte offen) |
| 14 Toni | Z. 0–12 ≤ 5; **Z. 13–23: 6–12** | Lila Bodenschatten ersetzt durch Rotbraun, in Ordnung | **Synchro weiter Muss:** Toni grinst beim Satz mit offenem Mund und Zähnen (Z. 13–23) | **Muss** |
| 45 Fenja | Z. 0–6 ≤ 4; **Z. 7–21: 5–8**, Haar sichtbar bräunlicher, Gesicht blasser | **orange-roter Halo** um Kopf und Ohren (Z. 13) | Mund geschlossen | **Muss** (Farbe, Halo) |

**Hinweis zum Halo:** „Kante 1 px eingezogen, Saum in Tusche“ hat den Magenta-Anteil entfernt. Der Halo ist aber nicht zu Tusche geworden, sondern **warm bzw. orange** eingefärbt, offenbar durch den Lichtangleich (R × 1,10). Er muss **dunkel** sein, wie die Konturlinie (≈ #2a1e1a), oder ganz weg.

## Urteil

- Freigegeben: **13 und 54**.
- Weiter nicht freigegeben: **53** (Haar Z. 14–17 und Drift Z. 7–17, Halo), **14** (Drift ab Z. 13, offener Mund beim Satz), **45** (Drift ab Z. 7, Halo).

Neu zeichnen mit Zeichnung 0 als Farbanker, wie angekündigt, ist der richtige Weg. Für 14 dabei bitte den Mund geschlossen zeichnen.

## Nachprüfung v3 (Commit d15e905, fester Nachbearbeitungsschritt)

| Einst. | Saum/Halo | Farbkonstanz gegen Z. 0 | Weiteres | Urteil |
|---|---|---|---|---|
| 13 Pip | sauber | Haar ΔE ≤ 4 | Flaschenglas: Drift laut Werkstatt offen (Sollte) | **FREIGEGEBEN** (bleibt) |
| 54 | sauber | – | – | **FREIGEGEBEN** (bleibt) |
| 53 Max | **behoben**: Kontur dunkel, kein Magenta- oder Orange-Halo (Z. 16) | Haar ΔE 5–9 ab Z. 6, Z. 14–17 weiter olivgrau. **Beeren dunkeln fortlaufend nach:** Median-Beerenfarbe am Gürtel Z. 0 (153/69/43) → Z. 6 (120/58/27) → Z. 16 (107/46/15), ΔE gegen Z. 0 steigt von 3 auf 16. Sichtbar orange → rotbraun (`v3_e053_guertel_z0_4_7_12_16.png`). | – | **Muss** |
| 14 Toni | sauber | Haar ΔE 7–10 ab Z. 13 | offener Mund beim Satz (offen) | **Muss** |
| 45 Fenja | Halo behoben | ΔE 6–7 ab Z. 7, also knapp über der Grenze | – | **Muss (knapp)** |

### Büschelzahl in 53 (Rückfrage)

Ich habe in allen 18 Zeichnungen am Gürtel gezählt, 1,6-fach. **Jede Zeichnung zeigt 5 Büschel am Gürtel.** Von links:
1. halb verdeckt,
2. links,
3. Mitte,
4. rechts,
5. rechts außen, halb verdeckt.

Dazu kommt in Z. 0–13 das Büschel in der Hand. **Keine Zeichnung weicht ab.** 5 am Gürtel + 1 in der Hand = 6 vor dem Wurf, danach 5. Das entspricht der Kontinuität (Block 05: 6 → 5). Wenn das Studio 6 + 1 zählt, hält es vermutlich die halb verdeckten Außenbüschel für zwei. Belegbild: `v3_e053_guertel_z0_4_7_12_16.png`.

### Urteil v3

- Saum und Halo sind in allen Lieferungen behoben. Der Nachbearbeitungsschritt wirkt.
- Freigegeben bleiben **13 und 54**.
- **53, 14, 45 nicht freigegeben**, weil die Farbe von Zeichnung zu Zeichnung driftet (53 zusätzlich bei den Beeren, 14 offener Mund).

Empfehlung: Der Farbangleich gleicht derzeit offenbar nur einen globalen Farbstich an. Gegen die fortlaufende Abdunkelung hilft ein Angleich **je Fläche** (Haar, Beeren, Haut), z. B. per Palettenabbildung auf die Farben von Z. 0. Das wäre ohne Gemini-Guthaben möglich.

## Nachprüfung v4 (Commit bb17f19, Farbangleich je Fläche)

Ich habe mit derselben Methode wie in v3 gemessen: ΔE des Haars (oberer Kopfbereich), in 53 zusätzlich die Median-Beerenfarbe am Gürtel, jeweils gegen Z. 0. Bild: `pilot-v1/v4_flecken_e045_e053_e014.png`.

| Einst. | Haar ΔE gegen Z. 0 | Weiteres | Urteil |
|---|---|---|---|
| 53 Max | **0–7**: Z. 14–17 0–1 (das olivgraue Haar ist behoben), Z. 10–13 noch 5–7 | **Beeren driften weiter:** ΔE 3 → 17 (Z. 1 → Z. 17), sichtbar dunkler bzw. rotbrauner. **Neu: grünlich-türkise Flecken im Haar** (Z. 16) | **Muss** |
| 14 Toni | **≤ 5**, die Drift ist behoben | **Neu: fleckige, dunkelgrüne Hauttextur im Gesicht** (Z. 17), wie Schimmel. Offen bleibt der Mund beim Satz. | **Muss** |
| 45 Fenja | 5–9 ab Z. 5 (deine 10,8 bestätige ich nicht ganz, aber über 6) | **Neu: Gesicht mit roten bzw. orangen Flecken** (Haarfarbe auf die Haut übertragen) und **türkiser Schimmer im Ohr** (Z. 13) | **Muss** |

**Befund:** Der flächenweise Angleich hat die globale Drift beim Haar weitgehend behoben. Er erzeugt aber **neue Flecken**, wo Flächenmasken überlappen oder Pixel falsch zugeordnet werden:
- Haarfarbe auf Fenjas Wangen,
- Grün in Max' Haar,
- dunkle Flecken auf Tonis Haut,
- Türkis im Fuchsohr.

Das ist sichtbar und schlechter als ein gleichmäßiger Farbstich.

Vorschlag:
- Die Masken nach Flächen aus Z. 0 per Farbnähe UND Lage bilden, den Angleich weichzeichnen (Gauß ≥ 3 px) und auf ±10 % je Kanal begrenzen. Pixel ohne eindeutige Fläche nicht verändern.
- Die Beeren in 53 als eigene Fläche behandeln (Ziel = Z. 0).

Andernfalls die betroffenen Zeichnungen mit Z. 0 als Farbanker neu zeichnen, wie geplant.

**Urteil v4:** 53, 14 und 45 **nicht freigegeben**. Freigegeben bleiben 13 und 54.

## Nachprüfung v5, nur 53 (Commit f857378)

| Punkt | Messung | Urteil |
|---|---|---|
| Haar | ΔE gegen Z. 0: 0–5, nur Z. 13 bei 7. Keine Flecken mehr. Am Haarrand oben ein ganz feiner rötlicher Rand (Z. 16, 2-fach), nicht störend. | OK |
| Saum | 0 lila Kantenpixel | OK |
| **Beeren am Gürtel** | Meine Maske (gesättigte Rot- und Orangetöne im Gürtelband, ohne Schatten): Median Z. 0 **132/71/48**, P75 170/79/53. Z. 4 105/55/31; Z. 16 **102/49/23**, P75 120/60/38. ΔE gegen Z. 0 steigt ab Z. 2 auf 11–16. Sichtbar: Z. 0 hellorange mit Glanzpunkten, Z. 16 **dunkel rotbraun ohne Glanz** (`v5_e053_beeren_z0_z16.png`). | **Muss** |

Hinweis zur Messung der Koordination (Z. 0 90/41/24 gegen Z. 16 91/43/21): Die Werte liegen deutlich unter meinem Z.-0-Median. Ich vermute, die Maske enthält die dunklen Schattenseiten bzw. Konturen der Beeren. Dort ändert sich wenig, die helle Vorderseite fehlt dann. Bitte die Maske auf die hellen Beerenflächen (V > 0,45) beschränken; dann sollte der Unterschied auch dort sichtbar sein.

**Urteil 53 v5: NICHT FREIGEGEBEN.** Der einzige verbleibende Punkt ist die Beerenfarbe am Gürtel ab Z. 2.

## Nachprüfung v6, nur 53 (Commit cc5ea03)

| Punkt | Messung | Urteil |
|---|---|---|
| Beeren am Gürtel | Sichtbar durchgehend orange mit Glanz (Z. 0, 7, 12, 16 nebeneinander, `v6_e053_beeren_z0_z16_z7_z12.png`). Meine Gesamt-Maske (gesättigt, inkl. Schattenstufe) misst ΔE 2–10. Die Werte über 6 (Z. 6, 7, 14–16) kommen von der unterschiedlich gezeichneten Schattenstufe, nicht von der Grundfarbe. Die hellen Flächen stimmen (deine Messung ≤ 2,4 plausibel). | OK |
| Haar | ΔE 0–6. In Z. 10–13 misst meine Maske 8–10, weil dort das hochgehaltene Büschel und die Hand im Kopfbereich liegen. Sichtgeprüft braun, kein Fleck. | OK |
| Saum | 0 lila | OK |
| Bewegung, Füße, Büschelzahl, keine Zündschnur | unverändert aus v1 geprüft | OK |

**Einst. 53 v6: FREIGEGEBEN.** Kann: Die Schattenstufe der Gürtelbüschel in Z. 14–16 etwas aufhellen, damit sie genau wie Z. 0 wirkt.

**Stand Gemini:**
- Freigegeben: **13, 53, 54**.
- Offen: 14 (Mund, neue Zeichnung), 45 (Drift, neue Zeichnung), 55 und 55a aus dem Pilot (dort nur Kann bzw. Sollte, keine Muss).
