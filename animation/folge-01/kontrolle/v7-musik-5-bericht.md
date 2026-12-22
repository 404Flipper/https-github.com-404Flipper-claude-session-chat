# Kontrollbericht: Folge 1, Prolog · Tonspur der Musikabteilung, Runde 5 („einheitliche Lautstärke“)

Geprüft wurde `ergebnis/v7-musik-5/beerenkrieg-f01-prolog-v7-musik-5.mp4` (Branch `claude/beerenkrieg-musik`, Commit 5fb982b). Verglichen habe ich mit Runde 4 (cc66cfe, freigegeben).

**Ich habe nicht gehört, nur gemessen**, und zwar am MP4:
- ebur128 mit Momentan- und Kurzzeitlautheit je 0,1 s.
- RMS-Hüllkurve in 50-ms-Schritten.
- Regelhub als Hüllkurve von Runde 5 minus Runde 4.

Den Auftrag des Nutzers („radikaler, Gesamtlautstärke einheitlich“) habe ich gegen die Serienregeln und die bisherigen Auflagen abgewogen.

## (a) Ist die Lautheit einheitlich?

| Messung | Runde 4 | Runde 5 |
|---|---|---|
| Integriert | −19,2 LUFS | **−16,0 LUFS** |
| LRA | 6,7 LU | **1,3 LU** |
| Kurzzeit (3 s) 3–27 s, Spanne | −25,9 … −16,2 → 9,7 LU | **−16,9 … −15,3 → 1,6 LU** |
| Momentan, Standardabweichung | 4,3 LU | 0,9 LU |
| Schnitte (Momentan 0,5 s davor → danach) | 6 s −16,7 → −18,7 · 11 s −18,4 → −16,4 · 22 s −22,6 → −18,0 | 6 s −17,2 → −16,6 · 11 s −15,1 → −15,4 · 22 s −16,4 → −16,1 |
| Spitze | −2,4 dBFS | −3,6 dBFS |

**Ja, das Ziel ist voll erreicht.** Über die Schnitte gibt es keinen Lautheitssprung mehr.

## (b) Pumpt oder atmet die Regelung?

Der Regelhub reicht von −4,9 bis +15,4 dB. Die Verstärkungsänderung je 50 ms liegt im Median bei 0,2 dB, im 95. Perzentil bei 1,1 dB und maximal bei 2,5 dB.

| Stelle | Regelhub | Befund |
|---|---|---|
| Wind E3 (11,5–16,5 s) | −1,4 … +10,1 dB, **Schwankung 11,5 dB**, 15 Richtungswechsel in 5 s | **Atmet.** Der Wind wird im Takt der Böen auf- und zugezogen. |
| Nachhall Donner 1 (22,0–22,8 s) | +0,1 … +5,7 dB | Der Nachhall wird um bis zu 5,7 dB **hochgezogen**. Ein Ausklang, der lauter wird, ist typisches Pumpen. |
| Ausklang Donner 2 (26,2–27,0 s) | −4,9 … −1,9 dB | Der Ausklang wird **gedrückt**, das Ende des Höhepunkts wirkt abgewürgt. |
| Nachhall Trommelschlag (4,0–5,5 s) | −0,7 … +1,0 dB | unauffällig |

**In der Messung pumpt bzw. atmet die Regelung deutlich**, vor allem im Wind von E3 und in den Donner-Ausklängen. Ob man es hört, entscheidet Phils Ohr. Hub und Richtungswechsel sprechen dafür.

## (c) Werden Effekte verdeckt oder verfälscht?

Gemessen habe ich den Abstand der Effektspitze (50 ms) zum Bett der Sekunde davor:

