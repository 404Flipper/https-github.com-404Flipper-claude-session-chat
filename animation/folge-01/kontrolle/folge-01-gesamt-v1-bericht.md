# Folge 1: Endabnahme der Gesamtfassung v1

Geprüft wurde Branch `claude/beerenkrieg-studio`, Commit 1a454f8, Ordner `ergebnis/folge-01-gesamt/`. Die Fassung besteht aus drei Dateien:
- `teil1` (1080p, 212,0 s, 5088 Bilder)
- `teil2` (1080p, 228,04 s, **5473 Bilder**)
- `720p` (439,99 s, 10 559 Bilder)

Gegenstücke waren die freigegebenen Blockdateien: Prolog v10, B01 v2, B02 v3, B03 v2, B04 v3, B05 v3, B06 v4, B07 v2, B08 v5.

Bilder: `gesamt-v1/`.

## A) Kurzurteil

**Nacharbeit (1 Muss).** Die gesamte Bildspur ist um **ein Bild verschoben**. Am Anfang steht ein zusätzliches Bild, deshalb beginnt `teil2` mit einem Blitzbild aus Einst. 43. Alles andere ist in Ordnung:
- Inhalt identisch mit den freigegebenen Blöcken.
- Saubere Blockübergänge.
- Ton im Standard.
- Untertitel vollständig.
- Kanten sauber.

## B) Prüfungen

| Punkt | Messung | Urteil |
|---|---|---|
| Inhalt = freigegebene Blöcke | Bildgenauer Vergleich (Bildnummern, 240×135) an Stichproben in allen 9 Teilen. Mit einem Bild Versatz liegt die PSNR bei 43–49 dB, also Encode-Unterschied, gleicher Inhalt. Auch die Zeitstichproben (4 je Block, 1080p und 720p) liegen nach Versatzkorrektur bei 41–43 dB. | erfüllt |
| **Bildversatz** | Bild N+1 der Gesamtfassung entspricht Bild N der Blockdatei, durchgehend vom Prolog (Bild 300) bis Block 08 (Bild 830). Folgen: (1) `teil1` endet ein Bild vor dem Ende von Block 04; (2) **`teil2` beginnt mit genau diesem letzten Bild von Einst. 43** (Bild 0 von `teil2` gegen das letzte Bild von `teil1`: 42 dB, gegen Block 05 Bild 0: 11,8 dB), also ein Blitzbild; (3) Bild gegen Ton: Bei der Explosion in 55 kommt der Bildsprung in Block 05 17 ms nach dem Ton-Einsatz, in der Gesamtfassung **68 ms** danach. | **Muss** (Blitzbild), Sync Sollte |
| Blockübergänge | An allen 7 Blockgrenzen ein einzelner, sauberer Schnitt, kein doppeltes Bild (nur gewollte Holds) | OK |
| Schnitt teil1/teil2 | Ton nahtlos (letzte und erste 20 ms −22,8 / −25,1 dB, gleiches Bett). Bild siehe Blitzbild. Im 720p bei 212 s nur ein sauberer Schnitt. | Muss (Bild) |
| Gesamtton | 1080p `teil1` + `teil2` zusammengesetzt: −16,5 LUFS, Spitze −1,6 dBFS. 720p: −16,5 LUFS, Spitze −1,3 dBFS. | OK |
| Absenkung | 51 Satzgruppen, eigene RMS-Messung. Zwei Gruppen fallen im Fenster vorher unter 6 dB: 50,8 s (davor die gewollte Stille nach der Titelkarte, danach 14 dB) und 317,1 s „Waaah!“ (davor der Treffer-Effekt; gegen das Bett bei 316,5 s ca. 7–10 dB). Beide in Ordnung. | OK |
| Titelkarte Ende B01 | Musik blendet bei 49,5 s für 0,5 s auf Stille, wie in der freigegebenen B01 v2: gewollt | OK |
| Untertitel | An allen 51 Satzgruppen (Start + 1 s) ist im unteren Bildband Schrift mit Kontur zu erkennen | OK |
| Kanten 47/86 | 1080p und 720p 4-fach (eigene Ausschnitte): Tuschelinien ohne Blockartefakte oder Ringing, die Irisstriche in 86 auch in 720p getrennt | OK |
| Kontinuität | Folgt aus dem bildgleichen Inhalt der freigegebenen Blöcke; Stichproben (Büschel, Kessel, Brille, Spritzer) wie in den Blockberichten | OK |

