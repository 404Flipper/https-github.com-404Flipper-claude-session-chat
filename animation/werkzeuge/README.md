# Zeichenwerkstatt

Baut Anime-Einstellungen im Stil der 90er **direkt aus Referenzbildern**, ohne Punkte und ohne nachgezeichnete Formen. Figuren und Kulissen bleiben die gelieferten Zeichnungen. Die Werkstatt stellt sie frei, zerlegt sie in Ebenen, bewegt sie als Puppen und gibt ihnen den Look von Zelluloid-Folie.

Aufruf aus `animation/werkzeuge/`:

```
pip install opencv-python-headless scipy rembg      # einmalig
python3 -m zeichenwerkstatt <befehl> …
```

| Befehl | Was er tut |
|---|---|
| `freistellen BILD ZIEL [--verfahren farbe\|anime\|beide]` | Stellt jede Ansicht eines Model Sheets einzeln frei (PNG mit Transparenz) und entfernt Beschriftungen. `farbe` arbeitet mit dem Papierhintergrund. `anime` nutzt das Segmentierungsmodell isnet-anime (lädt beim ersten Mal 168 MB von GitHub) und ist besser bei weißen Haaren, etwa bei Selin. |
| `kulisse BILD ZIEL [--ebenen JSON]` | Zerlegt eine Kulisse in Himmel, Land und optionale Vordergrund-Polygone. Verdeckte Stellen werden aufgefüllt, damit die Parallaxe keine Löcher zeigt. |
| `variante silhouette\|rueck\|cel BILD AUS` | Erzeugt eine Gegenlicht-Silhouette mit Randlicht, eine Rückansicht (nur Notlösung, siehe unten) oder eine Cel-Fassung. |
| `szene SPEZ.json AUS.mp4` | Rendert eine Einstellung mit Ton und legt drei Vorschaubilder ab. |
| `gemini "AUFTRAG" AUS.png --ref BILD …` | Optional: zeichnet eine **neue** Pose oder Ansicht aus Referenzen mit der Bild-API von Google Gemini. Braucht einen API-Schlüssel, siehe `gemini.py`. |
| `modelle` | Zeigt, welche Gemini-Bildmodelle der Schlüssel kennt. |

## Was den 90er-Look ausmacht

- **Auf Zweien und Dreien:** Figuren und Wind wechseln nur alle 2 bzw. 3 Bilder (`"stufe"`), die Kamera fährt dagegen auf Einsen. So war es beim Zelluloid-Anime: Die Folie steht, die Kamera bewegt sich.
- **Cel-Figuren:** Farbflächen werden zu wenigen Tönen quantisiert, dunkle Kanten als Tusche verstärkt. Hintergründe bleiben gemalt und werden nur zu Pinselflächen geglättet.
- **Abtastung:** angehobene Schwarzwerte, warme Lichter, lila Schatten, Filmkorn, leichtes Wackeln des Filmstreifens, Vignette.
- **Bewegung:** Puppen-Verformung per Moving Least Squares über benannte Stifte (`rig_*.json`, Posen mit Schlüsselzeiten), Wind für Umhang und Haare (unten stärker als oben), Atmen, Bodenschatten.
- **Effekte:** Gegenlicht (auch hinter den Figuren), hand-gezeichnete Blätter und Beeren, Speedlines, Blitz.

## Szenen-Beschreibung (Auszug)

```json
{"dauer": 5, "stufe": 2,
 "kamera": {"zoom": [1.0, 1.35], "zentrum": [[0.5, 0.5], [0.5, 0.42]]},
 "ebenen": [{"bild": "../kulissen-ebenen/…_00_himmel.png", "tiefe": 0.1},
            {"bild": "../kulissen-ebenen/…_01_land.png", "tiefe": 0.6, "wind": 0.15}],
 "figuren": [{"bild": "../figuren/cali/cali_ansicht2.png", "pos": [0.7, 0.6], "hoehe": 0.34, "tiefe": 0.56,
              "wind": 0.7, "variante": "normal|silhouette|rueck", "rig": "rig.json",
              "posen": [{"t": 0, "pose": {}}, {"t": 2.5, "pose": {"kopf": [0.02, 0]}}]}],
 "effekte": [{"art": "gegenlicht", "x": 0.6, "y": 0.3, "staerke": 1.4, "hinter_figuren": true}],
 "untertitel": [{"text": "Cali (Off): …", "start": 0.3, "ende": 4.7, "kursiv": true}],
 "ton": [{"datei": "../ton/vo/c4.wav", "start": 0.3}]}
```

