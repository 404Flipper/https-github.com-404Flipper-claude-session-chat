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
| `szene SPEZ.json AUS.mp4 --bilder 1.0 2.5` | Rendert nur die genannten Zeitpunkte als PNG (`AUS_bildNNNN.png`), ohne Video – schnelle Probe. |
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

## Erweiterungen (Studio, Folge 1 v2)

| Schlüssel / Datei | Wirkung |
|---|---|
| `python3 zeichenwerkstatt/rueck_retusche.py FRONT.png BESCHREIBUNG.json AUS.png` | Rückansicht durch **Retusche** der Frontansicht: Gesichtsöffnung (`kapuze`), Brustseite (`stoff_flaechen`) und Requisiten (`entfernen`) werden mit der Stofffarbe übermalt, `falten` gibt Schattenbahnen, `naht` eine Tuschelinie. Kontur und Linien der Originalzeichnung bleiben, danach wird gespiegelt. Beispiel: `folge-01/figuren/cali/cali_rueck.json`. Besser als `variante rueck`, solange kein `gemini`-Schlüssel da ist. |
| `"wind_achse": "oben"` | Wind oben stärker als unten (Baumkronen; Stamm bleibt stehen). Für Ebenen und Figuren. |
| `"wind_achse": "x"` | Fahnen/Wimpel: Welle läuft vom Mast (linker Bildrand der Figur) nach außen, senkrechter Versatz. |
| Ebene mit `"puls": {"basis", "schwingen", "zeit", "spitze", "abklingen"}` | Additive Leuchtebene (Licht statt Deckfarbe), z. B. Beeren im Gegenlicht, die zu `zeit` aufflammen. Läuft auf der Stufe. |
| Effekt `{"art": "glitzer", "zeiten": [...], "punkte": [[x,y],...], "groesse": 0.03, "dauer": 0.42}` | Vierzackige Glanzsterne zu festen Zeiten (für Glöckchen-Sync). |
| Effekt `{"art": "partikel", "farbe": "staub", "anzahl": 70, "stufe": 2}` | Feiner Staub in der Luft: weiche Pünktchen ohne Kontur, langsam treibend, z. B. über dem Staubboden in der Aufsicht (23/24). Andere Farben (`blaetter`, `beeren`) zeichnen fallende Blätter bzw. Beeren. |
| `"blende": {"ein": 0.7, "aus": 0.6}` | Auf-/Abblende in Sekunden, auf der Stufe. |
| `"nachbearbeitung": {"korn_auf_stufe": true}` (Standard) | Filmkorn und Bildstand wechseln nur mit der Folie. Sonst zählt die Messung der Kontrolle (mpdecimate) 24 eigene Bilder/s. |

Hinweise: Eine **feste** Kamera als `"zoom": [z, z]`, `"zentrum": [[x, y], [x, y]]` schreiben. Ein einzelnes `[x, y]` wird als Spur von x nach y gelesen. Ohne `"ton"` bleibt das Video stumm, so lässt sich die Tonspur aus dem Studio-Projekt (`folge-01/studio/…/song.js`) nach dem Aneinanderhängen anlegen.
| Figur `"pendel": {"winkel": 9, "periode": 2.4, "mitte": 2.5, "punkt": [0.47, 0.0]}` | Dreht die Figur auf der Stufe um einen Aufhängepunkt (Anteile des Bildes), z. B. ein Beerenbüschel am Stiel. Positive Winkel schwingen unten nach rechts. |
| Figur `"pendel": {"punkt": [0.5, 0.5], "schluessel": [[0, 5], [3.0, 175], [3.6, 75]]}` | Drehung nach Schlüsselbildern `[Zeit, Winkel]` statt Schwingen, dazwischen weich; z. B. ein Wurfarm mit der Schulter in der Bildmitte (Einst. 48). |
| Ebene `"helligkeit": 0.62`, `"toenung": [r, g, b]` | Ebene abdunkeln, aufhellen oder tönen, z. B. den Felsen im Gegenlicht. |
| `rueck_retusche.py`: `"spiegeln": false` | Ohne Spiegeln. Standard ist Spiegeln: Eine nach links blickende Seitenansicht wird so zur Dreiviertel-Rückansicht nach rechts (`folge-01/figuren/cali/cali_rueck34.json`). |
| Figur `"variante": "silhouette_muster"` | Gegenlicht-Silhouette nach dem Muster der Kontrolle (`kontrolle/v1-vergleich/einst5-muster.py`): Füllung #261822, Sheet-Linien innen 30 %, Beeren #782816, Lichtsaum #FFD696 nur an den Kanten zur Sonne (`licht_von`), Lichthof 35 %. Das Bild wird um 24 px gepolstert; `hoehe`/`pos` entsprechend wählen. |
| Figur `"ohne_korn": true` | Kein Filmkorn auf der Figurfläche (Farbstich, Vignette und Bildstand bleiben gleich). |
| Figur `"wind_bereiche": [[x0, y0, x1, y1, stärke], …]` | Wind nur in diesen Rechtecken (Anteile des Figurbildes), weich ausgeblendet; z. B. Haarspitzen, Westensaum und Beutel bewegen sich, der Körper steht. |
| `rueck_retusche.py`: `"auffuellen"`, `"papier_weg_ab"`, `"papier_probe"`, `"naehte"` | Details wie Schnürung per großem Medianfilter aus dem Leder entfernen; Papierreste unterhalb einer Höhe transparent machen; zusätzliche Tuschelinien (Schaftnaht, Absatz). |