## C) Anweisung ans Studio

```
[Folge 1 · Gesamtfassung · Muss]
Ist: Die Bildspur hat am Anfang ein zusätzliches Bild. Alles ist um 1 Bild verschoben,
     teil2 beginnt mit dem letzten Bild von Einst. 43 (Blitzbild), Bild läuft 68 ms hinter dem Ton
     (Blockdatei: 17 ms).
Soll: Zwischenmaster ohne das zusätzliche erste Bild aufbauen, sodass Bild n der Gesamtfassung = Bild n der Blockfolge ist.
      Dann teil1 = Bilder 0–5087, teil2 = ab Bild 5088 (5472 Bilder), 720p = 10 560 Bilder.
Prüfung: teil2 Bild 0 = Block 05 Bild 0; Bild 300 = Prolog Bild 300; Explosion 55: Bild gegen Ton ≤ 20 ms.
```

## D) Urteil

**Gesamtfassung v1: Nacharbeit.** Es ist nur der Bildversatz zu beheben. Danach erwarte ich eine schnelle Nachprüfung (Bildnummern-Abgleich, teil2-Start, Sync).

## Nachprüfung v2 (Commit 392f6ac)

| Punkt | Messung | Urteil |
|---|---|---|
| Bildzahlen | `teil1` 5088, `teil2` 5472, `720p` 10 560 (gezählt) | erfüllt |
| Bildversatz | Bildgenaue Stichproben: Prolog 300, B02 700, B04 1170, B05 2, B06 800 (720p), B07 500, B08 830. Versatz 0, PSNR 43–47 dB. Wo ±1 auftritt, ist es ein Hold mit gleichem Bild. | erfüllt |
| teil2-Start | Bild 0–2 = Block 05 Bild 0–2 (48,7 / 48,4 / 47,0 dB), **kein Blitzbild**. Das letzte Bild von `teil1` = das letzte Bild von Block 04 (44,4 dB). | erfüllt |
| Sync | Explosion 55: Bild 17 ms nach dem Ton-Einsatz, gleich wie in der Blockdatei (< 1 Bild) | erfüllt |
| Ton 720p | −16,5 LUFS, Spitze −1,2 dBFS | OK |

**Gesamtfassung v2: FREIGEGEBEN.** Folge 1 ist damit abgenommen.

## Ton-Nachabnahme v3 (Commit 996a2c5, nur Ton)

Anlass war Sirs Kritik: „Wind viel zu laut, Musik schwankt extrem“. **Ich habe nicht gehört, nur gemessen**, und zwar am 720p und an den Teildateien, jeweils im Vergleich mit v2.

| Punkt | Messung v3 (v2) | Urteil |
|---|---|---|
| Bild bitgleich zu v2 | Videostrom-MD5 für Teil 1, Teil 2 und 720p jeweils identisch | erfüllt |
| Lautheit, True Peak je Datei | Teil 1 −16,8 LUFS / −2,2 dBFS; Teil 2 −15,8 / −2,3; 720p −16,3 / −1,8 | erfüllt |
| LRA | 720p 12,3 LU (15,8), Teil 1 12,1, Teil 2 12,7. Darin sind die Satzlücken enthalten. | besser |
| Absenkung, 51 Gruppen | Alle Gruppen ≥ 6 dB, gemessen vor bzw. nach dem Satz. Die knappen Gruppen: **22,65 s 11,8 dB**, **401,6 s 8,3 dB**. Drei Gruppen liegen im Vorher-Fenster unter 6 dB, haben danach aber 7,9–11,8 dB: 50,8 s (Stille nach der Titelkarte), 163,4 s (5,0 / 10,8 dB) und 317,1 s (Treffer-Effekt davor). | erfüllt |
| Musik schwankt an den Schnitten | Pegel am Schnitt gegen 1,2–1,8 s davor bzw. danach, 22 Schnitte ohne Satz: Median **v2 −2,2 dB (Einbruch) → v3 +1,2 dB (kein Einbruch)**; schlimmster Schnitt −7,1 → −5,6 dB | deutlich besser |
| Bett zwischen den Sätzen (0,4 s, P10–P90) | 14,2 dB (16,5) | besser |
| Pumpen | Pegeländerung im Bett je 50 ms: Median 0,33 dB, 95 % 2,46 dB (v2 0,42 / 2,52). Keine neue Regelbewegung. | OK |
| Blockgrenzen | ohne Abriss; 50 s ist die gewollte Stille nach der Titelkarte, 163 s die Satzabsenkung | OK |
| **Wind** | Höhenband 3–7 kHz gegen den Mix, außerhalb der Sätze in 1-s-Fenstern: Median **v2 −21,3 dB → v3 −23,8 dB**. Je Fenster 0 bis −4,7 dB leiser (Median −2,0 dB). Der Wind ist im Höhenband weiter klar vorhanden. | hörbar, leiser |