| Effekt | Runde 4 | Runde 5 |
|---|---|---|
| Trommelschlag | 13,3 dB | 6,7 dB |
| Glitzern 1 / 2 / 3 | 10,7 / 9,0 / 1,9 | 3,8 / 2,2 / 2,0 |
| Banner-Böe 1 / 2 / 3 | 3,0 / 6,3 / 3,7 | **0,1 / 1,0 / 0,8** |
| Umhang-Böe 1 / 2 | 1,3 / 6,3 | 0,8 / **1,6** |
| Donner 1 | 8,0 | 4,8 |
| Donner 2 | 17,3 | 8,9 |
| **Donner 2 über Trommelschlag** | 3,8 dB | **1,1 dB** (Auflage Runde 1: ≥ 3 dB) |
| Wind von links (Höhenband L−R) | E1 +3,0 … E5 +7,0 | E1 +2,7 · E2 +5,8 · E3 +3,8 · E4 +4,1 · E5 +9,3, Richtung erhalten |

**Ja, die Effekte werden verfälscht.** Alle Einschläge verlieren etwa die Hälfte ihres Abstands. Die Banner-Böen und Umhang-Böe 2 heben sich nicht mehr messbar ab; die Auflage aus Runde 2 (Umhang-Böe 2 nicht verdeckt) ist damit wieder verletzt. Donner 2 ist nicht mehr klar der Höhepunkt. Die Windrichtung bleibt erhalten.

## Platz für die Sprache (Serienregel)

| Satz | Absenkung Runde 4 | Runde 5 |
|---|---|---|
| 1 / 2 / 3 / 4 / 5 | 9,1 / 12,9 / 8,9 / 9,4 / 7,8 dB | **1,0 / 1,3 / 0,1 / 0,4 / 1,3 dB** |

Die Satzlücken sind aufgefüllt (die Abteilung sagt das selbst). Die Serienregel verlangt ≥ 6 dB unter jedem Satz. Sobald die Stimmen kommen, ist die Spur in dieser Form **nicht verwendbar**.

## Urteil

**Runde 5: NICHT FREIGEGEBEN.** Das Ziel „einheitliche Lautstärke“ ist erreicht, aber um den Preis von drei Muss-Verstößen:
1. Keine Absenkung unter den Sätzen (Serienregel).
2. Donner 2 nicht mehr ≥ 3 dB über dem Trommelschlag (Auflage Runde 1), Effekte abgeflacht, Umhang-Böe 2 wieder verdeckt (Auflage Runde 2).
3. Hörbares Atmen bzw. Pumpen ist in der Messung wahrscheinlich: Wind E3 mit 11,5 dB Schwankung, Nachhall Donner 1 um +5,7 dB hochgezogen, Ausklang Donner 2 gedrückt.

**Runde 4 bleibt die freigegebene Spur.**

## Vorschlag: einheitlich ohne diese Verluste (Runde 6)

```
[F01 Prolog · Lautheit · Vorschlag]
Grundlage: Runde 4.
1. Integriert auf −16 LUFS anheben (+3,2 dB). Davor ein True-Peak-Limiter auf −1,5 dBTP
   (nur die Spitze von Donner 2 wird begrenzt).
2. Sanfte Kompression statt Lautheitsregelung: Verhältnis ≤ 2:1, Einsatz ca. 8 dB unter der Spitze,
   Attack ≥ 30 ms, Release ≥ 400 ms, höchstens 6 dB Hub. Sätze, Donner 1/2 und Trommelschlag von der Regelung ausnehmen
   (Seitenkette mit vo-Fenstern und Trefferliste).
3. Leise Stellen nur dort anheben, wo kein Satz liegt, als statische Kurve je Einstellung, nicht dynamisch.
Prüfung:
 - Kurzzeit-Spanne außerhalb der Sätze ≤ 6 LU, LRA ≤ 4 LU
 - Absenkung unter jedem Satz ≥ 6 dB
 - Donner 2 ≥ 3 dB über Trommelschlag, Effekt-Abstände ≥ 60 % von Runde 4, Umhang-Böe 2 ≥ 3 dB
 - Regelhub-Schwankung in Wind und Nachhall ≤ 3 dB je Sekunde
```

Ob „radikal“ so gemeint ist, dass die Satzlücken aufgegeben werden dürfen, kann nur Phil entscheiden. Ohne seine ausdrückliche Entscheidung gilt die Serienregel.

