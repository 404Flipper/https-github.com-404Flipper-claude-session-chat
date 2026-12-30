# Beerenkrieg – Folge 1, Gesamtfassung (v13: Untertitel nach Synchro-Regel, Grundlage Sprecherpaket, Folge 7:18,2)

**v13 (30.12.)** – Untertitel nach Synchro-Regel; Ton neu nach Sirs Entscheidungen vom 30.12.
- **Ton:** Prolog = Musik **Runde 14** (Musikabteilung dc3959c), unverändert, ohne Limiter. Blöcke 1–8 = **ElevenLabs-Ton Fassung 5** (5634a21, auf v12-Zeiten; v13 hat dasselbe Bild), unverändert ab 27,0 s übernommen. Keine Satzlücken. Bild `-c:v copy` aus dem v13-Lauf.
- **Tonspur = M&E-Summe der Musikabteilung** `sprecher/06-me/F01_ME_gesamt.flac` (3e8f4b3, vorher be4a5f8; 24 bit, 438,167 s), 1:1 eingesetzt, damit Bildvorlage, Gesamtfassung und M&E denselben Ton tragen. Gegenprobe zu meiner eigenen Montage: Versatz 0, Korrelation 0,988 (Prolog) / 0,997 (Blöcke).
- **Messung (AAC 320k):** Teil 1 −16,7 LUFS / −2,4 dBTP · Teil 2 −16,0 / −4,6 · 720p −16,3 / −2,4 · M&E-Summe −16,2 / −2,4. Bildvorlage (AAC 192k) −16,4 / −2,3.
- Lösungen der Kontrolle zur Synchro-Regel (be08d92), ohne neues Bild:
  - 007 „Einer musste ja gehen.“ kursiv (Gedanke).
  - „Abmarsch.“ aus 034 nach 033 (Off-Ruf, 00:02:41:12).
  - 056 „Daneben!“ ab 282,35 s (Arm vor dem Mund).
  - „Ich hab dich.“ aus 067 nach 066 (Off, 00:05:37:14).
  - 076 „Das war erst der Anfang!“ ab Bild 9278 (386,583 s), Off über den Schnitt in 077; die 077-Zeile rückt nach (00:06:29:13).
- Fassungen: Prolog v11 (Bild; Ton R14) · B01 v6 · B02 v5 · B03 v6 · B04 v5 · B05 v8 · B06 v9 · B07 v7 · B08 v5.
- Bildzählung wie v12: 10 516 Bilder = 438,17 s; Teil 1 5088, Teil 2 5428, 720p 10 516.
- (Zwischenstand mit Werkstatt-Ton und Prolog R12, 0762862: −16,1 LUFS / −2,2 dBTP; ersetzt.)
- Sprecherpaket: Timecodes `sprecher/F01_timecodes_v12.csv` (Stand v13), Bildvorlage `sprecher/bildvorlage/` (H.264 720p, Timecode, Zeilen-ID, Zeilenbalken, Vorwarnung 2 s; Ausschnitte je Block mit Start-TC im Namen).

## v12

**v12 (28.12.)**
- **Bild-zu-Video:** alle 16 freien Dreier-Clips nach der Freigabeliste der Kontrolle (a382100): 028, 034, 036, 037, 044b, 050a, 053, 056, 059, 059a, 061, 067, 074, 075, 075a, 076. 062 bleibt Werkstatt.
  - 90er-Filter `neunziger_mild` (2a840e3, von Sir abgenommen) einheitlich auf alle Clips, nach dem Umtakten und vor dem Ton. Taktgenaue Variante (`bild-zu-video/stil-90er/neunziger_mild_takttreu.py`): Sie rechnet zusätzlich bei jedem Zeichnungswechsel neu, so bleiben die Dreier-Halten exakt.
  - Die Clips laufen bildgenau, nur mit Untertiteln darüber. Sicherungen der Werkstatt-Fassungen: `eNNN_vor_clip.json`.
  - 034 ist 108 Bilder lang, die Einstellung deshalb 4,5 s statt 5 s.
