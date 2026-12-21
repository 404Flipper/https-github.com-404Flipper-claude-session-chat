# Beerenkrieg F01 – Prolog, Einstellungen 1–5 · Lieferung v2

**Anlass:** Vorgabe der Koordination – das Bild direkt aus den Referenzbildern bauen (Zeichenwerkstatt), nicht mit selbst gezeichneten Formen. Das Studio übernimmt Ton, Schnitt und die Erweiterung der Werkstatt.

**Datei:** `beerenkrieg-f01-prolog-v2.mp4` · 1920×1080 (16:9) · 24 fps · 27,0 s · H.264 + AAC
**Keyframes:** `keyframes/` (je Einstellung Anfang, Mitte, Ende, dazu Trommelschlag 3,79 s und Glitzern 9,17 s)
**Szenen:** `animation/folge-01/szenen/v2/e01–e05.json` (Zeichenwerkstatt). Die Testszenen der Koordination in `szenen/` bleiben unverändert.
**Ton:** `animation/folge-01/studio/beerenkrieg-f01-prolog/song.js` → `out/music.wav` (Stimmen, Geräusche, Musik, Mischung), Zeiten aus `score.js`.

## Bauweise
1. Jede Einstellung wird mit `python3 -m zeichenwerkstatt szene szenen/v2/e0N.json …` stumm gerendert.
2. Die fünf Clips werden ohne Neukodierung aneinandergehängt.
3. Die Tonspur aus `song.js` wird angelegt. Sie hat dieselben Zeiten wie in v1 und liegt bildgenau auf den Schnitten.

## Einstellungen
| Nr | Zeit | Bild | Bewegung |
|---|---|---|---|
| 1 | 0–6 s | Weite Totale: Vogelbeerbaum aus `vogelbeerbaum-nah.jpg` (freigestellt) auf Hügel und Himmel | Ranfahrt 1 → 1,35. Krone wiegt sich auf Zweien. Die Beeren leuchten im Gegenlicht und flammen beim Trommelschlag (3,75 s) auf. Aufblende 0,7 s. |
| 2 | 6–11 s | Nah aus `vogelbeerbaum-nah.jpg` (Ausschnitt der Koordinations-Testszene) | Feste Kamera, das Büschel schaukelt im Wind auf Zweien. Drei Glitzersterne bei 9,0, 9,5 und 10,25 s, jeweils mit Glöckchenton. |
| 3 | 11–17 s | `wiese-mauer-baum.jpg` in Ebenen (Himmel, Land, Mauer) mit Parallaxe | Schwenk von der Steinmauer links schräg hinauf zum roten Felsen. Der Wimpel am Pfahl und das neue orange Banner der Donnersippe auf dem Felsen wehen nach rechts. |
| 4 | 17–22 s | Hain der Wacht: gemalter Birkenhain mit Stein (eigener Entwurf, es gibt keine Referenz) | Cali von hinten auf dem Stein, links im Bild. Feste Kamera, nur der Umhang weht auf Zweien. |
| 5 | 22–27 s | Roter Felshang aus `wiese-mauer-baum.jpg`, tiefe Sonne links | Max als Gegenlicht-Silhouette von hinten auf der Felskante, rechts im Bild. Haar im Wind, Atmen. Abblende 0,6 s. |

## Gemessen
- Schnitte (ffmpeg scene > 0,3) bei 6 / 11 / 17 / 22 s. Die Dauern 6 / 5 / 6 / 5 / 5 s entsprechen dem Auftrag.
- Eigene Bilder pro Sekunde (mpdecimate):
  - Einst. 2: 61 auf 5 s; Einst. 4: 61 auf 5 s; Einst. 5: 60 auf 5 s. Das sind 12/s, also auf Zweien.
  - Einst. 1 und 3 sind Kamerafahrten mit 24/s; die Figuren und der Wind darin laufen auf Zweien.
- Lautheit −16 LUFS.