## Nachprüfung Runde 6 (Commit a4d61ff, `ergebnis/v7-musik-6/`)

Grundlage ist Runde 4, mit statischem Ausgleich je Abschnitt, Kompression 2:1 (Sätze und Treffer ausgenommen) und Master auf −16 LUFS. **Ich habe nicht gehört, nur gemessen.** Bild: Videostrom-MD5 = v7.

| Ziel | Messung Runde 6 (Runde 4) | Urteil |
|---|---|---|
| −16 LUFS, TP ≤ −1,5 | −16,0 LUFS, Spitze −1,6 dBFS | erfüllt |
| LRA ≤ 4 LU | 6,2 LU (6,7) | nicht erreicht, siehe unten |
| Kurzzeit-Spanne außerhalb der Sätze ≤ 6 LU | Momentan (0,4 s) **außerhalb der Satzfenster**, P5–P95: **6,4 LU** (7,9) | knapp, praktisch erreicht |
| Absenkung unter jedem Satz ≥ 6 dB | 9,9 / 11,5 / 8,4 / 8,5 / 7,5 dB | erfüllt |
| Donner 2 ≥ 3 dB über der Trommel | 4,7 dB | erfüllt |
| Effekte ≥ 60 % des Abstands von Runde 4 | Trommel 89 %, Glitzern 101/99 %, Banner 82/113/69 %, Umhang 139/100 %, Donner 1 86 %, Donner 2 90 % | erfüllt |
| Regelhub in Wind und Nachhall ≤ 3 dB/s | Wind E3 1,9 dB über 5 s, Nachhall Donner 1 1,2 dB, Trommel 2,2 dB. **Ausklang Donner 2: 0,6 → 4,5 dB in 0,8 s (≈ 5 dB/s)**: Die Kompression setzt nach dem ausgenommenen Fenster wieder ein. | fast erfüllt (Kann) |

### Sind LRA ≤ 4 und Spanne ≤ 6 bei Lücken ≥ 6 dB erreichbar?

**Nein, nicht als Messung über die ganze Spur ohne Stimmen. Die Ziele habe ich falsch gesetzt.** LRA und Kurzzeit-Lautheit über 3 s erfassen die Satzlücken selbst: Fünf Lücken von 7,5–11,5 dB decken etwa 40 % der 27 s ab. Damit liegt das 10.–95.-Perzentil zwangsläufig über 4 LU, solange keine Stimme die Lücke füllt.

Richtig ist eine dieser Messungen:
- **(a)** Die Spanne nur **außerhalb der Satzfenster** messen. Dort liegt Runde 6 bei 6,4 LU, das Ziel ≤ 6 ist praktisch erreicht.
- **(b)** LRA **mit eingemischten Platzhalterstimmen** (`assets/vo`) messen. Erst dann ist die Spur so, wie das Publikum sie hört. Dafür erwarte ich deutlich unter 4 LU, weil die Stimme die Lücke füllt. Messbar, sobald die Abteilung eine Prüf-Mischung mit vo erstellt.

Die alten Ziele LRA ≤ 4 über die nackte Spur und Kurzzeit-Spanne 3–26 s ≤ 6 nehme ich zurück.

### Urteil Runde 6

**FREIGEGEBEN.** Runde 6 ersetzt Runde 4 als freigegebene Prolog-Spur der Musikabteilung. Sie ist so einheitlich, wie es mit Platz für die Stimmen geht: −16 LUFS, außerhalb der Sätze 6,4 LU Spanne, keine Pumpgeräusche im Wind, die Effekte bleiben erhalten.

Kann: Den Ausklang von Donner 2 nach dem ausgenommenen Fenster weicher übergeben (Release der Seitenkette ≥ 1,5 s oder Ausnahme bis 27 s verlängern), damit der Pegel dort nicht in 0,8 s um 4 dB steigt.

Offen bleibt Phils Entscheidung, ob die Satzlücken für noch mehr Einheitlichkeit wegfallen dürfen (Runde 5). Ohne diese Entscheidung gilt die Serienregel, und damit ist Runde 6 die Grenze.