### Zum Wind

Die Werkstatt senkt den Bezugspegel der Atmo um ca. 7 dB. **Im fertigen Mix kommt davon relativ zur Musik nur etwa 2–2,5 dB an.** Der Grund ist der neue Pegelausgleich und das dichtere Musikbett; das Höhenband enthält allerdings auch Musik und Effekte. Der Wind ist leiser und weiter hörbar. Ob das Sirs „viel zu laut“ trifft, kann nur sein Ohr entscheiden. Falls nicht, wären weitere 3–4 dB nur auf der Atmo der nächste Schritt; Platz dafür ist da (Höhenband −23,8 dB unter dem Mix).

### Urteil

**Ton v3: FREIGEGEBEN.** Alle Normen sind eingehalten, die Musik schwillt an den Schnitten nicht mehr ab, es gibt kein Pumpen, und das Bild ist bitgleich. Hinweis: Der Wind ist gemessen nur ca. 2 dB leiser im Verhältnis zur Musik. Bitte Sirs Höreindruck abwarten.

Hinweis: Laut GESAMT-NOTIZ tragen die freigegebenen Einzelblock-Dateien noch den alten Ton. Die Gesamtfassung v3 ist die maßgebliche Tonfassung.

## Ton-Nachabnahme v4 (Commit d686b88, nur Ton)

Anlass war Sirs Kritik: „Wind immer noch viel zu laut“, „Musik ein klein wenig aufregender“. **Ich habe nicht gehört, nur gemessen.** Verglichen habe ich mit v3.

| Punkt | Messung v4 (v3) | Urteil |
|---|---|---|
| Bild bitgleich zu v2 | Videostrom-MD5 für Teil 1, Teil 2 und 720p identisch | erfüllt |
| Lautheit / Spitze | Teil 1 **−17,0** LUFS / −2,6 dBFS (an der Untergrenze); Teil 2 −15,5 / −2,2; 720p −16,3 / −2,0; LRA 720p 12,2 LU | erfüllt |
| Absenkung, 51 Gruppen | Alle ≥ 8,0 dB, gemessen vor bzw. nach dem Satz. 22,65 s: 11,9 dB; 401,6 s: 9,9 dB. Bei 50,8 / 163,4 / 317,1 s liegt nur das Vorher-Fenster darunter (Titelstille, Treffer); danach sind es 8,5–12,1 dB. | erfüllt |
| Explosionen und Treffer | Spitze über Bett: Explosion 55 6,5 dB (6,1), Explosion 75 5,9 (6,3), Donner 2 im Prolog 13,7 (13,4). Treffer 62 bleibt im Bett (−0,9 dB, v3 −3,6). Pauke und Arpeggio decken nichts zu. | OK |
| Pauke/Arpeggio unter den Sätzen | Rhythmische Spitzen im Satzfenster (50 ms, Spitze über Median): Median **5,7 dB (v3 2,3)**, z. B. 363,6 s 6,6 dB, 384,6 s 6,8 dB. Die Pulse sind unter den Sätzen also deutlich spürbar, liegen aber im abgesenkten Bett. Die Spitze bei 116,4 s ist die gewollte Pause vor Selins Leuchten (gleich in v3). | Hinweis |
| Pumpen | Bett-Änderung je 50 ms: Median 0,61 dB, 95 % 4,27 dB (v3 0,32 / 2,26). Der Anstieg kommt vom **Rhythmus** (Hüllkurvenperiode ca. 0,5 s), nicht von einer Regelbewegung. Kein Pumpen im Sinne einer Pegelregelung. | OK |
| **Wind** | Höhenband 3–7 kHz gegen Mix außerhalb der Sätze: Median **−30,9 dB (v3 −23,8)**, also ca. 7 dB weniger. Im Prolog −21,6 dB (v3 −14,5). Das Band wird jetzt von der Musik bestimmt. | Meldung |

