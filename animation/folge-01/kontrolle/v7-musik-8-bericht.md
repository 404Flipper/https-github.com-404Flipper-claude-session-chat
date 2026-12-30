# Prüfbericht Prolog v7, Musik Runde 8 (ohne Satzlücken)

Geprüft: `animation/folge-01/ergebnis/v7-musik-8/beerenkrieg-f01-prolog-v7-musik-8.mp4` (Commit c78d8a0, Branch `claude/beerenkrieg-musik`), 26.12.2026.
Maßstab: Sirs Regel „keine Satzlücken in der ganzen Folge“ (Prüfliste v2). Die Lücken-Prüfung (≥ 6 dB) entfällt.

## Ergebnis: FREIGEGEBEN

| Punkt | Soll | Gemessen | Urteil |
|---|---|---|---|
| Bild | unverändert gegen v7 | Video-MD5 ee11aee6… identisch | ok |
| Lautheit | −16 ± 1 LUFS | −16,0 LUFS | ok |
| True Peak | ≤ −1 dBTP | −1,4 dBTP | ok |
| LRA / Kurzzeit-Spanne | (nur Beobachtung) | 4,4 LU / 5,5 LU | ok |
| Treffer | alle auf dem Bild | Trommel, Glitzern, Banner, Umhang, Donner 1/2 an den Sollzeiten | 8/8 ok |
| Donner 2 über Trommel | lauteste Stelle | +5,0 dB | ok |
| Satzlücken | keine | Momentan-Lautheit ohne Einbrüche unter den Sätzen | ok |

## Schnitte (Momentan-Lautheit 0,5 s davor / 0,4–0,9 s danach, LUFS)

| Schnitt | R6 | R8 |
|---|---|---|
| 6 s | −16,7 / −22,1 | −17,2 / −21,8 |
| 11 s | −22,4 / −20,5 | −22,8 / −21,1 |
| 17 s | −20,0 / −19,9 | −21,1 / −21,1 |
| 22 s | −23,9 / −21,5 | −28,6 / −23,6 |

- Kein neuer Sprung gegenüber R6.
- Bei 22 s ist die Stille vor Donner 1 rund 4,7 dB tiefer als in R6. Das ist der statische Ausgleich (−2,6 dB) plus der Wegfall der Satz-Absenkung, also ein Spannungsloch vor dem Donner. Es ist gewollt hörbar und kein Fehler.

## Pumpen

- Hüllkurve R8 gegen R6 in 50-ms-Fenstern, auf 1 s geglättet: Die Pegelunterschiede sind blockweise konstant (+6,4 / +3,5 / +4,2 / −4,7 dB). Sie liegen dort, wo früher die Satzlücken saßen, und decken sich mit dem angegebenen statischen Ausgleich.
- Nachhall der Trommel (4,0–5,5 s): −1,0 bis +0,1 dB.
- Ausklang Donner 2: höchstens −4,3 dB. Das liegt im Rahmen der angegebenen Kompression auf dem Donner (≤ 2,9 dB) plus Ausgleich.
- Kein Atmen und kein Ein- und Ausregeln zwischen den Treffern.

## Tragen die Effekte ohne Lücken?

Spitze der ersten 300 ms gegen den Median der Sekunde davor (R6 / R8), zusätzlich R8 gegen die 0,3 s unmittelbar davor:

| Effekt | R6 | R8 | R8 gegen 0,3 s davor |
|---|---|---|---|
| Trommel | 11,9 | 8,2 | 7,9 |
| Glitzern 1 | 10,8 | 6,9 | 5,1 |
| Glitzern 2 | 8,9 | 4,6 | 2,3 |
| Glitzern 3 | 2,0 | 2,0 | 3,2 |
| Banner 1 | 2,5 | 1,7 | 0,8 |
| Banner 2 | 7,1 | 2,6 | 1,4 |
| Banner 3 | 2,5 | 2,5 | 1,2 |
| Umhang 1 | 1,8 | 1,7 | 1,4 |
| Umhang 2 | 6,3 | 3,3 | 1,7 |
| Donner 1 | 6,8 | 6,5 | 7,5 |
| Donner 2 | 15,6 | 15,9 | 17,1 |

Bewertung:

- Die Verluste bei Glitzern 2, Banner 2 und Umhang 2 kommen allein daher, dass die Lücke davor fehlt. Das ist die Folge von Sirs Regel und kein Mischfehler.
- Gegen die gleichzeitige Musik liegen alle Effekte auf R6-Niveau (Angabe der Musikabteilung ≤ 1 dB). Banner 1/3 und Umhang 1 waren schon in R6 mit diesen Werten abgenommen.
- Trommel und beide Donner tragen deutlich. Glitzern 1 trägt.
- Hinweis, keine Auflage: Glitzern 2 (+2,3 dB) ist der schwächste Akzent mit Bildbezug. Soll er so deutlich bleiben wie in R6, reichen etwa +2 dB auf den Effekt allein. Der True Peak hat dort Luft.

## Grenzen der Messung

- Ohne Spuren-Stems lässt sich der Effekt nicht sauber von der gleichzeitigen Musik trennen. Die Tabelle misst Ankunft gegen Umgebung.
- Die Sprachverständlichkeit wird gesondert geprüft, sobald Sprachaufnahmen vorliegen.

---

## Runde 9 (Commit e74eeda), 28.12.2026: FREIGEGEBEN

- Bild: MD5 ee11aee6… identisch mit v7.
- Lautheit −16,0 LUFS, LRA 4,5 LU, True Peak −1,4 dBTP.
- Gegen R8 hat sich nur 9,50–9,75 s geändert, höchstens +1,1 dB im 50-ms-Mittel; die +2 dB stecken in der Effektspitze.
- Glitzern 2 gegen die 0,3 s davor: 3,4 dB (R8 2,3). Er trägt jetzt.
- Glitzern 3: 2,9 dB (R8 3,2). Er verliert leicht, weil der Ausklang von Glitzern 2 hineinfällt; das bleibt vertretbar.
- Donner 2 unverändert (17,1).

---

## Runde 10 (Commit 6709974, ElevenLabs Musik und Effekte), 28.12.2026: FREIGEGEBEN mit Hinweisen; Klangurteil durch Sir

Gemessen, nicht gehört.

| Punkt | Befund |
|---|---|
| Bild | MD5 identisch mit v7 |
| Lautheit / TP | −15,9 LUFS, LRA 2,8, TP **−1,0** (an der Grenze). Nach AAC 128k (720p-Weg) −1,2 dBTP: hält, aber ohne Reserve. **Empfehlung:** −0,3 dB auf den Master. |
| Schnitte 6 / 11 / 17 / 21,75 s | Musik wechselt auf den Schnitten, ohne Sprung über 2 dB. 25,95 s: +11 dB auf Donner 2, gewollter Höhepunkt. |
| Effekte (Spitze gegen 0,3 s davor) | Trommel 6,5 (R8 7,9), Glitzern 1/2/3: 4,2 / 6,3 / 6,4 (R8 5,1 / 2,3 / 3,2), Banner 1: 3,2 (0,8), **Donner 1: 4,7 (7,5)**, Donner 2: 12,9 (17,1). Die Glitzer und das Banner tragen jetzt besser. **Donner 1 ist schwächer**; Donner 2 trägt, aber zum großen Teil über den Musikschlag (Effekt allein −1,6 dB gegen die Musik). |
| Stimme gegen Musik (Probe-Mischung) | Stimme als Differenz Probe minus Hauptspur, mit Pegelangleich. In Abschnitten ohne Stimme liegt der Rest bei −40 dB, die Trennung ist also sauber. Mit Stimme liegt sie breitbandig 3–10 dB über der Musik. Die Angabe der Musikabteilung im Sprachband (10,5–18,4 dB) ist plausibel. Die Musik verschluckt die Stimme nicht, und die Stimme drückt die Musik nicht weg. |
| Pumpen | Die Sprachband-Absenkung ist statisch je Abschnitt; kein Regeln. |

Hinweise:
1. **Donner 1** etwa +3 dB, damit er wie in R8 trägt.
2. **True Peak:** −0,3 dB Reserve.
3. **Leitmotive:** Die KI-Musik spielt die Serienthemen nicht (Hinweis der Musikabteilung). Ob das für Sir in Ordnung ist, entscheidet er.
4. Ob es nach „großem Fantasy-Anime“ klingt und zur Stimmung passt, kann nur Sir hören.

## Runde 11 (Commit a495c22), 28.12.2026: FREIGEGEBEN