## Nachprüfung Runde 7 (Commit ce642bb, `ergebnis/v7-musik-7/`)

**Ich habe nicht gehört, nur gemessen.**

### Hauptspur: der Ausklang von Donner 2 ist nicht im MP4

Das MP4 von Runde 7 ist **bitgleich mit Runde 6**:
- Datei-MD5 bei beiden 7ffbf178…
- Git meldet eine reine Umbenennung ohne Inhaltsänderung.
- Die dekodierten Samples sind identisch (Differenz −240 dB).

Geändert ist nur `song.js`; die Spur wurde **nicht neu gerendert**. Der gemessene Ausklang (100 ms, 25,9–27,0 s) ist deshalb unverändert:

−16,4 · −11,4 · −13,2 · −10,1 · −13,1 · **−16,7 · −15,0 · −16,6** · −22,1 · −25,9 · −34,4 dB

Der Wiederanstieg (−16,7 → −15,0) ist also noch da. Die von der Abteilung genannten Werte (−12,2 / −11,3 / −15,7 / −18,5 / −28,3) stammen vermutlich aus einem lokalen Render, der nicht eingecheckt ist.

→ **Bitte die Hauptspur neu rendern und einchecken.** Das ist weiter nur ein Kann-Punkt; die Freigabe von Runde 6 bleibt davon unberührt.

### Prüf-Mischung mit Platzhalterstimme

| Messung | Wert |
|---|---|
| Integriert | −15,7 LUFS, Spitze −1,3 dBFS |
| LRA | 6,6 LU |
| Kurzzeit (3 s) je Sekunde | 3–7 s −18,2 … −19,4 · 8–10 s −14,4 … −14,6 · 11–21 s −15,8 … −18,0 · 22 s −18,9 · 24–26 s −14,7 … −11,9 |
| Kurzzeit P10 / P95 | −18,7 / −12,1 LUFS |

**Meine Vorhersage („mit Stimme deutlich unter 4 LU“) war falsch.** Die Lücken sind mit Stimme gefüllt. Die LRA von 6,6 LU kommt jetzt aus der Dramaturgie:
- ruhiger Einstieg (−19),
- Glitzern und Banner (−14,5),
- Höhepunkt Donner 2 (−12).

Für einen Prolog mit Steigerung ist das ein gesundes Maß. Für Streaming mit Dialog liegen übliche Werte bei 5–10 LU, und die Sätze sind gut verständlich (Stimme gegen Bett 10,5–18,3 dB laut Abteilung).

Mein Ziel LRA ≤ 4 nehme ich vollständig zurück. Es würde den Höhepunkt einebnen, also genau das Problem von Runde 5 wieder erzeugen.

### Urteil

- **Runde 6 bleibt FREIGEGEBEN.** Das MP4 von Runde 7 ist dieselbe Datei.
- **Kann:** Den Ausklang von Donner 2 neu rendern und einchecken.
- **Prüf-Mischung:** verständlich, LRA 6,6 LU, angemessen. Kein weiterer Handlungsbedarf bei der Einheitlichkeit, solange Phil die Satzlücken nicht aufgeben will.

### Nachtrag: Ursache des Wiederanstiegs im Ausklang (Hinweis der Musikabteilung, 9a63513)

Meine Deutung bei Runde 6 („Die Kompression setzt nach dem ausgenommenen Fenster wieder ein“) war **falsch**. Das Ausnahmefenster für Donner 2 reichte schon in Runde 6 bis zum Ende (25,95 + 1,2 s ≥ 27 s), die Kompression greift im Ausklang gar nicht. Der Wiederanstieg (−16,7 → −15,0 dB) liegt im Material selbst: Das Donnergrollen aus dem Studio-Ton ist mit ca. 1,7 Hz amplitudenmoduliert, dazu kommt der Chor. Ein natürliches Rollen ist kein Mangel. Der Kann-Punkt entfällt; **Runde 6 bleibt die gültige, freigegebene Spur.**