### Meldung Wind

Gemessen ist der Wind jetzt etwa 7 dB leiser als in v3 und tritt im Höhenband hinter die Musik zurück. Er dürfte nur noch in ruhigen Momenten als leises Rauschen wahrnehmbar sein, unter Musik und Pauke kaum. Ob das Sirs Absicht trifft oder schon zu wenig ist, kann nur sein Ohr entscheiden.

### Hinweis für die Sprachaufnahmen

Pauke und Arpeggio erzeugen unter den Sätzen rhythmische Spitzen (Median 5,7 dB über dem Bett-Median). Sobald die Stimmen da sind, bitte prüfen, ob der Puls mit dem Sprechrhythmus konkurriert. Falls ja, die Pauke unter den Sätzen um weitere 3–4 dB absenken. Kann, kein Mangel.

### Urteil

**Ton v4: FREIGEGEBEN.** Alle Normen sind eingehalten, die Absenkung beträgt mindestens 8 dB, Explosionen und Treffer stehen frei, und das Bild ist bitgleich.

## Abnahme Gesamtfassung v6 (Commit ea0aadd)

**Ich habe nur gemessen, nicht gehört.** Bild verglichen mit der zuletzt freigegebenen Gesamtfassung v4 (Stichprobe alle 4 s, PSNR).

| Punkt | Befund | Urteil |
|---|---|---|
| Bildzahlen | Teil 1 5088, Teil 2 5472, 720p 10 560 | OK |
| Änderungen gegenüber v4 | Nur dort, wo die NOTIZ es angibt:<br>• Prolog (Krone flattert)<br>• 10 (Wind)<br>• 13 (Pip gezeichnet)<br>• 23/24 (Plan-Krone jetzt mit Zacken, das Kann aus Block 03 ist erfüllt)<br>• 49 (Gras)<br>• 53–55a (gezeichnet)<br>Alle übrigen Stichproben sind gleich. | OK |
| Nebenbewegung | Krone im Prolog bewegt sich auf Zweiern als leichtes Wiegen, Linien bleiben 4-fach intakt, kein Schwimmen | OK |
| Gezeichnete Einstellungen | wie in Block 02 v4 und Block 05 v5 freigegeben | OK |
| Lautheit | 720p −16,3 LUFS / −2,6 dBFS; Teil 1 **−17,1** / −2,8; Teil 2 −15,5 / −2,0. Laut Anordnung gilt der Standard für die ganze Folge (Master −16,1); Teil 1 liegt 0,1 LU unter der Spanne der Einzeldatei, weil der erste Teil ruhiger ist. | OK (Hinweis) |
| Satzlücken, 51 Gruppen | Gegen das Bett vor dem Satz überall ≥ 8,6 dB. Wo das Fenster danach in den nächsten Satz fällt, ist das eine Satzgruppe, kein Mangel. | OK |
| Ausnahme 50,8 s | Davor liegt die Stille der Titelkarte, danach das Bett ≈ 12 dB über dem Satz. **Als Ausnahme akzeptiert.** Der Satz ist frei; die Regel will Platz für die Stimme, und der ist gegeben. | OK |

### Urteil

**Gesamtfassung v6: FREIGEGEBEN.**