- Bild: MD5 identisch mit v7.
- Lautheit −16,4 LUFS (innerhalb −16 ± 1), LRA 2,9, TP −1,6 dBTP. Die Reserve ist da.
- Gegen R10: insgesamt −0,5 dB (Master). Abweichungen über 1 dB nur 21,9–22,9 s, also im Ausklang von Donner 1.
- Donner 1, Spitze gegen 0,3 s davor: 6,5 dB (R10 4,7). Er trägt jetzt.
- Donner 2 (13,0) und Glitzern 2 (6,4) sind unverändert.
- Offen bei Sir: Klangurteil und die fehlenden Leitmotive.

**Sir, 28.12.:** „Musik gefällt mir, die Platzhalterstimmen hätten nicht sein gemusst.“ Damit ist die ElevenLabs-Musik (Runde 10/11) abgenommen, auch ohne die Serien-Leitmotive. Für Prüfvorlagen an Sir künftig keine Platzhalterstimmen mehr. Die Messung Stimme gegen Musik läuft weiter intern.

## Runde 12 (Commit 7af5615, Leitmotive über der KI-Musik), 28.12.2026: NACHARBEIT an den Effekten

- Bild MD5 = v7. −16,1 LUFS, LRA 2,7, TP −2,2 dBTP (nach AAC −2,0). In Ordnung.
- Motive gegen R11, Pegel im Abschnitt: Baum-Flöte +1,5 dB im Median (Spitze +5,4), Antwort +1,6, Wacht +2,4 (Spitze +6,7), Ruf tief +0,1. Die Motive sitzen in ihren Abschnitten und enden vor Donner 1 bzw. gehen in Donner 2 auf. Ob sie musikalisch zur KI-Musik passen, entscheidet Sir.
- **Effekte, Spitze gegen 0,3 s davor (R11 → R12):**

  | Effekt | R11 | R12 |
  |---|---|---|
  | Trommel | 6,5 | 3,6 |
  | Glitzern 1 | 4,2 | **2,1** |
  | Glitzern 2 | 6,4 | 3,9 |
  | Glitzern 3 | 6,4 | 4,3 |
  | Banner 1 | 3,2 | 3,2 |
  | Umhang 2 | 4,8 | 3,7 |
  | Donner 1 | 6,5 | **3,0** |
  | Donner 2 | 13,0 | 12,4 |

  Die Motive füllen die Lücke vor jedem Effekt. Dadurch verliert jeder Treffer etwa 2–3,5 dB Abstand. Donner 1 fällt unter den Stand von R10, den Sir als zu schwach hätte hören sollen. Glitzern 1 geht unter.
- **Stimme gegen Musik** (intern, Sprachband, 0,5-s-Fenster): Median 8,4 dB (R11 etwa 10). In den Fenstern an Satzenden mit Motiv (6,5 s, 19,5 s) nur 2–3 dB. Bei 25,5 s überdeckt der Ruf in Donner 2 das Satzende.

**Auflagen:**
1. Motive vor jedem Effekt 0,25 s absenken (−6 dB, weiche Rampe) bzw. den Ton dort enden lassen, damit Trommel (3,75), Glitzern (9,0/9,5/10,25) und Donner 1 (21,75) wieder in eine Lücke treffen.
2. Wacht-Flöte bei 19,5–19,9 s und Baum-Flöte bei 6,3–6,65 s unter die Satzenden legen (−3 dB) oder kürzen.
3. Den großen Ruf erst nach dem letzten Wort einsetzen lassen (nach 25,6 s).

## Runde 12 nachgearbeitet (Commit 7e9effd): FREIGEGEBEN

- Bild MD5 = v7, −16,2 LUFS, TP −2,2.
- Effekte (Spitze gegen 0,3 s davor), R11 → R12: Trommel 6,5 → 6,6 · Glitzern 4,2/6,4/6,4 → 4,1/6,8/6,7 · Umhang 2 4,8 → 4,4 · Donner 1 6,5 → 6,1 · Donner 2 13,0 → 12,4. **Wieder auf dem Stand von R11.**
- **Korrektur meiner Auflagen 2 und 3:** Ich habe dieselbe Stimmmessung an der R10-Probe ohne Motive wiederholt. Sie ergibt an denselben Stellen dieselben niedrigen Werte (6,5 s: 3,4; 25,5 s: −4,2). Die Fenster liegen an Satzenden und sind nur zum Teil mit Stimme gefüllt; das ist ein Artefakt meiner Methode und kein Motiv-Problem. Die Musikabteilung hatte recht. Mit Motiven bleibt der Abstand je Fenster innerhalb von 0,7 dB zu R10, nur 19,5 s liegt 1,5 dB tiefer. Das ist vertretbar.
- Ob die Motive musikalisch tragen, entscheidet Sir.

