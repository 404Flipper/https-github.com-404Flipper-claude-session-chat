# Sprecherpaket Folge 1 · Teil 7: Technische Vorgaben für die Sprachaufnahme

Entwurf der Musikabteilung (30.12.2026), zur Abstimmung mit dem Studio. Gilt für alle Sprecherinnen und Sprecher von Folge 1.

## 1. Dateiformat
- **WAV, 48 kHz, 24 bit, mono.** Eine Datei je Zeile und Take. Gerne Broadcast-WAV mit Timecode, das ist aber keine Pflicht.
- **Trocken:** keine Kompression, kein Begrenzer, kein EQ, keine Entrauschung, kein Hall. Ein Hochpass gegen Trittschall (≤ 80 Hz) ist erlaubt.
- Am Anfang und Ende jeder Datei **0,5–1 s Ruhe**, keine Blenden, nichts abgeschnitten.

## 2. Dateinamen
`F01_<Figur>_<ZeilenID>_T<Take>.wav`
- `<Figur>`: Großbuchstaben, nur A–Z, ohne Umlaute und Leerzeichen: `CALI`, `MAX`, `BROEKK`, `GRIMM`, `SELIN`, `FENJA`, `PIP`, `TONI`. Weitere nach den Rollenprofilen (Teil 2).
- `<ZeilenID>`: genau wie im Dialogbuch (Teil 1), z. B. `B03-012`.
- `<Take>`: zweistellig, `T01`, `T02`, … Ein verworfener Take wird nicht gelöscht, nur in der Takeliste (Teil 4) nicht angekreuzt.
- Beispiel: `F01_CALI_B03-012_T02.wav`
- **Wildtracks:** `F01_<Figur>_WILD-<Art>_T<Take>.wav` mit `<Art>` = `ANSTRENGUNG`, `LACHEN`, `SCHREI`, `ATMEN`, `KAMPF`, `UEBERRASCHUNG`, `SCHMERZ`.
  Je Art mindestens drei unterschiedliche Takes, auch kurz und leise.
- **Raumton:** je Sitzung und Raum 30 s Stille bei offenem Mikrofon in Sprechposition: `F01_RAUMTON_<Sitzung>_T01.wav`. Als `<Sitzung>` eine laufende Nummer,
  kein Name und kein Datum mit Personenbezug.

## 3. Pegel
- **Spitzen −10 … −6 dBFS**, Mittel (RMS) der Sprache etwa **−24 … −18 dBFS**. Niemals 0 dBFS, kein Clipping.
- **Schreie und Wildtracks:** Abstand zum Mikrofon vergrößern statt die Vorverstärkung zu senken; Spitzen ≤ −3 dBFS.
- **Rauschboden ≤ −60 dBFS**, keine Lüftung, kein Brummen, keine Computergeräusche hörbar.
- Die Vorverstärkung bleibt für eine Figur über die ganze Sitzung gleich, damit die Takes zueinander passen.

## 4. Raum und Mikrofon
- Trockener Raum (Nachhallzeit ≤ 0,3 s), keine hörbaren Reflexionen.
- Großmembran-Kondensator- oder Sprechermikrofon, Niere, **15–25 cm** Abstand, Poppschutz, leicht seitlich besprechen.
- Gleiches Mikrofon, gleicher Abstand und gleicher Raum für eine Figur in allen Sitzungen.
- **Off-Stimmen** (Erzählung, Gedanken) etwas näher und intimer (≈ 15 cm); **Bildstimmen** (Mund sichtbar) natürlich (≈ 25 cm). Welche Zeile was ist, steht im Dialogbuch (on/off).

## 5. Atmer, Geräusche, Synchronität
- **Atmer bleiben drin.** Nicht wegdrücken und nicht schneiden. Sie werden in der Mischung gesetzt.
- Mundgeräusche, Schmatzen oder Kleidungsrascheln möglichst vermeiden, bei Bedarf den Take wiederholen.
- Zwischen zwei Takes mindestens 2 s Ruhe.
- **Lippensynchrone Zeilen** (Mund sichtbar, siehe Teil 5) zur Bildvorlage mit eingebranntem Timecode sprechen; Länge möglichst ±0,2 s am Untertitel.
  Off-Zeilen dürfen freier im Timing sein. Satzanfang und -ende dürfen das Bild aber nicht über einen Schnitt hinaus überziehen.

## 6. Abhören
- Geschlossene Kopfhörer. Die M&E-Gesamtmischung (`06-me/F01_ME_gesamt.flac`) läuft zur Orientierung etwa 10 dB leiser als die eigene Stimme. Sie darf nicht ins Mikrofon übersprechen.
- Kein Klick und kein Vorzähler auf der Aufnahmespur.

## 7. Lieferung
- Ordner je Figur: `F01_<Figur>/`, darin alle Takes, Wildtracks und der Raumton der Sitzung.
- Dazu die angekreuzte Takeliste (Teil 4) als CSV.
- **Keine persönlichen Daten** von Sprecherinnen und Sprechern in Dateinamen, Metadaten oder Ordnernamen. Namen stehen nur im Vertrag, nicht im Projekt.

## 8. Weiterverarbeitung (Hinweis für die Mischung, nicht für das Aufnahmestudio)
Zielwerte und die Hausregel „Stimme ≥ 10 dB über dem Bett im Sprachband“ stehen in `06-me/LIESMICH.md`.