**Wichtiger Hinweis zum Qualitätsstandard v2:** Nach Standard v2 gezeichnet sind bisher nur **5 von 95 Einstellungen** (13, 53, 54, 55, 55a). Alle übrigen Einstellungen sind die bisherige, nach Standard v1 freigegebene Werkstatt-Animation, mit Nebenbewegung ergänzt. Gegen Standard v2 gemessen (keine Notlösung, Figuren für die Einstellung gezeichnet) würden sie nicht bestehen. Die Freigabe gilt daher als **Zwischenstand**: technisch sauber und vollständig, aber noch nicht „richtig animiert“ im Sinne von Sirs Anordnung. Offen sind die Neuzeichnungen 14 und 45; danach folgen alle weiteren Einstellungen.

## Kurzabnahme Gesamtfassung v7 (Commit 7163131)

- 720p: 10 560 Bilder, −16,3 LUFS, Spitze −2,6 dBFS.
- Alle 51 Satzgruppen mit Lücke ≥ 8,6 dB.
- Gezeichnete Einstellungen 7, 11, 13, 16, 48, 53–55a, 61, 62 sind eingebaut (Stichproben `v7_stichproben.png`).
- In 7 ist Max im Bild oberhalb der Brust angeschnitten, der Kopf liegt außerhalb. Das ist für die Synchro zulässig. Es verschenkt aber das gezeichnete Profil. Kann: Bildausschnitt so legen, dass der Kopf im Profil im Bild ist; der Mund ist dort geschlossen.

**v7: FREIGEGEBEN als Zwischenstand.** Die volle Prüfung folgt mit v8 (zusätzlich 6, 25, 32, 68, 75a).

## Volle Abnahme Gesamtfassung v8 (Commit 558fa57)

| Punkt | Befund | Urteil |
|---|---|---|
| Bildzahlen | Teil 1 5088, Teil 2 5472, 720p 10 560 | OK |
| Lautheit | Teil 1 −17,1 / −2,8; Teil 2 −15,5 / −2,0; 720p −16,3 LUFS / −2,6 dBFS | OK |
| Satzlücken | alle 51 Gruppen ≥ 8,6 dB | OK |
| Gezeichnete Einstellungen (16) | Eingebaut sind 6, 7, 11, 13, 16, 25, 32, 48, 53–55a, 61, 62, 68, 75a, jeweils mit Mittelbild geprüft (`v8_gezeichnete_einstellungen.png`). Fußpunkte, Bodenschatten, Lichtangleich und Untertitel passen. | OK |
| 7 | Max' Profil ist jetzt im Bild, Mund geschlossen, Kriegsbemalung, Abendlicht. Das Kann aus v7 ist erfüllt. | OK |
| 75a | Flug → Smear → Knie mit Speedlines; Kapuze durchgehend. Zwischenstand wie vereinbart, Abrollen fehlt. | Zwischenstand |
| **32** | **Calis Kapuze liegt auf den Schultern**, nur die Mütze ist auf dem Kopf (`v8_e32_kapuze_e7.png`). Sheet und Serie: Kapuze über der Mütze. In 78 war genau das ein Muss. **Ich habe das bei der Freigabe von 32 übersehen.** Auf der Thumbnail-Tafel habe ich die Mütze für die Kapuze gehalten. | **Muss** |

### Urteil v8

**FREIGABE mit Auflage.** Technik, Ton und 15 der 16 gezeichneten Einstellungen sind in Ordnung. Auflage: 32 mit Kapuze über der Mütze neu zeichnen (nächste Gemini-Runde). Bis dahin ist 32 als Zwischenstand vertretbar, weil Cali im Profil mit der Mütze erkennbar bleibt. Einen Bruch zu 30/31, wo die Kapuze auf ist, gibt es aber.

Stand nach Standard v2: 16 von 95 Einstellungen gezeichnet, davon 14 ohne Vorbehalt freigegeben; 32 und 75a sind Zwischenstand.

---

## Gesamtfassung v9 (Commit 05afc6e, Branch claude/beerenkrieg-studio), 26.12.2026

Anfrage der Koordination. Maßstab ist Sirs Regel „keine Satzlücken“.

### Ergebnis: NACHARBEIT, nur am Prologton

