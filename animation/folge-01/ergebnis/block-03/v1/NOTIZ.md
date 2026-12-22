# Block 03 – Teil B 2 (Einst. 23–33 mit 27a) · v1

**Datei:** `block-03.mp4` · 1920×1080 · 24 fps · 53,0 s · 34,8 MB · ohne Sprechausgabe, Untertitel aktiv, Atmo, Geräusche und Musik; an den Satzstellen ist das Bett abgesenkt. Lautheit −17,3 LUFS.
**Szenen:** `szenen/block-03/` (e023–e033, e027a; Rigs für Max von hinten, Selin, Fenja, Cali im Profil). **Satzzeiten:** `zeiten.json`. **Keyframes:** `keyframes/`.

| Nr | Umsetzung |
|---|---|
| 23 | HG16 in Aufsicht: gemalter Staubboden mit eingeritztem Baum und zwei Pfeilen von rechts (`assets/hg/hg16_staubboden_plan.png`). Kamera schwenkt über den Plan. Max aus dem Off. |
| 24 | Eine Stockspitze zieht den dritten Pfeil um den Baum herum bis hinter ihn; die Linie wächst auf Zweien (neuer Effekt `zeichnung` mit `stock` und `pfeil`). „Und Selin …“, Trommelschlag bei 2,4 s, ohne Musik. |
| 25 | Max von hinten (Retusche) beugt sich zu Selin (Rig-Warp). Zu hören ist nur Wind, kein Untertitel. |
| 26 | Selin nah (Sheet-Ausschnitt, Schal vor dem Mund) nickt (Rig). Bei 2,0–2,7 s leuchten ihre orangen Augen kurz auf (zwei Lichtpunkte). |
| 27 | Max von hinten reißt den rechten Arm hoch (Rig-Warp, mit Speedlines und Wackler beim Ruck). „Donnersippe! Zum Baum!“ |
| 27a | HG24: Donnerfelsen bei Tag mit Look `sturm` (effekte_kampf), dunkler Himmel, zwei Blitzstrahlen (neuer Effekt `blitzstrahl`), das Banner knattert im starken Wind. Langsamer Zoom, Donner. |
| 28 | Fenja springt aus dem Vordergrund im Bogen auf den Stein (neuer Figurenweg `weg` mit `bogen`). Dazu Smear (zwei blasse Nachbilder) und Speedlines während des Sprungs. „Sie kommen!“ im Profil. |
| 29 | Über Calis Schulter (Rückansicht v8 groß links angeschnitten): Fenja auf dem Stein blickt nach rechts (Profil gespiegelt). |
| 30 | Cali von vorn, eng gefasst. Kapuzenschatten über Mund und Nase; die Schleuder liegt außerhalb des Bildes. |
| 31 | Fenja im Profil, das Ohr zuckt (Rig). **Die Arme sind nicht verschränkt** (Sheet-Pose) → GEMINI. |
| 32 | Cali im Profil (gespiegelt, blickt nach rechts), leichte Kopfbewegung per Rig, eng gefasst → GEMINI für eine echte Kopfdrehung. |
| 33 | Realitätsschnitt, 2 s: Siedlungsweg (`siedlung-hecke`, in Ebenen mit der Hecke vorn). Ein Fahrradhelm gleitet hinter der Hecke vorbei, nur der Helm ist sichtbar, kein Gesicht. Look `realitaet`, ohne Anime-Grading und ohne Korn. Fahrradgeräusch. |

## Werkstatt (neu)
- Effekt `zeichnung`: wachsende Linie mit Stockspitze und Pfeilspitze.
- Effekt `blitzstrahl`.
- Figurenweg `weg` mit Schlüsselpunkten, `bogen` und `linear`, dazu `smear`.
- Die Weiche auf `effekte_kampf.anwenden` für alle übrigen Effektarten ist eingebaut.

## Gemessen
Eigene Bilder je Einstellung (23 bis 33):

| Einst. | 23 | 24 | 25 | 26 | 27 | 27a | 28 | 29 | 30 | 31 | 32 | 33 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Eigene Bilder | 131/6 | 37/4 | 52/5 | 46/4 | 58/5 | 32/2 | 46/5 | 64/6 | 55/5 | 58/5 | 44/4 | 19/2 |

23 ist ein Schwenk, 27a ein Zoom mit Blitzen.

## Offen
- 27: Der Armwarp an der Rückansicht-Retusche ist grob → GEMINI.
- 31: Fenja hat die Arme nicht verschränkt.
- 25/27: Max' Rückansicht ist weiterhin die flache Retusche (wie Block 02).
