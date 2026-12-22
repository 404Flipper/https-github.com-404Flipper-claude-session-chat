# Asset-Bibliothek Folge 1

Hintergründe und Figurteile werden nur einmal gebaut und in allen Blöcken wiederverwendet. Pfade relativ zu `animation/folge-01/`.

## Hintergründe (HG)
| HG | Datei(en) | Herkunft |
|---|---|---|
| HG1/HG2 Hain | `kulissen-ebenen/hain-der-wacht_00.png` | Werkstatt-Malerei aus dem Prolog (3 Laubebenen, Stein, Lichtung rechts) |
| HG3 Alter Baum Totale | `kulissen-ebenen/alter-baum-totale_00_himmel-huegel.png`, `…_01_baum_v8.png`, `…_02_beeren-glanz_v8.png` | Prolog v8 (Konturregeln angewandt) |
| HG4/HG5/HG6 Baum nah | `kulissen-ebenen/vogelbeerbaum-nah_00_himmel.png`, `…_01_land.png` | `vogelbeerbaum-nah.jpg` |
| HG7–HG9 Niemandsland | `kulissen-ebenen/wiese-mauer-baum_00_himmel.png`, `…_01_land_v8.png`, `…_02_mauer.png` | `wiese-mauer-baum.jpg` |
| HG10 Donnerfelsen | `kulissen-ebenen/donnerfelsen_00_himmel_ohne_fels.png`, `…_05_fels_sauber.png`, `…_06_felsstueck_sauber.png` | Prolog v8 |
| HG12 Fokus | `assets/hg/hg12_fokus.png` | gemalter Farbverlauf (warm), dazu Effekt `speedlines` |

## Figurteile
| Datei | Inhalt |
|---|---|
| `assets/figurteile/beere_einzeln.png` | einzelne Vogelbeere aus dem Referenz-Büschel, mit Tuschekontur |
| `figuren/<name>/<name>_ansicht1.png`, `_ansicht2.png` | freigestellte Model-Sheet-Ansichten (Front, Profil) |
| `figuren/cali/cali_rueck34_v8.png` | Cali, Dreiviertel-Rückansicht (Retusche) |
| Nahaufnahmen (Hand, Augen) | über `"ausschnitt"` direkt aus den Sheet-Ansichten (Werkstatt) |
| HG16 Staubboden (Aufsicht) | `assets/hg/hg16_staubboden.png` | gemalt (Pinselstriche, Kiesel, Gras am Rand), 2400×1350 für Schwenks |
| HG11 Siedlungsweg | `referenzen/kulissen/siedlung-hecke.jpg` | Referenz direkt (Realitätslook über Effekt `look`) |
| HG24 Donnerfelsen im Sturm | HG10 + Effekt `look: sturm` + `blitzstrahl` | |
| `assets/figurteile/fahrradhelm.png` | Fahrradhelm für den Realitätsschnitt (33), nur der Helm über der Hecke | gezeichnet |
| `assets/figurteile/max_bueschel.png` | ein Beerenbüschel aus Max' Sheet | Ausschnitt |
| `figuren/max/max_rueck.png` | Max von hinten (Retusche, Notlösung → GEMINI) | Retusche |
| HG11 Ebenen | `kulissen-ebenen/siedlung-hecke_00_hinten.png`, `…_01_hecke-vorn.png` | Hecke als Vordergrund, damit der Helm dahinter vorbeifährt |
| HG16 mit Plan | `assets/hg/hg16_staubboden_plan.png` | Staubboden mit eingeritztem Baum und zwei Pfeilen von rechts (Einst. 23/24) |
| `assets/figurteile/grimm_schild_front.png` | Grimms runder Holzschild frontal (Planken, Eisenrand, Buckel) – Max lugt darüber (51/52), Beere prallt ab (50) | gezeichnet |
| `assets/figurteile/cali_wurfarm.png` | Calis Wurfarm (Ärmel, Faust mit Beere), Schulter in der Bildmitte, für `pendel.schluessel` | gezeichnet → GEMINI |
| HG22 Strom | `kulissen-ebenen/wiese-mauer-baum_03_strom.png` | Wasserfläche mit Trittsteinen über dem Graben (gleiche Box wie `…_01_land_v8`) | gemalt |

## Korrigierte Assets v9 (Asset-Werkstatt)

Neu gebaute Teile für die wiederkehrenden Befunde der Kontrolle (Block 01–05). Dateien unter `assets/korrigiert/`, Ebenen zusätzlich unter `kulissen-ebenen/…_v9.png`. Vergleichstafeln vorher/nachher (4-fach, Nearest Neighbor) unter `assets/korrigiert/pruefung/`. Skripte: `animation/werkzeuge/asset_werkstatt/` (Aufruf aus `animation/werkzeuge/`).

