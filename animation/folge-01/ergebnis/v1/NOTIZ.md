# Beerenkrieg F01 – Prolog, Einstellungen 1–5 · Lieferung v1

**Datei:** `beerenkrieg-f01-prolog-v1.mp4` · 1920×1080 (16:9) · 24 fps · 27,0 s · H.264 + AAC
**Keyframes:** `keyframes/` (je Einstellung Anfang, Mitte, Ende, dazu Trommelschlag und Glitzern)
**Quellprojekt:** `animation/folge-01/studio/beerenkrieg-f01-prolog/` (Skill `animation-studio`; `node song.js`, `node engine/render.js video`, `node engine/render.js mux`)

## Einstellungen

| Nr | Zeit | Umsetzung |
|---|---|---|
| 1 | 0–6 s | Vogelbeerbaum aus `vogelbeerbaum-nah.jpg` freigestellt, Krone oben/seitlich gerundet, auf gemaltem Hügel mit Horizont und Wolkenbändern wie in `wiese-mauer-baum.jpg`. Sonne hinter der Krone; die Dolden glühen im Gegenlicht und flammen beim Trommelschlag (3,75 s) auf. Ranfahrt 1 → 1,35, gleichmäßig. Off: Cali. |
| 2 | 6–11 s | Nah: ein Beerenbüschel (Cel-Look, klare Kontur, eine Schattenstufe) schaukelt am festen Ast, Blätter verzögert. Drei Glitzer-Sterne auf den Beeren, jeweils mit Glöckchenton (9,0 / 9,5 / 10,25 s). Off: Max. |
| 3 | 11–17 s | Gemaltes Bild `wiese-mauer-baum.jpg` (2× hochskaliert, alter Wimpel retuschiert). Schwenk von der Steinmauer links schräg hinauf zum roten Felsen rechts. Wimpel am Pfahl neu gezeichnet und bewegt; auf dem Felsen ein oranges Banner der Donnersippe. Off: Cali. |
| 4 | 17–22 s | Hain der Wacht, neu entworfen (Birken, grüne Kronen, Lichtung rechts, gemalt-texturiert). Cali von hinten auf einem Stein links im Bild, blickt nach rechts; Umhang weht (zwei Böen). Off: Cali. |
| 5 | 22–27 s | Donnerfelsen: roter Felshang, tiefe Sonne links, ferne Gewitterwand rechts (ohne Blitz). Max rechts im Bild als Silhouette von hinten mit Lichtsaum, blickt nach links; Ohren und Beerenbüschel am Gürtel im Gegenlicht durchscheinend. Off: Max. |

## Regeln, auf die geachtet wurde
- Wind durchgehend von links (Wimpel, Banner, Umhang, Haar, Pollen wehen nach rechts).
- Wacht links (Cali), Donnersippe rechts (Max, Banner auf dem Felsen).
- Max nur von hinten/Silhouette, kein Gesicht. Beide sprechen nur aus dem Off, kein Mund im Bild.
- Figuren- und Windschleifen auf Zweiern (12 Zeichnungen/s); nur die Kamerafahrten (Einst. 1 Zoom, Einst. 3 Schwenk) laufen mit 24 fps. Keine Tiefenunschärfe, kein Motion Blur, Figuren flach mit einer Schattenstufe.
- Calis Schleuder aus dem Model Sheet ist von hinten nicht sichtbar (die Serienregeln der Kontrolle sagen „wirft mit der Hand“; hier also kein Konflikt).
- Untertitel unten mittig, kursiv, Sätze wörtlich aus dem Auftrag.

## Gemessen (wie in der Prüfliste)
- Schnitte (ffmpeg scene > 0,3) genau bei 6,0 / 11,0 / 17,0 / 22,0 s → Dauern 6 / 5 / 6 / 5 / 5 s.
- Eigene Bilder pro Sekunde (mpdecimate) in den Figuren-Einstellungen 2, 4, 5: 60 Bilder auf 5 s = 12/s. Einst. 1 und 3 sind Kamerafahrten (24/s, gleichmäßig).
- `render.js verify`: Trommelschlag Ton und Bild auf 3,750 s (±0 ms / ±0 Bilder), Glitzerton +5 ms, alle Schnitte auf dem Bild.
- Lautheit −16 LUFS, Spitze −1,5 dBFS.

## Ton
- Stimmen: offline mit Piper (deutsche Stimmen „kerstin“ für Cali, „thorsten“ für Max, geladen von den Piper-Releases auf GitHub), danach Tonhöhe angehoben (Cali ×1,30 auf gemessen ca. 215 Hz Grundton, Max ×1,26 auf ca. 140 Hz und leicht angeraut), damit sie nach Kindern klingen und Max tiefer ist als Cali. Huggingface war im Netz gesperrt, deshalb nur die älteren „low“-Stimmen.
- Atmo und Geräusche komplett synthetisiert: Wind (je Einstellung unterschiedlich stark, Böen auf Banner/Umhang), Grillen (1–2), Blätterrascheln im Takt des Schaukelns (2), Glöckchen zum Glitzern (2), Bannerflattern (3), Umhang (4), Donnergrollen (5), Trommelschlag (Pauke + Tom, 1). Darunter eine leise Streicherfläche in d-Moll; Musik und Atmo werden unter den Stimmen abgesenkt. Lautheit −16 LUFS.

## Was nicht geklappt hat / offen
- **Stimmen nicht abgehört:** Ich kann den Ton nicht hören, nur messen (Pegel pro Einstellung, Lautheit). Die Kinderstimmen sind künstlich hochgepitchte Erwachsenenstimmen und klingen sehr wahrscheinlich synthetisch. Für die Endfassung echte Sprecher oder eine bessere TTS einplanen.
- **Stilmischung:** Einst. 1 und 3 bauen auf den gemalten Referenzbildern auf; Einst. 2, 4 und 5 sind selbst gezeichnet (Cel-Figuren auf pinsel-texturierten Hintergründen). Sie kommen an die Malqualität der Referenzen nicht ganz heran.
- **Keine Rückansichten in den Model Sheets:** Cali und Max von hinten sind nach den Vorder-/Seitenansichten erschlossen (Cali: graue Kapuze, Elfenohren, Mützenschirm, lange Robe, braune Stiefel; Max: Haartolle, spitze Ohren, Weste mit Fransen, Beerenbüschel am Gürtel, Seilrolle, Beutel). Max wirkt als Silhouette noch etwas kantig.
- **Einst. 1:** Die Baumkrone der Referenz war oben/seitlich vom Bildrand abgeschnitten; sie wurde zu einer runden Kuppel freigestellt. Der Hügel ist selbst gemalt und schlichter als der Baum.
- Kulissen-Retusche: der alte Wimpel in Einst. 3 wurde mit Grastextur überdeckt; ein kleiner roter Knoten am Pfahl ist geblieben (passt zum neu gezeichneten Wimpel).
