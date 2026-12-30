# Sprecherpaket Folge 1 · Teil 7: Technische Vorgaben für die Sprachaufnahme

Gemeinsame Fassung von Musikabteilung und Studio (30.12.2026), zusammengeführt aus dem Entwurf der Musikabteilung (c0cd3f6) und dem Studio-Vorschlag
(`TECHNIK-vorschlag-studio.md`, 0e485d1). Grundlage ist die Gesamtfassung v12 (5b67c0f), Zeilen-Timecodes nach `F01_timecodes_v12.csv` in 35924fd (claude/beerenkrieg-studio). Studio-Korrekturen vom 30.12. eingearbeitet (Timing statt Lippensynchronität, Mundanimation für Kategorie P in der Endfassung, Schnitt-Ausnahme, Dialogpegel). **Vom Studio und der Musikabteilung gemeinsam festgelegt (30.12.).**

## 1. Bild und Zeit
- Bildrate **24 fps**, Timecode ab **00:00:00:00** (Bild 0 = erstes Bild des Prologs), nicht drop-frame.
- Länge Folge 1: **10 516 Bilder = 438,167 s** (00:07:18:04). M&E-Stems (`06-me/`) haben dieselbe Länge und denselben Nullpunkt.
- Bildvorlage (Studio): `F01_bildvorlage_v12_720p.mp4` mit eingebranntem Timecode, Zeilen-ID, Fortschrittsbalken der Zeile und Vorwarnung zwei Sekunden vorher;
  je Block ein Ausschnitt, dessen Dateiname den Start-Timecode trägt. Zeilen-Timecodes: `F01_timecodes_v12.csv` (Stand 35924fd; seit v12 verschoben: B01-002, B04-001, B06-001, B06-010, B07-005, B07-006). Am Ton ändert sich dadurch nichts, die M&E-Stems passen unverändert.

## 2. Dateiformat
- **WAV, 48 kHz / 24 bit, mono**, trocken: kein Hall, keine Kompression, kein Begrenzer, kein EQ, keine Entrauschung. Ein Hochpass gegen Trittschall (≤ 80 Hz) ist erlaubt.
- Je Datei eine Zeile und ein Take. **0,5 s Vorlauf und 0,5 s Nachlauf** Stille, keine Blenden, nichts abgeschnitten.

## 3. Dateinamen
- `F01_<Figur>_<ZeilenID>_T<Take>.wav`, z. B. `F01_FENJA_B03-004_T02.wav`.
  - `<Figur>` in Großbuchstaben A–Z, ohne Umlaute und Leerzeichen: `CALI`, `MAX`, `BROEKK`, `GRIMM`, `SELIN`, `FENJA`, `PIP`, `TONI` (vom Studio bestätigt). Weitere nach den Rollenprofilen (Teil 2).
  - `<ZeilenID>` genau wie im Dialogbuch (Teil 1).
  - `<Take>` zweistellig: `T01`, `T02`, … Verworfene Takes nicht löschen, nur in der Takeliste (Teil 4) nicht ankreuzen.
- **Wildtracks:** `F01_<Figur>_WILD_<ART>_T<Take>.wav` (Unterstrich, Art in Großbuchstaben). Verbindliche Arten, für jede Figur:
  `ATMEN` (Atmer, auch nach Laufen), `ANSTRENGUNG` (Werfen, Heben, Laufen), `LACHEN`, `TREFFER` (Treffer-Reaktion, Aufprall).
  Zusätzlich nach Rolle: `SCHRECKEN`, `SCHREI`, `WEINEN` (Toni). Je Art mindestens drei unterschiedliche Takes, auch kurz und leise. Beispiel: `F01_TONI_WILD_WEINEN_T03.wav`.
  Die Takelisten (Teil 4) übernehmen diese Arten und diese Schreibweise.
- **Raumton:** je Sitzung und Raum 30 s Stille bei offenem Mikrofon in Sprechposition: `F01_RAUMTON_S<Nr>_T01.wav` mit laufender Sitzungsnummer.
  In der Takeliste (Teil 4) steht er als **letzte Position jeder Sitzung**.

## 4. Pegel
- Spitze etwa **−12 dBFS**, laute Rufe und Schreie nicht über **−6 dBFS**. Bei Rufen den Abstand zum Mikrofon vergrößern, statt leiser zu sprechen.
- Grundrauschen **unter −60 dBFS**: keine Lüftung, kein Brummen, keine Rechnergeräusche hörbar.
- Die Vorverstärkung bleibt für eine Figur über die ganze Sitzung gleich, damit die Takes zueinander passen.