`tiefe` steuert die Parallaxe zwischen 0 (fern) und 1 (nah). Eine Figur, die auf einer Ebene steht, bekommt die Tiefe dieser Ebene plus 0,01, sonst rutscht sie bei Kamerafahrten über den Boden. Positionen sind Anteile des Bildes bei Zoom 1.

## Grenzen (ehrlich)

- **Neue Posen und Ansichten** wie eine echte Rückansicht, ein Wurf oder ein Lauf lassen sich lokal **nicht** neu zeichnen, denn es gibt kein Bildmodell und keine Grafikkarte. Lokal geht nur das Verformen vorhandener Zeichnungen. Für alles Neue ist `gemini` da, sobald ein Schlüssel hinterlegt ist. `variante rueck` ist nur eine Notlösung.
- **Mundbewegung und Blinzeln** fehlen noch. Dafür braucht es pro Figur eine zweite Zeichnung des Gesichts, etwa per `gemini`, die dann hineingetauscht wird.

Testlauf Folge 1, Einstellungen 1–5: `../folge-01/werkstatt-test/prolog_e01-05.mp4` (27 s). Szenen dazu in `../folge-01/szenen/`.

## Kampf- und Stileffekte (`effekte_kampf.py`, Zid, Folge 1)

Alle Effekte zeichnen mit doppelter Auflösung und rechnen dann herunter. Dadurch bleiben die Kanten sauber, es gibt keine Treppenstufen. Linien in warmer Tusche, Flächen deckend in Zelltönen, nichts verblasst halbtransparent. Gezeichnet wird auf der Stufe. Einbindung in `szene._effekte`: Jede unbekannte `art` geht an `effekte_kampf.anwenden(bild, e, nr, stufe, dauer, fps)`.

| `art` | Wichtige Felder | Wofür |
|---|---|---|
| `explosion` | `zeit, x, y, groesse, dauer, saat` | Saft-Explosion: ein Blitzbild, dann ein Feuerball in 4 Zelltönen, dann deckende Rauchballen, die steigen und zerfallen, dazu Funken (Einst. 55, 75) |
| `druckwelle` | `zeit, x, y, radius, abplattung, staerke` | Ring, der das Bild verdrängt, mit heller Kante (55a, 75a) |
| `leuchtspur` | `von, bis, punkte, farbe, laenge, groesse` | Fliegende Beere mit glühender Spur entlang einer Kurve durch die Punkte (49, 61a) |
| `blaetter` | `von, anzahl, bereich, groesse, fallen, wind` | Fiederblätter der Eberesche, zweitönig, mindestens 14 px groß; ersetzen die flachen Oval-Partikel |
| `spritzer` | `zeit, x, y, groesse, farbe` | Saftklecks mit Tropfen, der stehen bleibt (Kontinuität: Brökks Schürze, Tonis Brille) |
| `wasser` | `bereich, richtung, tempo, gischt` | Strömungsstriche und Gischtballen (44a, 44b) |
| `wackeln` | `zeit, dauer, staerke` | Abklingendes Kamerarütteln auf Einsen |
| `titel` | `zeit, text, unter, farbe` | Titelkarte mit Überschwinger (Einst. 10) |
| `look` | `stil: realitaet / rueckblende / sturm` | Realitätsschnitt (33), Rückblende (72), Gewittersturm (27a) |

Für Nahaufnahmen (Augen, Hand, Gürtel) gibt es dieses Werkzeug:
`python3 -m zeichenwerkstatt.effekte_kampf nah QUELLE.png x0 y0 x1 y1 FAKTOR AUS.png`
Es rechnet mit Lanczos hoch, glättet kantenerhaltend, verteilt die Zellflächen neu auf 16 Töne und zieht die Tusche nach. Die Alphakante wird hart und um 1 px eingezogen, die Farbe transparenter Pixel aufgefüllt.
