# Gemini-Zeichnungen Einst. 13, 14, 45 (v1): Prüfung nach Standard v2

Geprüft wurde Branch `claude/charming-darwin-3h2ryu`, Commit 18e4fe9, `animation/folge-01/gemini/e013|e014|e045`:
- Pip: 22 Zeichnungen, davon 11 verschieden.
- Toni: 24 Zeichnungen, davon 13 verschieden.
- Fenja: 23 Zeichnungen, davon 13 verschieden.

Je Zeichnung habe ich Bounding Box, Fußpunkt und lila Pixel gemessen, dazu Köpfe und Boden 1,4- bis 2-fach auf Gold angesehen. Verglichen wurde mit `referenzen/figuren/`.

Bilder: `gemini-13-14-45/`.

## A) Kurzurteil

**Alle drei NICHT FREIGEGEBEN.** Es ist dasselbe Muster wie beim Pilot: Die ersten Zeichnungen sind sauber und sheet-treu, die späteren **verlieren Farbe und Kontrast** und tragen einen **lila Saum**. In 14 kommen ein lila Bodenfleck und ein offener Mund beim Sprechen hinzu.

Positiv:
- Füße ortsfest (y 980–983).
- Keine ungewollten Größensprünge.
- Bewegungen laut X-Sheet mit Atem und Blinzeln, keine Halte > 0,42 s.
- Haltung und Kostüm entsprechen dem Sheet.

## B) Befunde

| Einst. | Prüfung | Befund | Urteil |
|---|---|---|---|
| alle | G4 Saum | Lila bzw. Magenta-Außenkontur in allen späteren Zeichnungen (Pip bis 11 500, Toni bis 16 300, Fenja bis 6 800 lila Pixel), gut sichtbar an Haar, Rücken und Rucksack (`pip_kopf`, `fenja_kopf`) | **Muss** |
| alle | 3 Farbkonstanz | Zeichnung 0 ist kräftig und sauber. Spätere Zeichnungen sind **entsättigt, grauer und weicher**: Pips Haar und Gesicht werden graubraun, Fenjas Haar **rot → braun**, Tonis Haut stumpfer. Im Video flackert die Farbe beim Zeichnungswechsel. | **Muss** |
| 13 | Requisit | Der Trank ist orange (richtig), aber das **Flaschenglas wechselt** von rosa-klar (Zeichnung 0) zu **violett** (Zeichnung 9) und grau (Zeichnung 18) | Sollte |
| 14 | Bildsprache | Ab Zeichnung 13 liegt unter Toni ein **lila bzw. magentafarbener Bodenschatten** statt eines dunklen Cel-Schattens (`toni_boden`) | **Muss** |
| 14 | **12 Synchro** | Toni sagt „Drei Fallen, Chef! Drei Stück!“. Ab Zeichnung 13 grinst er mit **offenem Mund und sichtbaren Zähnen** im Profil (`toni_kopf`, Zeichnung 16). Die Serienregel lautet: kein sichtbarer Mund beim Sprechen, solange es keine Stimmen gibt. | **Muss** |
| 14 | Brille | unverschmiert, blaugrün: richtig vor 62 | OK |
| 13 | Synchro | Pip lächelt mit geschlossenem Mund, keine Mundbewegung | OK |
| 45 | Synchro | Fenja mit geschlossenem Mund, Kopf gesenkt; Ohren zucken | OK |
| 45 | G3 | Höhe 725 → 703 px durch das Senken des Kopfes, gewollt | OK |

## C) Anweisungen

```
[Gemini · 13/14/45 · Muss] Farbkonstanz und Saum
Alle Zeichnungen auf Zeichnung 0 bzw. das Sheet nachkolorieren (Palette fest, ΔE ≤ 6 je Fläche gegen Zeichnung 0),
Kontrast und Schärfe angleichen; Despill Magenta vor dem Freistellen, Kante 1–2 px einziehen.
Fenjas Haar rot wie im Sheet, nicht braun.

[Gemini · 14 · Muss] Bodenschatten
Den lila Schatten durch einen Cel-Schatten in dunklem Boden-Braun ersetzen (wie Zeichnung 0).

[Gemini · 14 · Muss] Synchro
Während des Satzes Mund geschlossen (Grinsen mit geschlossenen Lippen) oder Kopf so drehen bzw. senken, dass der Mund verdeckt ist.

[Gemini · 13 · Sollte] Flaschenglas durchgehend wie in Zeichnung 0 (klar mit rosa Schimmer, Korken).
```

## D) Empfehlung an die Koordination

Farbdrift und Magenta-Saum treten in jeder Gemini-Lieferung auf. Ich empfehle einen festen **Nachbearbeitungsschritt** nach jeder Gemini-Ausgabe, bevor geprüft wird:
1. Despill Magenta und Kanten einziehen.
2. Farbangleich jeder Zeichnung an Zeichnung 0 (Histogramm-Abgleich je Fläche oder Palettenreduktion auf die Sheet-Palette).
3. Automatische Messung: lila Pixel = 0, ΔE ≤ 6 gegen Zeichnung 0.

Das spart Prüfrunden.