## 5. Raum und Mikrofon
- Trockener Raum (Nachhallzeit ≤ 0,3 s), keine hörbaren Reflexionen.
- Großmembran-Kondensator- oder Sprechermikrofon, Niere, Poppschutz, leicht seitlich besprechen.
- Abstand nach **Modus laut Dialogbuch** (Spalte `modus`): **Bild** (Figur im Bild, Mund verdeckt, im Profil oder abgewandt) und **Off** (Figur in der Szene, außerhalb des Bildes) **≈ 25 cm**, natürlich;
  **Gedanke** und **Erzähler** (kursiv) **≈ 15 cm**, etwas intimer.
  Gleiches Mikrofon, gleicher Abstand je Zeilenart und gleicher Raum für eine Figur in allen Sitzungen.

## 6. Atmer, Geräusche, Anlegen im Bild
- **Atmer bleiben drin**, das Studio schneidet. Mundgeräusche und Kleidungsrascheln vermeiden, bei Bedarf den Take wiederholen. Zwischen zwei Takes mindestens 2 s Ruhe.
- **Alle Zeilen nach Timing.** Jede Zeile wird im Timing-Fenster gesprochen: Zeilenbalken der Bildvorlage; Ein-Timecode der Zeile = Sollbeginn des ersten Lauts; **nie länger** als der Untertitel.
- **Die Münder sind in der Bildvorlage geschlossen. In der Endfassung werden sie nach den Aufnahmen animiert** (Entscheidung Sir, 30.12.; PRODUKTIONSPLAN/SERIENREGELN 991e2bd).
  Deshalb **Bild-Zeilen eng am Untertitel (±0,2 s) und deutlich artikuliert**, besonders die 8 Zeilen der Kategorie P mit Modus Bild (Teil 5; die übrigen drei P-Zeilen sind Gedanke oder Off und bekommen keine Mundanimation); **Off, Gedanke und Erzähler bleiben frei im Fenster.**
  Eine eigene Lippensynchron-Aufnahme ist nicht nötig, die Animation folgt dem gewählten Take.
- Eine Zeile läuft nicht über einen Schnitt, **außer** sie ist im Dialogbuch über zwei Einstellungen angelegt (z. B. B07-005 „Das war erst der Anfang!“, Einstellung „076+077“).
- Abhören über geschlossene Kopfhörer: Die M&E-Gesamtmischung (`06-me/F01_ME_gesamt.flac`) läuft zur Orientierung etwa 10 dB leiser als die eigene Stimme und darf nicht ins Mikrofon übersprechen.

## 7. Endmischung (Studio), Pegelvorgabe
- Gesamtmischung **−16 LUFS ± 1**, True Peak **≤ −1 dBTP**, keine Satzlücken in Musik und Atmo (Entscheidung Sir 26.12.).
- **Sprache etwa 4–5 LU über der M&E** (Sprache allein gemessen, Gate nach EBU R128), Hausregel: Die Stimme liegt in jedem Satz im Sprachband 300–3400 Hz
  **mindestens 10 dB über dem ganzen Bett** (Musik + Atmo + Effekte).
  - Gemessen an der Prolog-Probe mit Platzhalterstimmen, die diese Regel erfüllt (10,7–18,6 dB): Sprache −13,5 LUFS, Bett −18,4 LUFS, Summe −15,3 LUFS.
  - **Korrektur:** Ein Dialogpegel von −23 bis −20 LUFS (Studio-Vorschlag) bzw. −17 bis −18 LUFS (erster Entwurf der Musikabteilung) liegt bei einer M&E von
    −16 LUFS unter oder auf Höhe des Betts. Die Sprache wäre dann nicht mehr verständlich.
- Vorgehen: Die M&E bleibt wie geliefert. Der Abstand von ≥ 10 dB im Sprachband wird **über den Pegel der Stimme** hergestellt, nicht durch Absenken von Musik
  oder Atmo unter den Sätzen (Entscheidung Sir 26.12.: keine Satzlücken). Danach die Summe gemeinsam auf −16 LUFS ±1 bringen.
  Reicht der Abstand nicht, wird **zuerst die Stimme angehoben** (innerhalb TP ≤ −1 dBTP). Eine feste Sprachband-Korrektur der Musik ist nur erlaubt,
  wenn sie **für den ganzen Block gleich bleibt** (wie im Prolog), nicht nur unter einzelnen Sätzen. Sonst entscheidet Sir.

## 8. Lieferung
- Ordner je Figur: `F01_<FIGUR>/`, darin alle Takes, Wildtracks und der Raumton der Sitzung; dazu die angekreuzte **Takeliste als CSV** aus Teil 4 (`F01_takeliste_<FIGUR>.csv`, gewählten Take in der Spalte `gewaehlt` eintragen). Die Markdown-Liste `F01_takeliste_<FIGUR>.md` ist nur die Lesefassung.
- **Keine persönlichen Daten** von Sprecherinnen und Sprechern in Dateinamen, Metadaten oder Ordnernamen.