## Konturregeln (Studio, Folge 1 v8)

Alle Ebenen und Figuren laufen beim Laden durch `farbe_ausbluten`: Transparente Pixel erhalten die Farbe der nächsten deckenden Pixel, damit Skalieren, Verformen und Weichzeichnen keine Säume aus unsichtbaren Farbwerten erzeugen. Zusätzlich gibt es für Ebenen und Figuren diese Schlüssel:

| Schlüssel | Wirkung |
|---|---|
| `"alpha_einziehen": n` | Alpha um n px nach innen ziehen (Freistellungssäume entfernen). |
| `"kante_haerten": n` | weiche Alpha-Kante auf höchstens ca. n px begrenzen. |
| `"tuschelinie": {"farbe": "#2F3A24", "breite": 1.5, "deckkraft": 0.85}` | Tuschelinie innen an der Kontur. |
| `"lichtkante_oben": {"farbe": "#FFAD66", "breite": 2.5}` | gemalte Lichtkante nur an der Oberseite (z. B. Felsgrat im Gegenlicht). |
| `"saum_aus_unten": 0.06` (Figur mit `silhouette_muster`) | kein Lichtsaum und kein Lichthof im untersten Anteil der Figur (Kontaktfläche, Sohlen). |
| Ebene `"lichter_max": 235` | Aufhellung mit weichem Knie nach dem hellsten Kanal (farbtonerhaltend, kein Gelbstich). |
| `rueck_retusche.py`: `"auffuellen_flach": true`, `"kopf_bogen": [cx, cy, rx, ry, y0, y1, x_ab]` | Retusche-Flächen flach mit einer Schattenstufe (Kontur bleibt); Kapuze hinten als runden Bogen mit Tuschelinie schließen. |

## Block-Produktion (Studio, Folge 1)

```
python3 -m zeichenwerkstatt block ../folge-01/szenen/block-NN/block.json ../folge-01/ergebnis/block-NN/vN [--parallel 3] [--neu]
```
Rendert alle Szenen eines Blocks (nur geänderte neu, Zwischenstand in `szenen/block-NN/arbeit/`), hängt sie aneinander, erzeugt die Tonspur (`ton.py`: Atmo je Einstellung, Geräusche, leise Streicher, ohne Sprechausgabe, Absenkung an den Untertiteln, Lautheit −16 LUFS) und komprimiert auf < 50 MB. Dazu `keyframes/` (Anfang, Mitte, Ende je Einstellung) und `zeiten.json` (Satzzeiten im Block).

`block.json`: `{"name", "datei", "szenen": [{"nr", "datei", "atmo": "wind|hain|fels|wiese|stille|realitaet|rueckblende", "geraeusche": [{"art", "zeit", "staerke", "pan"}], "akkord": ["D3","A3","F4"], "musik": true}], "ton": {"lautheit": -16}}`.
Geräusche: herzschlag, orchesterschlag, trommel, gong, donner, explosion, wusch, ziing, glitzer, rascheln, rad, plopp, aufprall, klirren, wasser, kichern, zuendschnur (knisterndes Zischen; Drehbuch „SFX: Zündschnur“, keine sichtbare Schnur). Jedes Geräusch kann mit `"dauer"` (s) gekürzt werden, mit weichem Ende.

