# Block 02 – Teil B 1 (Einst. 11–22) · v1

**Datei:** `block-02.mp4` · 1920×1080 · 24 fps · 60,0 s · ohne Sprechausgabe, Untertitel aktiv, Atmo, Geräusche und Musik; an den Satzstellen sind Bett und Musik abgesenkt. Lautheit −16,5 LUFS.
**Szenen:** `szenen/block-02/` (e011–e022, Rigs `rig_toni_profil.json`, `rig_pip_profil.json`, `rig_grimm_profil.json`). **Satzzeiten:** `zeiten.json`. **Keyframes:** `keyframes/`.
**Licht:** Teil B ist warm-neutral (`waerme 0.9`). HG10 bei Tag besteht aus dem Wiesenhimmel und dem Referenzfels (aufgehellt).

| Nr | Umsetzung | Synchro |
|---|---|---|
| 11 | Brökk im Profil (Sheet) mit dem Kessel voller Beeren im Hain. Eine Beere rollt am Boden nach rechts (auf Zweien). **Kniet nicht**, er steht wie im Sheet → GEMINI. | Profil, roter Bart über dem Mund |
| 12 | Max' Gürtel in Nahaufnahme, Kopf außerhalb. **6 Büschel:** 4 aus dem Sheet und 2 als Kopien aus dem Sheet eingesetzt (`assets/figurteile/max_bueschel.png`). | Mund nicht im Bild |
| 13 | Pip im Profil, **Trank von Lila auf Orange umgefärbt** (neue Option `umfaerben`), zwei Glitzer mit Glöckchen. | Profil |
| 14 | HG15: Fuß des Felsens mit Gestrüpp (Ausschnitt aus `wiese-mauer-baum`). Toni im Profil auf dem Stein, Kichern am Ende. **Kniet nicht, keine Rute** → GEMINI. | Profil, klein |
| 15 | Max von hinten (Rückansicht als Retusche: `figuren/max/max_rueck.png`), ohne Kopfdrehung → GEMINI. | von hinten |
| 16 | Toni wie 14; die Ohren senken sich über einen Rig-Warp (in dieser Totale nur klein sichtbar). | – |
| 17 | Pip im Profil blickt hoch, blinzelt einmal (Lider-Warp bei 2,0 s). | Profil |
| 18 | Cali von vorn, **Kapuzenschatten als flache Schattenfläche über Mund und Nase** (neue Option `flaechenschatten`). **Schleuder ausgeblendet** (Option `ausblenden`). | Mund im Schatten |
| 19 | Pip senkt den Kopf (Rig-Warp), Fläschchen klirren. Danach „Früher.“ von Cali aus dem Off (kursiv). | Profil |
| 20 | Grimm im Profil mit dem runden Holzschild, das Ohr zuckt (Rig). Max aus dem Off, dann Grimms „Hm.“ | Profil |
| 21 | Selin im Profil, gespiegelt, sodass sie nach links blickt. Im Schatten, Schal vor dem Mund. | Schal |
| 22 | Max von hinten (Retusche) vorn rechts, Selin klein vor ihm im Schatten. | von hinten |

## Werkstatt (neu)
- `umfaerben`: Farbton in einem Bereich der Figur ändern.
- `flaechenschatten`: flache Schattenellipse auf der Figur.
- `ausblenden`: Requisiten aus der Figur nehmen.
- **Fehlerbehebung:** Figurenwege (`pos` als Spur) laufen jetzt auf der Stufe, vorher mit 24 fps. Die rollende Beere in 11 kommt damit auf 72 eigene Bilder in 6 s, also 12/s.

## Gemessen
Eigene Bilder je Einstellung (11 bis 22):

| Einst. | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Eigene Bilder | 72/6 | 77/5 | 51/5 | 32/5 | 39/4 | 29/4 | 51/5 | 54/5 | 60/6 | 55/5 | 50/5 | 51/5 |

12 ist eine Kamerafahrt (Zoom).

## Offen
- Die Rückansicht von Max ist eine grobe Retusche: Hinterkopf als flache Haarfläche, Weste als flache Fläche. → GEMINI.
- Knien (Brökk 11, Toni 14), Tonis Rute und Max' halbe Kopfdrehung (15) gibt es nicht ohne neue Zeichnung. → GEMINI.
- In 14 und 16 ist Toni sehr klein (HG15 als Totale); das Ohrensenken ist kaum zu sehen.