- **Impact-Frames (Wunsch Sir):** 050 nur Negativ und Weißblitz (Rot entfernt), 055, 062, 075 (1,0 s, Einschlag), 075a (0,5 s, Aufschlag). 055a ohne Impact.
- **Ton:**
  - Prolog = Filmmusik **Runde 12** (Leitmotive, 7e9effd), unverändert, ohne Limiter.
  - Donner in 055a hervorgehoben: Bett und Musik −6 dB unter dem Treffer.
  - Geräusche auf die neuen Clip-Treffer gelegt: 075 Explosion 1,0 s, 075a Explosion 0,1 s und Aufprall 0,5/0,85 s, 061 Wurf 1,75 s.
  - Keine Satzlücken.
- **Fassungen:** Prolog v11 (Ton R12) · B01 v5 · B02 v5 · B03 v5 · B04 v4 · B05 v8 · B06 v8 · B07 v6 · B08 v5.
- **Bildzählung:** Gesamt **10 516 Bilder = 438,17 s**. Teil 1 5088 (0–212 s), Teil 2 5428, 720p 10 516. Alle Blöcke dekodiert = soll.
- **Messung:** Master −16,1 LUFS / −2,2 dBTP. Teil 1 −16,1 / −2,2, Teil 2 −16,3 / −2,9, 720p −16,5 / −2,4 (Spur −0,3 dB).
- Größen: teil1 48.4 MB · teil2 47.9 MB · 720p 48.1 MB.
- Bekannter Bruch, kein Einbaufehler: Brökk trägt den Kessel ab 034 vor dem Bauch, in den Einzelbildern von 038 und 040 noch auf der Schulter.

## v11

**v11 (27.12.)**
- **Anordnung von Sir (27.12.):** Die Bild-zu-Video-Fassungen werden eingebaut.
  - **53:** Pilot v2 (cce9f12), 6,0 s, Länge unverändert.
  - **74:** 82856fb, 4,00 s statt 5.
  - **75a:** 82856fb, 2,67 s statt 3.
  - Alle drei sind von der Kontrolle freigegeben, laufen bildgenau und unverändert (Werkstatt-Option `clip`) und sind in der Gesamtfassung geprüft: Jedes geprüfte Bild entspricht dem Clip-Bild, nicht dem Nachbarbild.
- **Fassungen:** Prolog v11 (Ton Runde 8) · B01 v5 · B02 v5 · B03 v4 · B04 v3 · B05 v7 · B06 v7 · B07 v5 · B08 v5.
- **Neue Bildzählung:** Gesamt **10 528 Bilder = 438,67 s** (vorher 10 560). Teil 1 hat 5088 Bilder (unverändert, 0–212 s), Teil 2 hat **5440**, 720p hat 10 528.
- **Ton:**
  - Keine Satzlücken. Treffer auf Wurf (53: 3,1 s, 74: 1,6 s) und Explosion/Aufprall (75a) liegen auf dem Bild.
  - Untertitel in 74 bleibt 1,8 s stehen.
  - Bett durchgehend über die Schnitte.
- **Messung:**
  - Master −16,0 LUFS / −1,4 dBFS.
  - Teil 1 −16,1 / −1,5 dBTP; Teil 2 −16,3 / −1,8.
  - 720p −16,5 / **−1,3 dBTP**: nur die 720p-Spur um −0,3 dB, wie von der Kontrolle angeregt.
- Größen: Teil 1 48,4 MB, Teil 2 48,0 MB, 720p 48,2 MB.

## v10