| Punkt | Gemessen | Urteil |
|---|---|---|
| Bild | Video-MD5 von Teil 1, Teil 2 und 720p bitgleich zu v8 (558fa57) | ok |
| Teil 1 | −16,1 LUFS / −2,4 dBTP, LRA 3,9 | ok |
| Teil 2 | −16,2 LUFS / −2,9 dBTP, LRA 2,8 | ok |
| 720p | −16,2 LUFS / −2,5 dBTP, LRA 3,3 | ok |
| Balance Teil 1/2 | 0,1 LU Unterschied (v8: 1,6) | ok |
| Pumpen | 50-ms-Pegeländerung im Median 0,85 dB, keine Regelfahnen | ok |
| Satzlücken in den Blöcken | keine. Einzige Ausnahme 116,4 s „Und Selin …“: Laut Einstellungsliste (24) bricht der Ton dort ab, ohne Musik. Das ist gewollt. | ok |
| **Prolog = Musik-Runde 8?** | **nein** | **Nacharbeit** |

### Prolog

- `gesamt_zusammensetzen.py` setzt `PROLOG_TON = ergebnis/v9/beerenkrieg-f01-prolog-v9.mp4`. Das ist der alte Prolog v9, nicht die freigegebene Runde 8 aus `claude/beerenkrieg-musik` (c78d8a0).
- Abgleich der ersten 27 s von Teil 1 (die Hüllkurven-Korrelation vergleicht nur den Lautstärkeverlauf, die Wellenform-Korrelation das Signal selbst):

| Vergleich mit | Hüllkurven-Korrelation | Wellenform-Korrelation |
|---|---|---|
| Prolog v9 | 0,92 | 0,30 (wegen Höhenabsenker und Ausgleich) |
| Runde 8 | 0,52 | 0,11 |

- Im v9-Prolog sitzen noch Pegelstufen an Satzanfängen, die Runde 8 nicht hat:
  - 12,3 s: v9 fällt um etwa 7 dB (−15 → −22 LUFS-ähnlich), R8 bleibt flach (−21 → −23).
  - 17,9 s: v9 fällt um etwa 5–7 dB (−16 → −23), R8 bleibt flach (−20 → −23).
  - Das sind Satzlücken-Reste und verstoßen gegen Sirs Regel.

**Auflage:**
- `PROLOG_TON` auf `animation/folge-01/ergebnis/v7-musik-8/beerenkrieg-f01-prolog-v7-musik-8.mp4` aus c78d8a0 setzen.
- Den zusätzlichen Höhenabsenker gegen Wind weglassen, weil Runde 8 den Wind bereits ausgleicht.
- Danach Teil 1 und 720p neu ausgeben; Teil 2 bleibt unverändert.
- Bei der Nachprüfung wird die Wellenform-Korrelation der ersten 27 s gegen Runde 8 erwartet, mit höchstens 1 dB Pegelunterschied.

---

## Gesamtfassung v10 (Commit ca30464), Nachprüfung der v9-Auflage, 26.12.2026

### Ergebnis: FREIGEGEBEN

| Punkt | Gemessen | Urteil |
|---|---|---|
| Bild | Video-MD5 aller drei Dateien bitgleich zu v8/v9 | ok |
| Teil 1 | −16,1 LUFS / −1,5 dBTP, LRA 3,3 | ok |
| Teil 2 | −16,4 LUFS / −2,9 dBTP, LRA 2,8 | ok |
| 720p | −16,3 LUFS / **−1,1 dBTP**, LRA 3,1 | ok, knapp (Grenze ≤ −1,0) |
| Prolog = Runde 8 | Wellenform-Korrelation 0,988 (Teil 1) / 0,98 (720p), Versatz 0, Pegelabweichung im Median −0,02 / +0,08 dB, P1–P99 innerhalb ±0,7 dB | **Auflage erfüllt** |
| Naht bei 27 s | Donner 2 klingt auf −81 dB aus; danach blendet Block 01 über etwa 0,5 s ein. Größter Sample-Sprung 0,019 (normal sind 0,10). Kein Klick, kein Pegelsprung. | ok |
| Blöcke gegen v9 | Teil 2 −0,2 dB im Median (P5–P95 −0,4…0,0), weil der zweite Ausgleich über die ganze Folge entfällt | ok |
| Satzlücken | keine neuen. 6,8 s gehört zur freigegebenen Runde 8, 116,4 s ist laut Drehbuch ein Abbruch, 130,1 s ist ein Treffer vor dem Satz (wie in v9) | ok |

