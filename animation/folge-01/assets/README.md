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