**v10 (26.12., abends) – nur Ton**
- **Prolog:** Die freigegebene Filmmusik der Musikabteilung, Runde 8 ohne Satzlücken (c78d8a0, Freigabe 7feebab), ist **unverändert** übernommen. Kein Höhenabsenker, kein Ausgleich, kein Limiter darüber. Die Spur ist genau 27,0 s lang; der Vergleich mit der Musikspur zeigt eine maximale Abweichung von 1,5·10⁻⁵, also identisch. Eine Kopie liegt in `ergebnis/v7-musik-8/`.
- **Blöcke:** wie v9, ohne Satzlücken, lebhafte Musik, 10-dB-Fenster mit Gate (in `block_ton`). Prolog und Blöcke liegen je bei −16 LUFS und werden ohne weitere Bearbeitung aneinandergesetzt.
- **Messung:**
  - Master −16,1 LUFS, LRA 3,3 LU, Peak −1,4 dBFS.
  - Teil 1 −16,1 LUFS / −1,5 dBTP, Teil 2 −16,4 / −2,9.
  - 720p −16,3 / −1,1 dBTP: Die Donnerspitze im Prolog ist nach AAC 128k knapp, aber im Standard (≤ −1).
  - Die Naht bei 27 s verhält sich wie in v9 (Schlag, Ausklang, Einblendung von Block 01), kein neuer Sprung.
- **Bild** bitgleich zu v8/v9: 5088 / 5472 / 10 560 Bilder, 16 gezeichnete Einstellungen. Größen 48,4 / 48,3 / 48,4 MB.

## v9

**v9 (26.12., abends) – nur Ton**
- **Anlass:** Entscheidung von Sir am 26.12. um 20:56 (SERIENREGELN 304250b, Prüfliste cf7af06): In der ganzen Folge werden Musik und Atmo unter Sätzen nicht mehr abgesenkt. Die Regel „Satzlücken bleiben“ vom Morgen ist aufgehoben.
- **Umsetzung:**
  - `ABSENKUNG = 1.0` in `ton.py`, auch die Geräusche werden nicht mehr abgesenkt.
  - Der Prologton kommt wieder aus v9, ohne die zusätzliche Absenkung aus v10; der Höhenabsenker gegen Wind bleibt.
  - Lebhafte Musik, 10-dB-Fenster und Noise-Gate gelten jetzt für die ganze Folge.
- **Messung:**
  - Master −16,0 LUFS / −3,1 dBTP; 720p −16,2 / −2,5.
  - **Teil 1 −16,1 / −2,4, Teil 2 −16,2 / −2,9.** Beide Teile sind jetzt gleich laut (v8: −17,1 / −15,5).
  - Loudness Range 3,4 LU (v8: 11,8). Kurzzeitpegel P5–P95 8,1 dB (v8: 15,8).
  - Pegeländerung je 50 ms im Median 0,23 dB (v8: 0,28), also kein Pumpen.
  - `ton_pruefung.json` zeigt die Satzabsenkung nur noch informativ (Median 0,7 dB).
- **Bild** bitgleich zu v8 (Videospur kopiert): 5088 / 5472 / 10 560 Bilder, 16 gezeichnete Einstellungen.
- Größen 48,4 / 48,3 / 48,4 MB.

## v8

**v8 (26.12.)**
- **Fassungen:** Prolog v11 · B01 v5 · B02 v5 · B03 v4 · B04 v3 · B05 v6 · B06 v7 · B07 v4 · B08 v5.
- **Gezeichnet (Gemini, freigegeben):** 6, 7, 11, 13, 16, 25, 32, 48, 53, 54, 55, 55a, 61, 62, 68, 75a (Zwischenstand).
- 7: Max' Kopf im Profil im Bild (Hinweis der Kontrolle).
- Ton wie v6/v7: Satzlücken nach Sirs Entscheidung, 50 von 51 Gruppen ≥ 6,7 dB, Ausnahme 50,8 s (Titelkarte) akzeptiert. Master −16,1 LUFS / −3,1 dBTP; 720p −16,3 / −2,6; Teil 1 −17,1 / −2,8; Teil 2 −15,5 / −2,0.
- Bildgenau 5088 / 5472 / 10 560. Größen 48,3 / 48,2 / 48,4 MB.

## v7