## Erweiterungen der Zeichenwerkstatt (in der README dokumentiert)
- `rueck_retusche.py` erzeugt eine Rückansicht durch Retusche der Frontansicht aus dem Model Sheet. Gesichtsöffnung, Brustseite und Schleuder werden mit den Stofffarben übermalt, Kontur und Linien der Originalzeichnung bleiben erhalten. Calis Rückansicht: `figuren/cali/cali_rueck.png` (Beschreibung in `cali_rueck.json`).
- Windachsen `wind_achse: "oben"` (Baumkronen) und `"x"` (Fahnen: Welle vom Mast nach außen).
- Leuchtebenen mit `puls` (additiv, Grundleuchten plus Aufflammen zu einer Zeit). Damit glühen die Beeren in Einst. 1.
- Effekt `glitzer`: vierzackige Glanzsterne zu festen Zeiten, auf Zweien.
- `blende` (Auf- und Abblende auf Zweien).
- Filmkorn und Bildstand wechseln mit der Folie (`korn_auf_stufe`, Standard an). Vorher erzeugte das Korn 24 eigene Bilder/s, was bei der Messung der Kontrolle als „zu flüssig“ gezählt hätte.
- Fehlerbehebung: `wind_achse "x"` lieferte float64-Karten an `cv2.remap`.
- Hinweis für Szenen: Eine feste Kamera muss als `[[x,y],[x,y]]` angegeben werden, weil `[x,y]` als Spur von x nach y gelesen wird.

## Neue Requisiten und Kulissen-Ebenen
- `requisiten/wimpel.png` und `requisiten/banner-donnersippe.png`: von Hand gezeichnete Requisiten im Cel-Stil (Fläche, eine Schattenstufe, Tusche).
- `kulissen-ebenen/wiese-mauer-baum_01_land_ohne-wimpel.png`: Land-Ebene ohne den gemalten Wimpel. Der Wimpel ist jetzt eine bewegte Figur, sonst stünde er bei Wind still.
- `kulissen-ebenen/alter-baum-totale_*`: Himmel und Hügel (gemalt, aus dem Studio-Projekt v1), Baum (freigestellt aus `vogelbeerbaum-nah.jpg`, Krone gerundet) und die Glanzmaske der Beeren.
- `kulissen-ebenen/hain-der-wacht_00.png`: der Birkenhain aus v1 als gemalte Ebene.

## Was nicht geht / offen
- **Blickrichtung:** Cali blickt nicht erkennbar nach rechts und Max nicht nach links. Beide sind Rückansichten aus der Frontansicht (Cali retuschiert, Max als Silhouette gespiegelt), eine Kopfdrehung gibt es ohne neue Zeichnung nicht. Die Seitenaufteilung stimmt (Cali links, Max rechts). Eine echte Rückansicht mit Kopfdrehung bräuchte `gemini` mit API-Schlüssel, der hier nicht hinterlegt ist.
- **Calis Rückansicht** ist eine Retusche: Die Rückseite von Umhang und Kapuze ist eine flache Stofffläche mit zwei Falten und einer Naht und nicht so fein schraffiert wie die Originalzeichnung. Ein Rest der Mützenlinie ist oben in der Kapuze noch schwach sichtbar.
- **Kulissen ohne Referenz:** Hügel und Himmel in Einst. 1 sowie der Birkenhain in Einst. 4 sind eigene Malerei und nicht aus Referenzbildern. Für den Hain gibt es keine Vorlage.
- **Unschärfe in Einst. 2 und 5:** Diese Nahaufnahmen vergrößern ein 1024-px-Bild etwa 5-fach. Das wirkt weich, ist aber keine gewollte Tiefenunschärfe.
- **Stimmen:** unverändert aus v1 (Piper-TTS, hochgepitcht, nicht abgehört). Sie klingen vermutlich synthetisch.
- **Untertitel:** wörtlich, unten mittig, kursiv, ohne Sprecherzeile „Cali (Off):“. Der Auftrag nennt nur die Sätze.
