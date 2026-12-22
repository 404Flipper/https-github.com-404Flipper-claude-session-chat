# Kontrollbericht: Folge 1, Prolog · Tonspur der Musikabteilung, Runde 3

Geprüft wurde `ergebnis/v7-musik-3/beerenkrieg-f01-prolog-v7-musik-3.mp4` (Branch `claude/beerenkrieg-musik`, Commit a14166b). Grundlage sind die Kann-Punkte aus `v7-musik-2-bericht.md`; verglichen habe ich mit Runde 2 (c49bb89).

**Ich habe nicht gehört, nur gemessen.** Gemessen ist der fertige Mix, unabhängig von der `messung.txt` der Abteilung. Beide Runden habe ich mit demselben Verfahren gemessen: Höhenband 3–9 kHz je Einstellung (E1 0–6 s, E2 6–11, E3 11–17, E4 17–22, E5 22–27).

## Kann-Punkte

| Punkt | Runde 2 | Runde 3 | Urteil |
|---|---|---|---|
| E2 Wind von links (Höhenband L−R) | +3,4 dB | **+4,1 dB** | erfüllt (Richtung verstärkt) |
| E5 Wind innerhalb 3,5 dB von E4 (Höhenband) | E4 −36,4 / E5 −42,4 → 6,0 dB | E4 −36,5 / E5 −39,5 → **3,0 dB** | erfüllt |

Hinweis zur Messung: Für Runde 2 hatte ich mit einem anderen Fensterverfahren E2 = +1,4 dB gemessen. Mit dem jetzt einheitlichen Verfahren liegt Runde 2 bei +3,4 dB. Entscheidend ist der Vergleich im selben Verfahren: E2 ist um 0,7 dB weiter nach links gerückt.

## Unverändert?

| Punkt | Messung | Urteil |
|---|---|---|
| Bild | Videostrom-MD5 Runde 2 = Runde 3 (ee11aee6…) | gleich |
| Musik | Tiefband < 250 Hz je Einstellung ±0,2 dB. Mittenband 250–2000 Hz in E1–E4 ±0,1 dB, in E5 +2,9 dB (Wind). Das Differenzsignal Runde 3 − Runde 2 liegt 15–25 dB unter dem Mix, also nur die Atmo ist geändert. | gleich |
| Lautheit | −19,0 LUFS (vorher −19,3), LRA 6,0 LU, Spitze −2,5 dBFS | OK |
| Schnitte | 6 s −19,5 → −20,6 · 11 s −26,3 → −25,3 · 17 s −23,8 → −24,4 · 22 s −28,0 → −22,4 dB (vorher −23,8) | OK, der Sprung bei 22 s (Einsatz der Donnersippe) ist um 1,4 dB stärker, aber gewollt |
| Effekte über die Schnitte | Die Atmo läuft durch, keine Abrisse; die Treffer sind laut Abteilung 8/8 unverändert, Musik und Effekte unverändert (siehe oben) | OK |

## Neu: Platz für Satz 5

| Satz | Bett im Satz / 0,8 s davor, Runde 2 | Runde 3 |
|---|---|---|
| 1 (1,3 s) | −36,4 / −27,3 | −36,5 / −27,5 |
| 2 (6,9 s) | −35,7 / −23,0 | −35,9 / −23,1 |
| 3 (12,4 s) | −31,4 / −22,6 | −31,5 / −22,7 |
| 4 (18,0 s) | −33,3 / −23,9 | −33,4 / −23,9 |
| **5 (22,75 s)** | −30,5 / −24,0 → **6,5 dB** | −27,8 / −22,6 → **4,8 dB** |

Unter Satz 5 („Meine Armee …“) ist der angehobene Wind **nicht abgesenkt**. In Runde 2 hatte ich gebeten: „Grundwind E5 anheben, **unter Satz 5 weiter abgesenkt**“. Das Bett liegt im Satz jetzt 2,7 dB höher als in Runde 2, die Absenkung beträgt nur noch 4,8 dB (Standard ≥ 6 dB). Gegen die geplante Stimme bleibt laut Abteilung genug Abstand (Musik 20,9 dB darunter). Das Bett im Ganzen ist aber wegen des Windes näher an die Stimme gerückt.

```
[F01 Prolog · Atmo E5 · Sollte]
Ist: Wind unter Satz 5 (22,75–25,76 s) mit angehoben, Bett im Satz −27,8 dB, Absenkung 4,8 dB.
Soll: Den Wind nur außerhalb von Satz 5 anheben. Unter dem Satz auf den Stand von Runde 2 (−30,5 dB) oder tiefer,
      Rampe 0,3 s vor und nach dem Satz.
Prüfung: Bett im Satz ≥ 6 dB unter dem Fenster davor; E4/E5 außerhalb des Satzes weiter ≤ 3,5 dB.
```

## Urteil

**Runde 3: FREIGABE mit Auflage.** Beide Kann-Punkte sind erfüllt, Bild und Musik sind unverändert. Auflage ist die Absenkung unter Satz 5 (Sollte). Die Freigabe von Runde 2 bleibt bestehen, falls Runde 3 nicht nachgebessert wird.

## Hinweis an das Studio (Gesamtfassung)

Die abgenommene Gesamtfassung von Folge 1 (392f6ac) enthält im Prolog den Ton von **Prolog v10 des Studios** (eigene Mischung, Absenkung ≥ 9 dB), nicht diese Tonspur der Musikabteilung. Soll Runde 3 in die Gesamtfassung übernommen werden, gilt:
- Den Prologton in der Gesamtfassung ersetzen und den Übergang bei 27 s (Prolog → Block 01) nachmessen.
- Die Absenkung unter allen 5 Prologsätzen neu messen. Das Studio-Ziel ist ≥ 9 dB; diese Spur liegt bei 6,5–13 dB und unter Satz 5 erst nach der Auflage über 6 dB.
- Gesamtlautheit und True Peak neu messen. Der Prolog liegt mit −19,0 LUFS unter dem Studio-Prolog (−16,2); das Ganze muss wieder auf −16 ± 1 normiert werden.
- Das Bild bleibt gleich; der Bildversatz-Fix aus v2 (648 Bilder Prolog) ist zu erhalten.

## Nachprüfung Runde 4 (Commit cc66cfe, `ergebnis/v7-musik-4/`)

| Punkt | Messung (eigene, nicht gehört) | Urteil |
|---|---|---|
| Absenkung Satz 5 | Bett im Satz −30,6 dB, 0,8 s davor −22,8 dB → **7,8 dB** (Runde 3: 4,8) | erfüllt |
| Übrige Sätze | 9,1 / 12,9 / 8,9 / 9,4 dB | OK |
| E5 außerhalb des Satzes gegen E4 | Höhenband −39,1 gegen −36,5 dB → **2,6 dB** (≤ 3,5), L−R +7,0 dB | erfüllt |
| E1–E4 | Höhenband und L−R gleich wie Runde 3 (E2 +4,1 dB) | OK |
| Sonst unverändert | Videostrom-MD5 = v7. Differenzsignal Runde 4 − Runde 3 außerhalb 22–27 s bei −40,7 dB (Encode-Rauschen). | OK |
| Lautheit | −19,2 LUFS, LRA 6,7 LU, Spitze −2,4 dBFS | OK |
| Schnitte | wie Runde 3 | OK |

**Runde 4: FREIGEGEBEN.** Die Auflage ist erfüllt; Runde 4 ersetzt Runde 2 als freigegebene Prolog-Tonspur der Musikabteilung. Der Hinweis an das Studio zur Gesamtfassung gilt unverändert.