**v7 (26.12., Zwischenstand)**
- **Fassungen:** Prolog v11 · B01 v4 · B02 v5 · B03 v3 · B04 v3 · B05 v6 · B06 v6 · B07 v3 · B08 v5.
- **Gezeichnet (Gemini, freigegeben):** 7, 11, 13, 16, 48, 53, 54, 55, 55a, 61, 62.
- Ton wie v6 (Satzlücken nach Sirs Entscheidung). 50 von 51 Gruppen liegen ≥ 6,7 dB; die Ausnahme 50,8 s (Titelkarte) ist akzeptiert.
- Master −16,1 LUFS / −3,1 dBTP; 720p −16,3 / −2,6; Teil 1 −17,1 / −2,8; Teil 2 −15,5 / −2,0.
- Bildgenau: 5088 / 5472 / 10 560 Bilder. Bitraten wie v6.
- Größen: 48,3 / 48,2 / 48,4 MB.
- In Arbeit für v8: 6, 25, 32, 68, 75a (Zwischenstand).

## v6

**v6 (26.12.)**
- **Fassungen:** Prolog v11 · B01 v3 · B02 v4 · B03 v3 · B04 v3 · B05 v5 · B06 v5 · B07 v3 · B08 v5.
- **Gezeichnet nach Qualitätsstandard v2** (Gemini, von der Kontrolle freigegeben): 13 (Pip), 53 (Max' Wurf), 54 (Büschel), 55 (Explosion mit Fiederblättern), 55a (Druckwelle). Eingebaut mit der Werkstatt-Option `folge`: X-Sheet, Lichtangleich, Bodenschatten, Parallax.
- **Nebenbewegung nach Standard v2:** Krone und Gras flattern in 1, 2, 3, 49, 55, 61a; Wind an der Silhouette in 10; Staub in 23/24.
- **Kontinuität:** Die Büschel haben keine Zündschnur, sie ist nur als SFX vorhanden (53, 74).
- **Ton nach Sirs Entscheidung vom 26.12. (SERIENREGELN):**
  - Satzlücken 12 dB mit Kosinusrampe, gemessen ≥ 6,7 dB in 50 von 51 Gruppen.
  - Bekannte Ausnahme 50,8 s: Das Vorher-Fenster liegt in der Titelkarte (Orchesterschlag und Stille). Gegen das Bett danach sind es ≈ 12 dB, wie von der Kontrolle bereits akzeptiert.
  - Außerhalb der Sätze lebhafte Musik (112 BPM, Arpeggio, Pauke, Shaker) im 10-dB-Fenster mit Noise-Gate. Fenster und Gate messen ohne die Satzabsenkung.
  - Wind deutlich leiser.
  - Prologton v10.
- **Lautheit:** Master −16,1 LUFS / −3,1 dBTP. 720p −16,3 LUFS / −2,6 dBTP. Teil 1 −17,1 / −2,8, Teil 2 −15,5 / −2,0.
- **Bild:** bildgenau, Teil 1 hat 5088 Bilder, Teil 2 5472, 720p 10 560. Kanten 4-fach (47/86): PSNR 40,0/40,2 dB (1080p), 38,9/39,5 dB (720p).
- **Größen:** Teil 1 48,3 MB, Teil 2 48,2 MB, 720p 48,4 MB.

## Frühere Stände
### Beerenkrieg – Folge 1, Gesamtfassung (v5: Ton gleichmäßig; Bild = v2)

**v5 gegenüber v4, nur Ton, auf Anordnung von Sir:**
- Anordnungen: „Musik noch lebhafter“, „Ton schwankt immer noch extrem, Noise-Gate und Mindestlautstärke, nicht mehr als 10 dB Unterschied“, „Unter den Untertiteln muss es nicht leiser sein“.
- **Keine Satzabsenkung mehr** (`ABSENKUNG = 1.0` in `ton.py`). Der frühere Serienstandard „≥ 6 dB unter jedem Satz“ ist damit aufgehoben. `ton_pruefung.json` zeigt deshalb Werte um 0 dB. Der Prolog-Ton der Gesamtfassung kommt wieder aus v9 statt v10, die v10-Absenkung entfällt also. Der Höhenabsenker gegen Wind bleibt.
- **Mindestlautstärke im 10-dB-Fenster + Noise-Gate** (`ton.gleichmaessig`, auf die ganze Folge angewandt):
  - Die Kurzzeitlautheit (0,4 s) wird in [Median −7,5, Median +2,5] dB gehalten. Leises wird angehoben, Lautes abgesenkt, mit 0,3 s Glättung.
  - Abschnitte mehr als 30 dB unter dem Median (Stille, Titelkarte, Abblende) werden nicht angehoben, sondern vom Gate geschlossen.
- **Musik lebhafter:** 112 BPM (vorher 96), Arpeggio ca. +2,5 dB, Pauke auf jedem Schlag mit Akzent auf der Eins, neu ein leiser Shaker in Sechzehnteln.
- **Messung:**
  - Ganze Folge −16,0 LUFS, Loudness Range **3,4 LU** (v4 ca. 12).
  - Kurzzeitpegel: P5–P95 8,1 dB, P1–P99 10,7 dB. Die äußersten 2 % sind kurze Anschläge innerhalb der 0,4-s-Fenster.
  - Teil 1 −16,0 LUFS / −2,9 dBTP, Teil 2 −16,1 / −2,9. Beide Teile sind jetzt gleich laut, vorher −17,0 / −15,5.
  - 720p −16,1 / −2,5.
- Das Bild ist bitgleich zu v2.

## Stand v4

**v4 gegenüber v3, nur Ton, auf Anordnung von Sir („Wind immer noch viel zu laut“, „Musik ein klein wenig aufregender“):**
- **Wind/Atmo, Blöcke:** Bezugspegel RMS 0,0095 → 0,0024, also −12 dB. Im Höhenband ist der Mix jetzt von der Musik bestimmt, nicht mehr vom Wind.
- **Wind, Prolog:** Für die fertige Mischung gibt es keine Einzelspuren. Deshalb ein Höhenabsenker −9 dB ab 2 kHz, der Prolog-Musik liegt unter 1,1 kHz. Wind-Band gegen Mix: −17,5 → −23,7 dB.
- **Musik:**
  - Streicherteppich zweipolig gefiltert: wärmer, ohne Sägezahn-Summen.
  - Neu: leises gezupftes Arpeggio in Achteln (96 BPM) auf den Akkordtönen.
  - Neu: alle zwei Schläge ein weicher Paukenpuls auf dem Grundton, ca. 3 dB unter dem Teppich.
  - Läuft im globalen Raster durchgehend über die Schnitte, wird unter den Sätzen mit abgesenkt, am Anfang 4 s eingeblendet.
- **Messung:**
  - Teil 1 −17,0 LUFS / −2,6 dBTP, Teil 2 −15,5 / −2,2.
  - 720p −16,3 / −2,0.
  - Absenkung unter allen Sätzen ≥ 6,8 dB.
- Das Bild ist bitgleich zu v2.

## Stand v3

**v3 gegenüber v2 (392f6ac), nur der Ton, auf Anordnung von Sir („Wind viel zu laut, Musik schwankt extrem“):**
- **Musik:** Bisher hatte jede Einstellung einen eigenen Akkord mit 1 s Ein- und 0,8 s Ausblendung, die Musik schwoll also an jedem Schnitt an und ab. Jetzt läuft sie als durchgehendes Bett: Gleiche Akkorde laufen ohne Unterbrechung weiter, Wechsel werden 1,2 s gleichleistend überblendet.
- **Wind/Atmo:** Der Bezugspegel sinkt von RMS 0,022 auf 0,0095, also etwa 7 dB leiser.
- **Satzabsenkung:** weiterhin −12 dB, aber mit weicher Kosinusrampe statt linearer 0,15-s-Rampe.
- **Pegelausgleich:** langsamer Ausgleich über die ganze Strecke (8-s-Fenster, höchstens −6/+4 dB). Er wird am Mix ohne Satzabsenkung gemessen, die Absenkung bleibt also erhalten.
- **Ergebnis:**
  - Teil 1 −16,8 LUFS, Teil 2 −15,8 LUFS (vorher −18,2 / −15,3).
  - 720p −16,3 LUFS, True Peak −1,8 dBTP.
  - Bett zwischen den Sätzen: Schwankung (10–90 %) 5,3 dB statt 7,3 dB.
  - Absenkung unter den Sätzen ≥ 7,0 dB in allen Gruppen.
- Das Bild ist bitgleich zu v2 (Videospur kopiert).
- Die Werkstatt-Änderung liegt in `werkzeuge/zeichenwerkstatt/ton.py` und gilt für alle künftigen Blöcke. Die freigegebenen Einzelblock-Dateien tragen noch den alten Ton.

## Stand v2 (bildgenau)

**v2 gegenüber v1 (1a454f8):** Die Kontrolle hat in v1 einen Bildversatz festgestellt (Bericht 621ed1b, Muss).
- **Bild:** Der concat-Demuxer hatte 3 Bilder eingefügt, weil die Containerdauer des Prologs (26,986 s) länger ist als seine 646 Bilder. Insgesamt lief das Bild 1 Bild hinter dem Ton, und Teil 2 begann mit einem Blitzbild aus Einst. 43. Jetzt wird jede Fassung mit genau ihrer Bildzahl dekodiert und als Rohbild-Strom ohne Zeitstempel in einen Encoder geschrieben. Der Prolog wird in der Abblende um 2 geklonte Endbilder auf 648 = 27,0 s ergänzt, seine Bildindizes bleiben gleich.
- **Ton:** Die AAC-Spur des Prologs ist nur 26,987 s lang. Sie wird jetzt auf 27,000 s aufgefüllt, so beginnt der Blockton exakt bei 27,0 s. Vorher lag er 13 ms zu früh.
- **Prüfung:**
  - Bildzahlen: Teil 1 hat **5088** (0–5087), Teil 2 **5472**, die 720p-Fassung **10 560**.
  - Teil 2 Bild 0 gegen Block 05 Bild 0: PSNR 46,8 dB. Gegen das letzte Bild von Block 04: 11,7 dB, kein Blitzbild mehr.
  - Teil 1 Bild 300 gegen Prolog Bild 300: 41,5 dB, gegen Bild 299 nur 22,5 dB, also deckungsgleich.
  - Stichproben in Teil 2 (Bild 300, 1000, 1600) jeweils deckungsgleich mit Block 05.
  - **Sync an der Explosion in 55:** Bild − Ton = −2 ms in Teil 2 und in 720p, in der Blockdatei −1 ms. Gemessen wurden der Helligkeitssprung und der Hüllkurvenanstieg in 1-ms-Schritten.
- Bitraten, Auflösungen und Dateigrößen sind wie in v1.

Länge **7:20 min (440,0 s)**, 24 fps. Keine Sprachausgabe; enthalten sind Untertitel, Atmo, Geräusche und Musik.

## Dateien
| Datei | Inhalt | Auflösung | Länge | Video | Audio | Größe |
|---|---|---|---|---|---|---|
| `folge-01-gesamt_teil1.mp4` | **Hauptfassung Teil 1:** Prolog – Block 04 (Einst. 1–43) | 1920×1080 | 0:00–3:32 (212,0 s) | H.264 2-Pass, 1650 kbit/s | AAC 160 kbit/s | 48,1 MB |
| `folge-01-gesamt_teil2.mp4` | **Hauptfassung Teil 2:** Block 05 – 08 (Einst. 44–86) | 1920×1080 | 3:32–7:20 (228,0 s) | H.264 2-Pass, 1520 kbit/s | AAC 160 kbit/s | 48,1 MB |
| `folge-01-gesamt_720p.mp4` | Ansichtskopie, durchgehend | 1280×720 | 7:20 | H.264 2-Pass, 740 kbit/s | AAC 128 kbit/s | 48,0 MB |

Die frühere Einzeldatei `beerenkrieg-f01-gesamt.mp4` (1080p mit 760 kbit/s) ist **ersetzt und entfernt**. Für Tuschekanten war die Bitrate zu knapp.

Der Schnitt zwischen Teil 1 und Teil 2 liegt genau auf dem Ende von Block 04. Beide Teile stammen aus derselben durchgehenden Tonspur. An der Teilgrenze gibt es daher weder einen Pegelsprung noch eine Blende.

## Ton (gemessen über die ganze Folge)
- Master-Tonspur: **−16,1 LUFS**, True Peak −3,0 dBTP.
- Encodierte durchgehende Fassung (720p, AAC): **−16,5 LUFS**, True Peak **−1,2 dBTP**. Beides im Standard (−16 ± 1, ≤ −1).
- Teil 1 und Teil 2 tragen dieselbe Tonspur, geschnitten bei 212,0 s. Einzeln gemessen liegen sie bei −18,2 bzw. −15,3 LUFS (True Peak −1,7 / −1,3 dBTP): Der erste Teil ist ruhiger, der zweite enthält den Kampf. Der Standard gilt laut Anordnung für die ganze Folge.
- Die Absenkung unter den Sätzen beträgt in allen 51 Satzgruppen mindestens **8,3 dB**, auch im Prolog. Werte je Satz: `ton_pruefung.json`.

## Kantenprüfung (4-fach)
In `kantenpruefung/` liegt je ein Bild für 47 und 86, jeweils der Bildausschnitt mit der größten Kantendichte (86: Auge in Nahaufnahme). Jedes Bild zeigt drei Streifen untereinander:
1. Master, crf 16
2. 1080p-Teil
3. 720p-Fassung (Ausschnitt entsprechend)

Ergebnis: In keiner Fassung gibt es Blockartefakte, Ringing oder ausgefranste Tuschelinien. Die Irisstriche in 86 bleiben auch in 720p getrennt. Die Abweichung zum Master liegt bei PSNR 40,0/40,3 dB (1080p) und 39,0/39,5 dB (720p, gegen die 720p-Skalierung des Masters).

## Verwendete Fassungen
| Teil | Fassung | Stand |
|---|---|---|
| Prolog (Einst. 1–5) | `ergebnis/v10` | freigegeben. Bild = v9; Ton neu, Musik unter den Sätzen ≥ 9 dB geduckt |
| Block 01 (6–10) | `ergebnis/block-01/v2` | freigegeben |
| Block 02 (11–22) | `ergebnis/block-02/v3` | freigegeben |
| Block 03 (23–33, 27a) | `ergebnis/block-03/v2` | freigegeben. Die neue Plan-Krone ist KANN und noch nicht eingebaut. |
| Block 04 (34–43) | `ergebnis/block-04/v3` | freigegeben |
| Block 05 (44–55a) | `ergebnis/block-05/v3` | freigegeben |
| Block 06 (56–68) | `ergebnis/block-06/v4` | freigegeben. Asset N eingebaut, Einst. 59 ist kein Platzhalter mehr. |
| Block 07 (69–79) | `ergebnis/block-07/v2` | freigegeben |
| Block 08 (80–86) | `ergebnis/block-08/v5` | freigegeben |

## Aufbau
Skript: `szenen/gesamt_zusammensetzen.py`.
- Die Blöcke 01–08 werden für die Gesamtfassung in einem Durchgang neu gemischt, mit denselben Szenen, Atmos, Geräuschen, Akkorden und Regeln. An den Blockgrenzen gibt es deshalb keine Blenden.
- Der Prologton v10 schließt nahtlos an.
- Danach wird linear auf −16 LUFS normiert, mit Limiter.
- Das Bild wird zuerst bildgenau als Zwischenmaster mit crf 16 zusammengesetzt (Rohbild-Strom mit exakten Bildzahlen). Dann wird jede Fassung im 2-Pass-Verfahren encodiert. Die Teile werden über die Bildnummer geschnitten (`trim=start_frame=5088`), nicht über die Zeit.

## Offen
- KANN: Block 03 mit der neuen Plan-Krone, nach Rücksprache.
- GEMINI-Kandidaten: siehe `ergebnis/GEMINI-NACHARBEIT.md`.
