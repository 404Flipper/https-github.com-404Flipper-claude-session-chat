# Asset-Abnahme B2 v2 – Selins Augen nah (86)

Geprüft: `selin_augen_nah_v9.png` (1988×1120, Commit 364ad6f) und die Tafel mit dem Sheet. Bilder: `B2v2_halb.png`, `B2v2_auge_4fach.png`, `B2v2_haut_4fach.png`.

| Punkt | Ergebnis |
|---|---|
| Stil zu 85 / Sheet | **Linienführung jetzt richtig**: kantige Brauen, Lidlinien, Strähnen, Nasenpartie aus dem Sheet |
| Irisrand 4-fach | glatt, ohne Treppen |
| Schal | unten bei ca. 17 %, dunkel, deckt den Mund. OK |
| **Haut und Linien** | **Posterisierung stört** |

Die Haut ist kein gemalter Sheet-Look, sondern zerfällt in **unregelmäßige Inseln** in 3–4 Lila-Tönen mit harten Rändern (in der Vergrößerung wie Wasserflecken). Um die Tuschelinien und Augen liegen **graue Krümel und Ringe**, das sind JPEG- bzw. Rauschreste aus dem Sheet, die die Quantisierung zu Flecken gemacht hat. Die Tuschelinien selbst sind **weich und wellig ausgefranst**, nicht scharf. Als bildfüllendes Standbild mit Gong (86) fällt das sofort auf. Die glatte neue Iris wirkt daneben wie eingeklebt.

**Urteil B2 v2: NICHT ABGENOMMEN.**

Anweisungen an die Asset-Werkstatt (konkrete Grenzen):
1. **Vor** der Quantisierung entrauschen: bilateraler Filter nur auf Hautflächen (Maske: Haut ohne Linien), Durchmesser 9, sigmaColor 35–40, sigmaSpace 7, zweimal anwenden. Alternativ zuerst einen Anime-Upscaler (z. B. Real-ESRGAN-anime) auf 2× statt Lanczos.
2. Quantisierung der Haut auf **2 Töne plus 1 Schattenstufe** wie beim Cel-Look (nicht 16 Töne). Wenn das zu flach wirkt, höchstens 24 Töne, aber dann ohne Inseln: Flächen unter 400 px² mit der Nachbarfarbe zusammenlegen.
3. **Linien als eigene Tuscheebene**: dunkle Pixel (Helligkeit < 60) per Schwelle herauslösen, Inseln unter 30 px² entfernen, die Kanten um 1 px glätten und dann deckend in #2A1E28 über die Fläche legen. Keine grauen Halos.
4. Sommersprossen nur da, wo das Sheet sie hat (wenige Punkte unter den Augen), als saubere Punkte von 3–5 px.
5. Iris: Rand mit 1 px dunkler Tuschelinie umziehen, damit sie zur Linienebene passt.
6. Prüfung: Haut 4-fach ohne Inseln und Krümel, Linien scharf und geschlossen, Iris mit Tuschekante; neben 85 gleicher Look.
