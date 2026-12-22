# Nachprüfung Konturen – Prolog v9 · und Asset D (HG10-Fels)

Geprüft: `ergebnis/v9/beerenkrieg-f01-prolog-v9.mp4` (Commit af4a89c), nur die Befunde aus `v8-konturen-bericht.md`, eigene Ausschnitte 4-fach ohne Glättung (`v9-konturen/`). Außerdem `kulissen-ebenen/donnerfelsen_05_fels_sauber.png` als Asset D.

## Prolog v9

| Befund | Status | Befund v9 |
|---|---|---|
| N1 Teller unter dem Baum | **erledigt** | Die Wurzeln laufen ins Gras, keine Scheibe, keine senkrechten Enden. Der Baum steht auf dem Hügel und schwebt nicht. |
| N2 Stufe im Höhenzug (E5) | **erledigt** | Durchgehende, leicht gewellte Linie, keine Stufe (24,5 s, x 710–910). |
| 1 Kronenrand links | **erledigt** | Keine waagerechten Schlieren mehr. Der Rand ist mit runden Laubbüscheln geschlossen; etwas gleichförmig, aber sauber. |
| 3 Pfahlkopf | **erledigt** | Eine Kontur. Die linke Kante ist leicht gestrichelt, das ist ein Kann-Punkt. |
| 5 Stiel | **unverändert, Kann** | Gerade Linie, jetzt grünlich. Ohne Bedingung. |
| Untertitel-Standard | OK | Inter SemiBold 46 px mit Kontur, unten mittig |
| Ton | OK | −16,1 LUFS, Spitze −1,4 dBFS |

**Prolog v9: FREIGABE.**

## Asset D – donnerfelsen_05_fels_sauber.png (1392×810)

Ich habe das Asset auf Blau gelegt, um HG10 bei Tag nachzustellen (wie in Block 02/03/04). Bild `assets/D_fels_auf_blau.png`.

| Punkt | Ergebnis |
|---|---|
| Gratlinie | durchgehend, gewellt, sauber |
| Rechteck / heller Block | **vorhanden**: Links (x 0–≈330) liegt ein halbtransparenter Block mit **harter waagerechter Oberkante bei y≈360**: Das Alpha springt von 0 auf 60. Er läuft nach rechts weich aus (Alpha 0 → 226 über x 0–360). Vor dem goldenen Abendhimmel des Prologs fällt er kaum auf. **Vor blauem Taghimmel ist er ein graues Rechteck**, genau der „helle Block“ aus Block 02 Befund 8. |
| Ferne Ebene oben links | ebenfalls weich ausgeblendet (x 200–400, y 250–300), vor Blau als grauer Schleier zu sehen |

**Asset D: NICHT ABGENOMMEN** (für HG10 bei Tag). Für den Prolog (Abendhimmel) ist es ausreichend.

Anweisungen an die Asset-Werkstatt:
1. Den linken Bereich x 0–≈400 nicht halbtransparent ausblenden. Entweder deckend bis zum Bildrand malen (Ebene, Höhenzug und Gras fortsetzen) oder ganz transparent mit einer gemalten Abschlusskante (Hügelkontur mit Tuschelinie). Kein Alpha zwischen 1 und 254 auf Flächen über 20×20 px, außer an der Kontur (≤ 3 px).
2. Die harte Alpha-Stufe bei y≈360 entfernen.
3. Prüfung: Asset auf Blau #6E96C8 und auf Gold #E8C890 legen. Vor beiden kein Rechteck und kein Schleier, die Gratlinie durchgehend.
