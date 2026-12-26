# Zeichenaufträge Folge 1 (Qualitätsstandard v2)

Die Werkstatt schreibt je Einstellung einen Auftrag. Die Koordination zeichnet mit Gemini und liefert auf ihrem Branch unter `animation/folge-01/gemini/eNNN/`. Das Studio baut jede Lieferung sofort mit der Werkstatt-Option `folge` ein, inklusive Parallax, Bodenschatten, Lichtangleichung und Effekten.

## Anlieferung (für alle Einstellungen gleich)
- **PNG mit Alpha**, je Figur bzw. Effekt eine Folge: `eNNN_<figur>_000.png`, `_001` usw.
- **Gleiche Leinwand** für alle Bilder einer Folge, z. B. 1024×1536. **Unterkante = Bodenlinie** bei stehenden Figuren: Fußsohlen auf der Unterkante, solange die Figur am Boden ist. Beim Sprung bleibt die Bodenlinie, die Figur hebt innerhalb der Leinwand ab.
- **X-Sheet** als `eNNN_xsheet.json`, z. B. `{"max": {"auf": 2, "halten": {"5": 18}}}` oder `{"max": {"takte": [[0, 6], [1, 2], ...]}}`. Zeiten in Filmbildern bei 24 fps. Action auf Zweiern, normale Bewegung auf Dreiern.
- Kein Hintergrund in den Figuren-PNGs. Die Kulissen sind vorhanden und laufen als Parallax-Ebenen.
- **Linie und Farbe nach Model Sheet** (`folge-01/figuren/<name>/`), Farbabweichung ΔE ≤ 6, gleiche Linienstärke wie die Kulissen. Die Lichtrichtung steht im Auftrag. Schatten auf der Figur bitte als eine Cel-Stufe.
- **Kein Standbild > 1,5 s:** In Halten mindestens Atem, Blinzeln, Haar oder Stoff als 2–3 Zeichnungen im Wechsel.

## Serien-Kontinuität (gilt in jedem Auftrag)
- **Beerenbüschel haben keine Zündschnur.** Die Zündschnur ist nur ein Geräusch.
- Max: orange Kriegsbemalung quer über den Augen. Büschel am Gürtel: 6 bis Einst. 53; ab 53 noch 5; in 74 4 am Gürtel und 1 in der Faust, danach 4.
- Synchro: Niemand spricht mit sichtbarem Mund. Max spricht nur von hinten, verdeckt oder sehr klein (Kopf ≤ 40 px). In 53 ist „von hinten“ Einstellungsdesign laut Drehbuch.
- Toni: Brille; ab 62 nur im Profil oder mit gesenktem Kopf; ab 63 ist die Brille verschmiert.
- Brökk: nach 40 nur von vorn oder in der Totale (≤ ⅓ Bildhöhe), nie im Profil ohne den Kessel. Ab 58 Spritzer auf der Schürze.
- Grimm trägt Toni ab 67 nur in Totalen.
- Pip: Trank orange (#E8742A / #B8521A).
- Selin: lila Haut, orange Augen, Schal vor dem Mund.
- Cali: Kapuze; frontal liegt der Mund im Kapuzenschatten.

`EINSTELLUNGSLISTE-v2.md` enthält die Übersicht. Hier liegt je Einstellung `eNNN.md`. Die Pilot-Aufträge 53–55a sind von Hand ausgearbeitet. Die übrigen sind aus Drehbuch, Plan und den Szenendaten der freigegebenen Fassung erzeugt; das Studio präzisiert sie Block für Block.