Hinweis, keine Auflage:
- Die 720p-Fassung hat nur 0,1 dB Abstand zur True-Peak-Grenze. Ursache ist die Donnerspitze im AAC-Kodierer.
- Wird die 720p-Fassung neu kodiert, sollte sie erneut gemessen werden. Wer Luft möchte, kann dafür −0,3 dB nur auf die 720p-Spur legen.

---

## Gesamtfassung v11 (Commit e431e58), 27.12.2026

### Ergebnis: FREIGEGEBEN

| Punkt | Gemessen | Urteil |
|---|---|---|
| Bildzählung | Teil 1 5088, Teil 2 5440, 720p 10 528 Bilder (= 438,67 s, −32 gegen v10) | ok |
| Teil 1 | Video-MD5 identisch mit v10 (53 liegt in Teil 2) | ok |
| 53 Pilot v2 | 720p Bild 6288–6431 = Clip Bild 0–143, keine Abweichung > 5 (Graustufen 48×27) | ok |
| 74 | Bild 8928–9023 = Clip 0–95, ohne Abweichung | ok |
| 75 | unverändert, um 24 Bilder vorgezogen (max. Abw. 0,4) | ok |
| 75a | Bild 9120–9183 = Clip 0–63, ohne Abweichung | ok |
| Rest der Folge | vor 53 sowie zwischen 53 und 74 unverändert; nach 75a unverändert, um 32 Bilder vorgezogen (max. 0,4) | ok |
| Lautheit / TP | Teil 1 −16,1 / −1,5; Teil 2 −16,3 / −1,8; 720p −16,5 / −1,3 | ok |
| Treffer | 53 Wurf: Anstieg bei 264,86 s. 74 Wurf: Freigabe der Hand bei Clip-Bild 40–42 (≈ 373,7 s), Wusch steigt ab 373,64 s, Spitze 373,88 s. 75a Explosion: +7,3 dB genau auf dem Schnitt 380,04 s. | ok |
| Schnitte | 262,0 / 268,0 / 372,0 / 376,0 / 382,67 s ohne Sprung > 3 dB; 380,0 s +5,9 dB ist der Explosionstreffer, gewollt | ok |
| Satzlücken | keine; kleinstes 0,4-s-Mittel in 370–385 s bei −23,5 dB, Bett durchgehend | ok |
| Untertitel 74 | „Dann eben nicht.“ eingebrannt, sichtbar bei 374,5 s | ok |

---

## Gesamtfassung v12 (Commit 5b67c0f), 28.12.2026: FREIGEGEBEN

| Punkt | Gemessen | Urteil |
|---|---|---|
| Bildzählung | Teil 1 5088, Teil 2 5428, 720p 10 516 Bilder (438,17 s) | ok |
| Lautheit / TP | Teil 1 −16,1 / −2,2; Teil 2 −16,3 / −2,9; 720p −16,5 / −2,4 | ok |
| Prolog | Korrelation mit R12 (Leitmotive) 0,983 | ok |
| 16 Dreier-Clips | Alle gefunden und bildgenau eingesetzt (Graustufen 48×27; Grundabstand 4–7 durch den 90er-Filter). Startzeiten: 028 136,0 · 034 163,0 · 036 172,5 · 037 176,5 · 044b 220,5 · 050a 250,5 · 053 261,5 · 056 280,5 · 059 294,5 · 059a 298,5 · 061 307,5 · 067 339,5 · 074 371,5 · 075 375,5 · 075a 379,5 · 076 382,17 s | ok |
| Impact-Bilder | Ausreißer nur in 075 Bild 24–27 und 075a Bild 12–15: Negativ, Rot/Schwarz, Weißblitz, wie vom Studio gemeldet und von Sir für 050 angeordnet | ok |
| Ton an den Clipgrenzen | Gegen v11 unverändert (163,0 s und 280,5 s geprüft) | ok |
| Bekannt | Kesselbruch 038/040 (Einzelbilder), 062 noch Einzelbild-Fassung | Hinweis |