| Asset | Datei | Zweck | Einstellungen | Einbau | Status |
|---|---|---|---|---|---|
| E | `assets/korrigiert/cali_hand_beere.png` (596×780) | Calis rechte Faust mit Beere: Schleudergriff/Hakenlinie entfernt, geschlossene Faust, Beere zwischen Daumen und Zeigefinger, Tuschekontur, Alpha hart ohne Saum | 6, 39, 71 (auch 48 als Hand am Wurfarm) | Ersetzt `cali_ansicht1.png` + `"ausschnitt": [0.62,0.46,1.0,0.7]` + `"hochrechnen"`: gleiches Seitenverhältnis, also `pos`/`hoehe` unverändert lassen, `ausschnitt` und `hochrechnen` streichen. Die eigene Figur `beere_einzeln.png` entfällt (Beere ist in der Hand). | fertig |
| A | `assets/korrigiert/cali_front_kapuze_v9.png` (782×1626, 2-fach) | Cali von vorn mit Kapuzenschatten: deckend #BD9280 (Hautton eine Stufe dunkler), nur unter den Augen über Nase, Mund und Hals; Oberkante als Bogen parallel zur Kapuzenöffnung; reicht bis an die Gesichtskontur (kein heller Wangenstreifen); Iris grau wie im Sheet cali.png. Ohne Schleuder: links der Robe alles transparent, Robenkante als durchgehende Tuschelinie, Holzreste mit Robengrau + Faltenlinie geschlossen, Hand als geschlossene Faust | 18, 30, 46 (alle Cali-von-vorn mit Text) | `bild` ersetzen; `flaechenschatten`, `ausblenden` und `umfaerben` streichen. Rig-Stifte und `pos`/`hoehe` gelten weiter (Anteile). | fertig |
| A | `assets/korrigiert/cali_front_v9.png` (782×1626) | wie oben, aber Gesicht ohne Schatten (für stumme Einstellungen und Augen-Nahaufnahmen) | 8, 47, 60a, 73 (Augen), alle Front-Totalen | wie oben | fertig |
| A2 v4 | `assets/korrigiert/cali_profil_v9.png` (582×1630) | Cali im Profil ohne Schleuder; Hüfte neu gemalt (v4: Robe rechts der Faust als Freiform unter der Ärmelkontur mit Schattenstufe und schrägen Falten; Robeninnenkante und Beutelkante ohne Stufe; v3: flache Zelltöne mit Schattenstufe und kurzen ungerichteten Tupfen statt Streifen; Gürtelriemen läuft aus dem Original bis kurz über den Saum; Robe rechts der Faust gemalt mit Ärmelschatten und zwei Faltenbahnen): Robenkante mit Tusche-Innenkante, Tunika bis zum ausgefransten Saum mit Schattenstufe, zwei Falten, Gürtelende mit runder Spitze, Beutelboden; Hose mit Vorderkante, drei Falten, Schattenstufe; Faust leer und geschlossen (Originalhaut, Kontur an der echten Kante), Griffende durch Robenfalten ersetzt. Papierweiß zwischen den Stiefeln transparent. | 32, 38, 48 und alle Profile | `bild` ersetzen (mit `spiegeln` wie bisher) | fertig (v4) |
| C | `assets/korrigiert/max_rueck_v9.png` (806×1666, Anteile wie max_ansicht1) | Max von hinten, als Rücken neu gemalt (flache Zelltöne, warme Tusche): runder Haarschopf in Sheet-Haarfarbe, Tolle nach hinten, 8 Strähnen, gezackte Schattenstufe, Nackenspitzen; Ohren von hinten; keine Wange, keine Bemalung. Westenrücken mit Naht und Flickstichen. Gürtel ohne Schnalle, nur zwei Büschel seitlich. Fäuste von hinten ohne Daumen. Stiefel mit Fersen (Absatz, Rückennaht, Schlaufe). Kein Papierweiß. | 15, 22, 25, 27, 35, 53, 68, 83 | `bild` ersetzen, `variante` normal (kein `rueck`). | fertig |
| C | `assets/korrigiert/max_rueck_v9_ohne_rarm.png` (806×1666) + `max_rueck_v9_rarm.png` / `max_rueck_v9_rarm_bueschel.png` (1480×1480, Drehpunkt in der Mitte) | Rechter Arm als eigenes Pendel-Teil: runde Schulterkappe (Körper und Arm identisch, keine Doppelkante), weiter Ärmel mit Falten, Ellbogenknick mit Falte, Faust von hinten ohne Daumen; Variante mit Büschel in der Faust. Leinwand reicht für jeden Winkel. Prüfung bei 0/45/90/135/150°: `pruefung/C_max_arm_pendel_pruefung.png`. | 27, 53, 74 | Körper: `pos` [X, Y], `hoehe` h. Arm als zweite Figur davor (tiefe +0.001): `hoehe` = 0.8884·h, `pos` = [X + 0.0564·h, Y − 0.2797·h] (Bild 16:9), `"pendel": {"punkt": [0.5, 0.5], "schluessel": [[t, Winkel], …]}`; positive Winkel heben den Arm nach außen/oben, 150° ≈ über dem Kopf. Kein Ellbogen-Pendel (die Werkstatt kann keine Kette, siehe Meldung an Zid). | fertig |
| C | `assets/korrigiert/max_rueck_v9_5bueschel.png`, `…_5bueschel_ohne_rarm.png`, `max_rueck_v9_4bueschel.png`, `…_4bueschel_ohne_rarm.png` | Max von hinten mit genau 5 bzw. 4 zählbaren Büscheln: 3 am Gürtel zwischen den Armen, 2 bzw. 1 versetzt tiefer an kurzen Schnüren; 15 % kleiner, keines verdeckt, Abstand ≥ ½ Büschelbreite. 5: Einst. 53–74 (5 am Gürtel, +1 in der Faust vor dem Wurf in 53); 4: ab Einst. 75 | 53–74 (5), ab 75 (4) | wie oben (Arm-Teil gleich) | fertig |
| C | `assets/korrigiert/max_rueck_silhouette_v9.png` (+24 px Rand) | Silhouetten-Fassung (Werkstatt `silhouette_muster`, Licht von links oben, kein Saum unten) als Alternative gegen hellen Himmel | wahlweise 15, 22, 27 | `bild` ersetzen; Rand 24 px bei `hoehe` berücksichtigen | fertig |
| D | `kulissen-ebenen/donnerfelsen_05_fels_v9.png` (1392×810, gleiche Box `[0.275, 0.5667, 1.0, 1.3167]`) | HG10 Fels-Ebene auf Basis der Studio-Fassung af4a89c (Gratlinie bleibt): links kein Schleier und keine Alpha-Stufe mehr; das ferne Plateau fällt bei x≈330 als gemalte Hügelflanke mit Tuschelinie nach links unten ab, darunter deckendes Gras (entlang der Hangneigung fortgesetzt), darüber Alpha 0. Halbtransparenz nur an der Kontur. Funktioniert vor Blau (Tag) und Gold (Prolog). | Prolog 5, 7, 12, 15, 20, 21, 22, 25, 26, 27, 27a, 35, 82, 83 | `bild` ersetzen, sonst nichts ändern | fertig |
| D | `kulissen-ebenen/donnerfelsen_05_fels_v9_fusslinie.json` | Fußlinie auf dem Grasrücken des Felsens (+8 px): `ebene_px` und `bild` (Bildanteile bei Zoom 1 für die Box oben). Figuren mit `pos`-y auf der Linie, `tiefe` 0.61. | wie oben | Werte ablesen | fertig |
| B | `assets/korrigiert/selin_ansicht1_v9.png` (648×1900), `selin_ansicht2_v9.png` (448×1896) | Selin: Haut im Lila des Sheets (Farbton unverändert, Sättigung ×1,5, nie gesenkt), Iris #E8892A mit Schattenstufe #A85A18 unter dem Lid, dunkle Pupille, weißer Glanzpunkt | 21, 22, 25, 26, 35, 85, 86 | `bild` ersetzen; keine `umfaerben`/`flaechenschatten` mehr nötig | fertig |
| B | `…_v9_iris_maske.png`, `…_v9_iris_leuchten.png` (gleiche Leinwand wie die Figur) | Maske: weiß mit Alpha = Iris. Leuchten: Iris in hellem Orange #FFC46E, 1 px weich – additiv über die Figur legen, Stärke über die Zeit (Aufleuchten Einst. 26, 0,7 s), wirkt nur auf die Iris | 26, 85, 86 | als zweite Figur mit gleichem `pos`/`hoehe`/`tiefe`+0.001; additiv braucht eine Werkstatt-Option (an Zid gemeldet) | fertig |
| B | `assets/korrigiert/selin_ansicht1_schatten_v9.png`, `selin_ansicht2_schatten_v9.png` | „Im Schatten“: flache Schattenstufe über die ganze Figur (Helligkeit ×0,62, Farbton und Sättigung bleiben, Lila minimal kräftiger), Iris bleibt hell | 21, 22, 25 | `bild` ersetzen | fertig |
| F | `kulissen-ebenen/wiese-mauer-baum_01_land_v9.png` (1024×1024, gleiche Box) | HG7/HG8/HG9 Land ohne den dunklen, verwischten Block links (alte Unterlage der Mauer): Wiese (aus sauberer Wiese, ohne Stein/Pfosten, Ton zeilenweise an den Tiefenverlauf angeglichen) und dunkles Fußgras mit gewellter Grenze wie die alte Schattenkante; auch unter dem Fußabdruck der Mauer gefüllt, damit Parallaxe nichts aufdeckt | 36, 37, 43, 44, 44a, 44b, 50, 51, 52, 53, 55a, 67–70, 74, 76, 77 | `bild` ersetzen | fertig |
| F | `kulissen-ebenen/wiese-mauer-baum_02_mauer_v9.png` | Mauer ohne Wiesenkeil über den Steinen und ohne Halbtransparenz an der alten Schnittkante; Unterkante mit kleinen Halmzacken statt Gerade, rechtes Ende läuft schräg aus | 36, 37 (HG9), HG7 wo die Mauer vorkommt | `bild` ersetzen (`alpha_einziehen` darf bleiben) | fertig |
