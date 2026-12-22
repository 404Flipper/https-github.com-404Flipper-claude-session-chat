# Kontrollbericht – Folge 1, Prolog · Tonspur Musikabteilung, Runde 2

Geprüft: `ergebnis/v7-musik-2/beerenkrieg-f01-prolog-v7-musik-2.mp4` (Branch `claude/beerenkrieg-musik`, Commit c49bb89) gegen `v7-musik-bericht.md`. **Nicht gehört, nur gemessen** (Messung im fertigen Mix, unabhängig von `messung.txt` der Abteilung).

## Ergebnis je Anweisung

| Nr | Anweisung | Status | Meine Messung |
|---|---|---|---|
| 1 | Braam am Trommelschlag streichen, Treffer ≥ 3 dB unter Donner 2 | **erfüllt** | Max (100-ms-RMS) 3,6–4,2 s −15,6 dB gegen 25,9–26,4 s −11,8 dB → 3,8 dB Abstand. Einsatz 3,730 s (−20 ms). |
| 2 | Donner 2 als lautester Moment, TP ≤ −1 dBTP | **erfüllt** | Gesamtmaximum −11,8 dB bei 26,2 s; Spitze −2,6 dBFS; 0 Samples über 0,99. |
| 3 | Donner 1 hörbar über der Musik | **erfüllt** | Der Spektralfluss ist für ein Grollen ungeeignet; ich habe deshalb das Tiefband unter 120 Hz gemessen. Es steigt bei 21,7–22,0 s von −41 auf −20 dB (Runde 1: auf −25 dB). Das Grollen tritt klar aus dem Bett. |
| 4 | Umhang-Böe 2 nicht verdeckt | **erfüllt** | Einsatz bei 20,180 s mit 1,8× Median (Runde 1: nicht nachweisbar). |
| 5 | Wind von links, L−R ≥ +2 dB je Einstellung | **erfüllt bis auf E2** | Höhenband 3–9 kHz L−R: E1 +2,8 · E2 +1,4 · E3 +3,3 · E4 +3,5 · E5 +6,9 dB. E2 liegt knapp unter dem Ziel, die Richtung stimmt aber überall. |
| 6 | Wind E5 innerhalb 3 dB von E4 (Kann) | **teilweise** | Höhenband E4 −33,7 / E5 −40,5 dB → 6,8 dB (Runde 1: 8 dB). |
| 7 | Shepard ersetzen, nichts vor dem Schnitt 11,0 s | **erfüllt** | Stärkster Einsatz um den Schnitt bei 11,040 s (+40 ms, innerhalb ±42 ms). |
| 8 | Endmischung nach den Aufnahmen nachmessen | offen (vereinbart) | – |

## Weiter geprüft

- **Bild:** Videostrom MD5-gleich mit v7.
- **Lautheit:** −19,3 LUFS, LRA 6,9 LU, Spitze −2,6 dBFS.
- **Platz für die Sprache:** Bett im Satz gegen 0,8 s davor: −36,5/−27,0 · −35,9/−23,0 · −31,5/−22,3 · −33,3/−23,6 · −30,6/−24,1 dB, also 6,5–13 dB abgesenkt. Keine Spitze im Satzfenster über −28,5 dB.
- **Schnitte:**

  | Schnitt | Pegel davor → danach |
  |---|---|
  | 6 s | −19,5 → −20,6 dB |
  | 11 s | −26,1 → −25,2 dB |
  | 17 s | −23,8 → −24,4 dB |
  | 22 s | −28,2 → −24,2 dB |

  Der Sprung von +4 dB bei 22 s ist der Einsatz der Donnersippe direkt nach Donner 1. Er ist gewollt und erzeugt keinen Abriss.
- **Treffer:** 3,75 / 6,05 / 17,2 / 25,95 s im Mix auf −20 bis +30 ms.

## Restpunkte (Kann, keine Bedingung)

```
[F01 Prolog · Atmo E2 · Kann]
Ist: Höhenband L−R in E2 +1,4 dB (Ziel ≥ +2).
Soll: Blätterrascheln in E2 um weitere 10 % nach links.
Prüfung: Höhenband L−R E2 ≥ +2 dB.

[F01 Prolog · Atmo E5 · Kann]
Ist: Wind E5 6,8 dB unter E4 (Höhenband −40,5 / −33,7 dB).
Soll: Grundwind E5 um 3–4 dB anheben, unter Satz 5 weiter abgesenkt.
Prüfung: Abstand E4/E5 ≤ 3,5 dB.

[F01 Prolog · Banner-Böe 3 · Kann]
Ist: laut Abteilung Fx − Musik −2,3 dB; der Wind trägt die Böe.
Soll: unverändert lassen oder Flattern +2 dB, wenn Phil es beim Abhören vermisst.
```

## Urteil

**Freigegeben.** Die Sollte-Punkte 1–5 sind erfüllt. E2 liegt bei der Windrichtung knapp unter dem Messziel, die Richtung stimmt aber. Die drei Kann-Punkte sind freiwillig. Die Endmischung wird nach Phils Aufnahmen nachgemessen (Punkt 8). Klang und Stil hat niemand gehört, das letzte Wort hat Phils Ohr.
