# Abnahme Teil 1 (Dialogbuch) und Teil 3 (Aussprache-Glossar) – ElevenLabs 20a5e05

Eigenständig nachgerechnet gegen `kontrolle/sprecherpaket/referenz-untertitel-v12.csv` (aus den Block-`zeiten.json` von v12).

| Punkt | Prüfung | Ergebnis |
|---|---|---|
| D1 | 66/66 Zeilen, Text wortgleich | ok, 0 Abweichungen |
| D2 | Ein/Aus ±2 Bilder, TC = Sekunden | ok, 0 Abweichungen (Prolog-Aus ohne Referenz, plausibel) |
| D3 | IDs eindeutig, Schema | ok |
| D4 | Figur je Zeile | ok; Max 24, Cali 16, Fenja 8, Pip 6, Brökk 5, Toni 4, Grimm 2, Selin 1 |
| D5 | Off der Referenz ↔ Modus Off/Gedanke/Erzähler | ok |
| D6 | Silben/s ≤ 6, Sprechlänge ≤ Fenster | ok, Maximum 4,2 (P00-005), keine Zeile länger als ihr Fenster |
| G1 | Alle Eigennamen im Glossar | ok; übrige Wörter sind Allgemeinwortschatz |
| G2 | Offene Ausspracheentscheidungen markiert | ok: Cali (KAA-li / Callie), Selin (stimmhaftes / scharfes S) → Sir über Koordination |
| X1 | Keine personenbezogenen Daten | ok; Probestimmen nur als „Piper-Frauen-/Männerstimme“ beschrieben, keine Modell- oder Sprechernamen |

## Abgleich mit der Mundliste (be08d92)

| Zeile | Einst. | Dialogbuch jetzt | Soll nach Mundliste |
|---|---|---|---|
| B06-004 | 059 | Max · Gedanke | Gedanke/Off – **ok** |
| B07-004 | 074 | Max · Gedanke | Gedanke, Mund bleibt zu – **ok** |
| B01-002 | 007 | Max · Bild · P | Gedanke (oder auf 008) – **nachziehen** |
| B04-001 | 034 | Brökk · Bild · P | Off-Ruf am Ende 033 – **nachziehen** (ein_tc ändert sich) |
| B06-001 | 056 | Fenja · Bild · P | Bild, Einsatz ≥ 282,3 s – **nachziehen** (ein_tc +0,4 s) |
| B06-010 | 067 | Grimm · Bild · P | Off am Ende 066 – **nachziehen**, sonst Sir |
| B07-005 | 076 | Max · Bild · P | Off ab ≈ 386,3 s über den Schnitt in 077 – **nachziehen** (ein_tc, ggf. Nachbarzeile in 077) |

Bildlage „P“ darf nach Umsetzung bei keiner Zeile mehr stehen.

## Urteil
Teil 1 und Teil 3 **inhaltlich freigegeben**. Endabnahme Teil 1 nach Einarbeitung der fünf Mundlisten-Änderungen. Die geänderten Zeitcodes prüfe ich erneut auf ±2 Bilder gegen den neuen Schnitt.
STIMMCHARAKTER-probestimmen.md (Beitrag zu Teil 2) gesichtet: sachlich, keine Freigabe für Stimmerzeugung unterstellt, Platzhalter bleiben intern – passt.

## Nachtrag: Dialogbuch 181bc2c gegen Studio-Mundliste fa6459f

- Referenz für die sechs verschobenen Zeilen auf fa6459f nachgezogen (B01-002, B04-001, B06-001, B06-010, B07-005, B07-006).
- 66/66 Zeilen: Ein/Aus gegen fa6459f 0 Abweichungen (±2 Bilder), TC = Sekunden, Text und Figur unverändert, keine Zeile länger als ihr Fenster, keine Überlappung.
- Modus: Bild 39, Gedanke 14, Off 8, Erzähler 5. Bildlage: O 43, F 12, P 11 (alle 11 als konform bestätigt).
- Hinweis (kein Fehler): B06-001 Fenja steht als „Off“, ist aber im Bild mit verdecktem Mund. Für die Sprecherin in der Regie „im Bild, Mund verdeckt – frei sprechen“ vermerken, damit sie nicht wie aus der Ferne ruft.

Urteil: **Teil 1 vorläufig endabgenommen.** Bestätigung der Zeitcodes am Bild folgt mit v13.

## Nachtrag 2: Dialogbuch ae9a754 (Mund-Entscheidung Sir)
- Gegen 4711472 nur geändert: Bildlage B02-009, B06-004, B07-004 P → O (Modus Off/Gedanke/Gedanke unverändert). TC aller 66 Zeilen = Studio-Mundliste 8439906; Bildlage P = genau die 8 P-Zeilen des Studios.
- Grundregel Z. 8 entspricht Teil 7 (3cedef1).
- Eine Restkorrektur: Z. 31 „Max spricht nur von hinten, hinter dem Schild oder klein im Hintergrund“ – ergänzen „bis zur Endfassung; danach darf Max im Bild mit bewegtem Mund sprechen (Entscheidung Sir 30.12., bba78d4)“.
Urteil: **Teil 1 abgenommen** (nach der Ein-Satz-Ergänzung, keine erneute Prüfung nötig außer Sichtkontrolle). Bildbestätigung der Zeitcodes an v13 bleibt offen.

## Nachtrag 3: Endabnahme Teil 1 (ElevenLabs 40c39eb) und Teil 5 Mundliste (Studio 8439906)
- 40c39eb: Z. 31 um „bis zur Endfassung; danach darf Max im Bild mit bewegtem Mund sprechen“ ergänzt. **Teil 1 endabgenommen.**
- Sammelbranch 2f05c10: CSV, Mundliste (= 8439906) und Teil 7 (= Musik 3cedef1) aktuell; **DIALOGBUCH-F01.md noch auf ae9a754** – auf 40c39eb heben.
- **Teil 5, Mundliste: endabgenommen** (P 8 / F 12 / O 46, deckungsgleich mit dem Dialogbuch). Teil 5, Bildvorlage v13: noch nicht geliefert; Prüfung (Zeitcodes ±2 Bilder, Zeilenbalken, Vorwarnung, Block-Ausschnitte mit Start-TC im Namen) folgt bei Lieferung.