Neue Szenen-Optionen:

| Schlüssel | Wirkung |
|---|---|
| Figur `"ausschnitt": [x0, y0, x1, y1]`, `"hochrechnen": 3` | Teil einer Figur (Hand, Augen) für Nahaufnahmen; Lanczos-Hochrechnen und Nachschärfen. Den Ausschnitt so groß ins Bild setzen, dass seine Ränder außerhalb liegen. |
| Figur `"lider": {"y", "hoehe", "zu", "von", "bis"}` | Augen verengen: Lidband (Anteile des Figurbildes) wird über die Zeit gestaucht. |
| Effekt `{"art": "schrift", "text", "x", "y", "groesse", "farbe", "kontur", "von", "einblenden"}` | Titelschrift mit Kontur. |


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

## Ergänzungen (Korrekturrunde Block 01–03)
| Option | Wirkung |
|---|---|
| Figur `"additiv": true` (+ `"puls"` wie bei Ebenen oder `"staerke"`) | Die Figur wird als Licht aufaddiert statt deckend gelegt, z. B. `selin_ansicht1_v9_iris_leuchten.png` über dem Gesicht: nur die Iris leuchtet auf. |
| Figur `"smear": "streck"` | Gestreckte Smear-Form bei schnellen Wegen: Die Figur wird je nach Tempo bis zu 70 % länger und entsprechend schmaler, ohne Nachbilder. |
| Figur `"sichtbar": [von, bis]` | Figur nur in diesem Zeitfenster, z. B. für einen Wechsel der Blickrichtung beim Landen (zwei Einträge, einer gespiegelt). |
| Effekt `zeichnung` | Fertig gezogene Linien bleiben nach `bis` stehen. |
| Effekt `blitzstrahl` (`zeiten`, `x`, `x_ende`, `von_y`, `bis_y`, `kern`) | Blitz bis zum Einschlag: weißer Kern (`kern` px bei 1080), hellblaues Glühen, 1 Bild Weißblitz, 3 Bilder Nachglühen. |
| Untertitel-Standard | Inter SemiBold 46 px (bei 1080), Kontur 3 px, unten mittig, `"kursiv": true` für Off-Sätze. |
| Ton-Standard (ton.py) | Atmo über alle Schnitte auf gleichen Pegel, Bett, Musik und Geräusche −12 dB unter jedem Satz, lineare Normierung auf −16 LUFS, Limiter mit 4-fach Überabtastung (True Peak ≤ −1 dBTP nach AAC). |
| `block` → `ton_pruefung.json` | Misst LUFS, True Peak und die Absenkung je Satz bzw. Satzgruppe (Abstand < 1,5 s) gegen das Bett 0,6–1,6 s davor. |
| Figur `"wippen": {"hoehe": 0.012, "takt": 4, "von": 0, "bis": 99}` | Auf und Ab im Schritttakt (|sin|), auf Zweien; für Laufen und Hüpfen. |
| Figur `"folge": {"bilder": "pfad/e053_max_*.png", "auf": 2, "halten": {"5": 8}, "start": 0.0, "schleife": false}` | **Gezeichnete Bildfolge** (Qualitätsstandard v2): Schlüsselposen und Zwischenbilder als PNG-Folge statt Einzelbild. `bilder` ist ein Glob-Muster (sortiert) oder eine Liste. Jede Zeichnung steht `auf` Filmbilder (2 = Zweier, 12/s, für Action; 3 = Dreier, 8/s, für normale Bewegung). `halten` verlängert einzelne Zeichnungen (Index → Filmbilder), z. B. für Haltepunkte und Antizipation. Statt `auf`/`halten` geht auch das X-Sheet direkt: `"takte": [[index, filmbilder], ...]`. `start` (s) setzt den Beginn; davor steht die erste Zeichnung, danach die letzte, oder die Folge läuft in `schleife` (Laufzyklen, Glimmen). Die Zeichnungen wechseln bildgenau am Filmbild, unabhängig von `stufe`. Alle Bilder werden auf eine gemeinsame Leinwand gelegt, unten mittig. **Anlieferung daher mit gleicher Leinwand und Bodenlinie = Unterkante.** Alle übrigen Figurenschlüssel gelten weiter: `pos` (Mitte der Unterkante), `hoehe`, `tiefe` (Parallax), `spiegeln`, `cel`, `weg`, `wind`. `atmen` ist bei Folgen aus, die Bewegung ist gezeichnet. Der **Bodenschatten** (`schatten`, Standard 0,45) folgt den Füßen der aktuellen Zeichnung: Mitte und Breite kommen aus den untersten deckenden Pixeln. Hebt die Figur innerhalb der Leinwand ab, wird er kleiner und blasser und bleibt auf der Bodenlinie. |
| Figur `"licht": "auto"` oder `{"farbe": 0.18, "hell": 0.12, "verlauf": 0.12, "richtung": [x, y]}` | **Lichtangleichung an die Kulisse** (Standard v2, „eine Bildsprache“). Bei Zeichnungsfolgen ist sie standardmäßig an, bei anderen Figuren auf Wunsch; `false` schaltet sie aus. Gemessen wird pro Bild die Kulisse hinter und neben der Figur. Daraus übernimmt die Figur teilweise den Farbstich der Umgebung relativ zu Neutralgrau (`farbe`), ihre Eigenfarben bleiben erhalten. Die Helligkeit wird angenähert (`hell`, begrenzt auf ±25 %). Dazu kommt ein Licht-Schatten-Verlauf quer über die Figur (`verlauf`) aus der Lichtrichtung, die aus dem Helligkeitsgefälle der Kulisse geschätzt wird (oder `richtung`, Vektor zum Licht). Der Bodenschatten fällt vom Licht weg. Mit den Standardwerten bleibt die Abweichung zur Sheet-Farbe bei ΔE ≤ 6 (Test auf der goldenen Wiese: ΔE 0,7–4,6). |
| Ebene `"flattern": {"staerke": 3.0, "mass": 18, "takt": 1.3, "boe": 0.7, "richtung": 1, "maske": "gruen", "saat": 3}` | **Laub und Gras flattern** (Standard v2: Nebenbewegung als echte Ebenenbewegung). Ein animiertes, örtlich verschiedenes Verschiebungsfeld: glattes Zufallsfeld in Büschelgröße `mass` (px bei 1080) mit `takt` Schwingungen/s, dazu eine in Windrichtung durchlaufende Böe. Die Auslenkung beträgt `staerke` px. Die Maske beschränkt die Bewegung: `"gruen"` = Gras- und Laubtöne (Farbton 35–110°, gesättigt; Holz, Fels, Mauer und Himmel bleiben ruhig), `[y0, y1]` = Band als Bildanteil (z. B. nur die Krone), oder `"alle"`. Zwei Ebenen mit gleicher Größe, gleicher Maske und gleicher `saat` bewegen sich deckungsgleich, z. B. Baum und Beerenglanz. Die Bewegung läuft auf der Stufe (Zweier). Messung auf der Wiese mit fester Kamera: Bewegungsmaß im Median 19,7, Schwelle für „Standbild“ ist 3. |
| Effekt `druckwelle` mit `"gras": true` (Studio-Erweiterung) | Hinter dem Ring liegt das Gras nach außen umgelegt: ein helleres Band und radiale Halmstriche (`striche`, `gras_farbe`). |
| `python3 -m zeichenwerkstatt.effekte_kampf nah QUELLE x0 y0 x1 y1 FAKTOR AUS --cel` | Nahaufnahme im Cel-Look nach dem freigegebenen Verfahren `asset_werkstatt/nah_cel.py` (Box in Pixeln): entrauschen, flache Zelltöne, deckende Tusche. Für Augen-Nahaufnahmen (8, 47, 60a, 73). |
| Figur `"flackern": true` (mit `"additiv": true`) | Die Leuchtstärke springt auf der Stufe zufällig zwischen 55 und 100 %, z. B. für eine glimmende Zündschnur. |
| Ebene `"unschaerfe": 6` | Tiefenunschärfe für Hintergründe hinter Nahaufnahmen (Sigma in Bildpixeln, alpha-korrekt). |
