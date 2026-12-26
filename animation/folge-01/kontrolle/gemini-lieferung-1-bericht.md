# Gemini-Lieferung 1 (günstiges Modell): Prüfung nach Standard v2

Geprüft wurde Commit 48b65c2 (`claude/charming-darwin-3h2ryu`, `animation/folge-01/gemini/`), 14 Einstellungen. Je Folge habe ich gemessen:
- Fußpunkt und Höhe,
- mittlere Farbe (ΔE gegen Z. 0),
- lila Pixel.

Dazu kam eine Tafel je Figur mit dem Model Sheet daneben (`gemini-lief1/sh_*.png`) sowie Ausschnitte von Gesichtern, Gürteln und Ausreißern.

Bei allen Folgen gilt: lila Pixel 0–5, Fußpunkte stabil. Der Nachbearbeitungsschritt wirkt.

## Ergebnis je Einstellung

| Einst. | Inhalt | Befund | Urteil |
|---|---|---|---|
| 7 | Max im Profil, Blick auf den Gürtel | Sheet-treu (Haartolle, Kriegsbemalung, Weste, Beutel und Seil), Mund zu, Farbe konstant | **FREIGEGEBEN** |
| 11 | Brökk kniet am Kessel | Sheet-treu (rotes Haar, Bart, Senfhemd, Schürze), Beeren in Reihe, konstant | **FREIGEGEBEN** |
| 16 | Toni kniet, Ohren sinken | Sheet-treu, Brille unverschmiert, konstant | **FREIGEGEBEN** |
| 48 | Cali wirft im Profil | Kapuze und Mütze, graue Robe, Handwurf mit Ausholen, Smear und Nachschwung, keine Schleuder | **FREIGEGEBEN** |
| 61 | Cali dreht sich und wirft | Wie 48, Smear-Bogen | **FREIGEGEBEN** |
| 62 | Toni getroffen, plumpst | Brille vor dem Treffer unverschmiert, danach orange verschmiert; Mund zu, Staubwolke. Die Reihenfolge der Zeichnungen 3–6 (Salto, Sitzen, Flug) wird beim Einbau nach dem X-Sheet geprüft. | **FREIGEGEBEN** |
| 6 | Calis Hand mit Beere | **Hautton flackert:** Z. 8, 11, 13 sind blassgelb (≈ 233/191/157), die übrigen rosa (≈ 229/164/146), `z1.png` | **Muss** |
| 8 | Calis Augen | Graue Augen, Mütze und Kapuze stimmen. Aber: **Z. 1 ist rund 25 % näher gezoomt** (Größensprung G3), und **Z. 4 hat einen anderen Hintergrund** (gelbes Herbstlaub statt Wald), `misc.png` | **Muss** |
| 15, 22 | Max von hinten (Block 02) | **Nur 5 Büschel am Gürtel**, keines in der Hand. Kontinuität für Block 02: **6** (Einst. 12 „sechs Büschel“; vor dem Wurf in 53 sind es 5 + 1). `belts.png` | **Muss** |
| 22 | Selin im Schatten | Lila Haut, weißes Haar, Schal, orange Augen: sheet-treu. Aber: **Beim Blinzeln (Z. 4, 7, 13) wird die ganze Figur dunkler**, das Haar grau statt weiß (`misc.png`). | **Muss** |
| 28 | Fenja springt aus den Farnen | Ab Z. 6: **Hemd türkis statt hellgrün, Haar braun statt rot, Schwanzspitze türkis, rote Pixelflecken im Haar** (ΔE bis 9, sichtbar stark, `misc.png` F15). Z. 0–5 sind sheet-treu. | **Muss** |
| 68 | Max sieht Grimm mit Toni nach | **Die kleine Figur im Hintergrund verschwindet** in Z. 3, 4, 8, 9 und taucht wieder auf (Flackern). Büschel 5, richtig. | **Muss** |
| 78 | Fenja neben der knienden Cali | Fenja: sheet-treu, Mund zu, Ohren angelegt. **Cali: Kapuze unten, kein Mützenschirm, schwarzes Haar offen** (Sheet und Kontinuität: Kapuze auf, Mütze), `faces.png`. | **Muss** |
| 83 | Max von hinten, wendet sich halb | Büschel 4, richtig. Aber: **Ab Z. 12 dreht der Kopf bis ins volle Profil mit Gesicht und Kriegsbemalung**, während Max den ersten Satz im Bild spricht. Vorabregel 83: keine Kopfdrehung bis zum Gesicht. | **Muss** |

## Zum günstigeren Modell

Gesichter, Kostüme und Proportionen bleiben **in der jeweils ersten Zeichnung sheet-treu**, auch bei Selin, Brökk und Fenja. Die Fehler entstehen **innerhalb der Folge**:
- Farbsprünge in einzelnen Zeichnungen (6, 22, 28),
- Zoom- und Hintergrundwechsel (8),
- verschwindende Nebenfigur (68),
- abweichende Kostüm- oder Kopfstellung (78, 83).

Der Farbanker Z. 0 fängt globale Verschiebungen ab, aber keine Kostüm- und Inhaltsfehler einzelner Zeichnungen. Empfehlung: Der Zweitprüfer vergleicht jede Zeichnung gegen **Z. 0 der eigenen Folge** (nicht nur gegen das Sheet) auf Kostüm, Bildausschnitt, Hintergrund, Nebenfiguren und Büschelzahl.

## Zusammenfassung

- **Freigegeben (6):** 7, 11, 16, 48, 61, 62.
- **Nicht freigegeben (8):** 6, 8, 15, 22, 28, 68, 78, 83.