**Sir, 28.12.: „Leitmotive übernehmen“.** Gültige Prolog-Musik ist ab jetzt Runde 12 (7e9effd).

## Runde 13 (Commit 5c52be4, Klangräume je Szene), 28.12.2026: FREIGEGEBEN

- Bild MD5 = v7. −16,1 LUFS, LRA 3,6, TP −2,3. In Ordnung.
- Effekte (Spitze gegen 0,3 s davor), R12 → R13: Trommel 6,6 → 7,3 · Glitzern 4,1/6,8/6,7 → 4,3/7,3/7,7 · Umhang 2 4,4 → 4,8 · Donner 1 6,1 → 6,4 · Donner 2 12,4 → 12,6. Die Klangräume verdecken nichts, alle Treffer sind leicht besser.
- Schnitte (0,5 s davor / danach): 6 s −2,8 · 11 s +0,1 · 17 s +0,1 · 22 s +4,9 dB. Der Sprung bei 22 s ist Donner 1 auf dem Schnitt, gewollt und wie in R12.
- Stimme gegen das ganze Bett im Sprachband, je Fenster gegen R12 gemessen: im Median 4,3 dB **besser**, kein Fenster schlechter (mindestens +1,7). Die vertiefte Sprachband-Absenkung wirkt.
- Ob jeder Klangraum zur Szene passt (warm am Baum, hohl im Niemandsland, luftig im Hain, schwer bei der Donnersippe), entscheidet Sir beim Hören.

## Runde 14 (Musik dc3959c) – neue Komposition „vielfältiger“, ElevenLabs-Erzeugung von Sir freigegeben

Eigene Messung (Vorschau ohne Stimmen):
- Videostrom MD5 ee11aee6… = v7 = R13, 27,000 s, 1920×1080/24, AAC 48 kHz Stereo.
- −16,0 LUFS, LRA 5,0 LU (R13 3,6), True Peak −2,0 dBTP, nach AAC 128k −1,5 dBTP. Bestätigt.
- Stimmenfreiheit: Differenz intern − Vorschau steigt nur in den Stimmsekunden (1–2, 7–8, 12, 18, 23–25) auf +3 bis +12 dB; die Vorschau enthält keine Platzhalterstimme.
- Vielfalt je Abschnitt (0–6 / 6–11 / 11–17 / 17–22 / 22–27 s), R13 → R14:
  - Spektralschwerpunkt 7312→7759 · 9459→9419 · 8858→8932 · 8689→8485 · 7538→7755 Hz (kaum verändert),
  - Einsätze/s 7,3→5,5 · 4,0→1,4 · 6,5→5,0 · 3,6→2,6 · 10,6→11,0 (ruhiger, stärker gestaffelt),
  - Stereobreite S/M unverändert (−6,8…−1,5 dB).
  Deckt sich mit der Selbstauskunft der Musikabteilung: Der Unterschied liegt im Puls und in der Dynamik (LRA +1,4 LU), nicht in Klangfarbe oder Breite.
- Treffer: laut vor-den-treffern.txt alle auf oder über R13, nur Banner 3 4,4 → 4,1 dB (−0,3 dB, unter der Hörschwelle). Stimme gegen Bett 10,7–18,6 dB, ausreichend.

Urteil: **technisch freigegeben.** Ob „vielfältiger“ erreicht ist, ist Geschmack – gemessen ist die Abwechslung vor allem rhythmisch. Vorschau an Sir zur Entscheidung R13 oder R14.

**Entscheidung Sir (30.12., an die Kontrolle): Prolog-Musik = Runde 14 (Musik dc3959c).** Folgen: M&E-Stems (Sprecherpaket Teil 6) mit R14-Prolog neu rechnen und erneut prüfen; Gesamtfassung/Bildvorlage mit R14-Prolog. Offen bleibt Sirs Wahl ElevenLabs-Ton (v5) gegen bisherigen Ton für die Blöcke.
