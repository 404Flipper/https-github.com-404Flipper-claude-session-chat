# Gemini-Lieferung 2: Prüfung nach Standard v2

Geprüft: Commit 49b14c9 (`claude/charming-darwin-3h2ryu`), 9 Einstellungen. Das ist die erste Lieferung, die der Zweitprüfer gegen Z. 0 der jeweiligen Folge abgeglichen hat. Verfahren wie bei Lieferung 1; Tafeln mit Sheet in `gemini-lief2/`.

Bei allen Folgen: lila 0–2, Fußpunkte stabil, Farbe ΔE ≤ 5 gegen Z. 0.

| Einst. | Befund | Urteil |
|---|---|---|
| 6 neu | Calis Hand im grünen Hain, Hautton jetzt konstant, Beere orange | **FREIGEGEBEN** |
| 68 neu | Die Hintergrundfigur ist in allen 14 Zeichnungen da; 5 Büschel | **FREIGEGEBEN** |
| 25 neu | Max beugt sich von hinten zu Selin und flüstert (Hand am Mund), Selin im Profil mit lila Haut und weißem Haar, sheet-treu. Am Gürtel sind 4–5 Büschel sichtbar, der Rest wird in der Dreiviertelansicht verdeckt: plausibel. | **FREIGEGEBEN** |
| 8 neu | **Z. 2–4 sind weiter näher gezoomt** als Z. 0/1 und 5–15 (Kopf füllt das Bild, Mütze angeschnitten) | **Muss** (G3) |
| 15 neu | **Weiter 5 Büschel** (links halb, 3 Mitte, rechts halb), nicht 6 (`chk.png`) | **Muss** |
| 83 neu | **Weiter Kopf im Profil mit Auge, Kriegsbemalung und Hauer**, schon ab Z. 0 (`chk.png`). Max spricht dabei im Bild. Vorabregel: von hinten, keine Kopfdrehung bis zum Gesicht. | **Muss** |
| 32 neu | Cali in Dreiviertel-Rückansicht, sheet-treu. Aber: **Eine Beere schwebt in Z. 6, 14 und 16 frei neben der Hand** und fehlt in den übrigen Zeichnungen, ein Aufblitzen (`chk2.png`). Laut Plan wird in 32 nicht geworfen. | **Muss** |
| 70 neu | **Max von vorn mit Gesicht** (Arme offen, Büschel 4 + 1, richtig). Regel 70: Max nicht von vorn mit Gesicht, der Satz ist Off; erlaubt sind nur Rückansicht oder nah ohne Mund. | **Muss** |
| 75a neu | Gute Bewegung: gehoben, rollt, kommt auf ein Knie. Aber: **In Z. 3 und Z. 5 ist die Kapuze unten und die Mütze weg** (schwarzes Haar offen), in Z. 4 und ab Z. 6 wieder auf. Die Kapuze springt. | **Muss** |

## Zusammenfassung

- **Freigegeben (3):** 6, 25, 68.
- **Nicht freigegeben (6):** 8, 15, 32, 70, 75a, 83.

Hinweis an den Zweitprüfer: Die Punkte 15, 83 und 8 waren als Vorgabe ausdrücklich gesetzt und sind trotzdem durchgegangen. Ich empfehle für diese Punkte eine **automatische Prüfung**:
- Büschel zählen über die Gürtelmaske,
- Gesichtserkennung bzw. Augenfarbe im Kopfbereich bei „von hinten“,
- Kopfhöhe in Pixeln gegen Z. 0.

Gemini prüft sich bei solchen Regeln offenbar nicht zuverlässig selbst.

## Nachprüfung 32 und 75a (Commit a050576, Nachbarzeichnungen statt neuer Zeichnungen)

| Einst. | Befund | Urteil |
|---|---|---|
| 32 | Die schwebende Beere ist weg. Aber: Z. 13–16 sind jetzt **bitgleich** (MD5), und laut X-Sheet stehen sie 10 + 10 + 10 + 9 = **39 Bilder = 1,63 s** ohne jede Änderung. Das ist ein Standbild über 1,5 s ohne Nebenbewegung (Standard v2: Muss). | **Muss** |
| 75a | Kapuze und Mütze bleiben jetzt durchgehend. Aber: Mit Z. 2 für Z. 3 ist **das Abrollen weg**. Die Folge lautet jetzt Flug (Z. 0/1) → **aufrecht stehend** (Z. 2/3, 7 Bilder) → kniend (Z. 4/5) → kniend. Cali steht mitten in der Druckwelle kurz aufrecht, Aufprall und Abrollen fehlen als Schlüsselposen (`v2_e075a_z0-7.png`). | **Muss** |

Vorschläge ohne Guthaben:
- **32:** Den Halt von Z. 13 durch eine Atem- bzw. Blinzelabwechslung mit Z. 11 oder 12 unterbrechen (z. B. 13 · 12 · 13 · 12 je 8–10 Bilder), oder den Halt auf ≤ 1,5 s kürzen und die Zeit an Z. 7–12 geben.
- **75a:** Z. 2/3 (stehend) ganz streichen. Flug Z. 0/1 → Smear-Bild (Z. 1, in Bewegungsrichtung gestreckt, 2 Bilder) → kniend Z. 4. Das Abrollen fehlt dann zwar, aber es gibt keine falsche Pose. Das Abrollen selbst kommt mit der nächsten Zeichnungsrunde.

## Nachprüfung 2: 32 und 75a (Commit 0ad56cd, nur X-Sheets)

| Einst. | X-Sheet | Befund | Urteil |
|---|---|---|---|
| 32 | 96 Bilder; am Ende 13 · 12 · 13 · 12 (10/9/10/10) | Z. 12 und 13 sind verschiedene Zeichnungen (Atem- bzw. Blinzelwechsel). Längster Halt einer Zeichnung: 10 Bilder. Z. 5 = Z. 6 bitgleich, damit 13 Bilder (0,54 s). Kein Standbild über 1,5 s, keine schwebende Beere. | **FREIGEGEBEN** |
| 75a | 72 Bilder; 0 (4) → 1 (2) → 4 (13) → 5 (4) … | Kapuze durchgehend, keine falsche Stehpose. Z. 4 = Z. 5 bitgleich, also 17 Bilder (0,71 s) Halt, zulässig. Aber: Vom Flug geht es in 2 Bildern direkt ins Knien. **Aufprall und Abrollen fehlen** als Schlüsselposen (Plan 75a: „rollt ab und kommt auf einem Knie hoch“). | **Zwischenstand akzeptiert, nicht endgültig freigegeben.** Besser als die Werkstatt-Fassung und ohne Fehler im Bild, aber nach Standard v2 unvollständig. Neu zu zeichnen: Aufprall und Abrollen (2–3 Zeichnungen). |
