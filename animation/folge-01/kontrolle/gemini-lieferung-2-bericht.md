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
