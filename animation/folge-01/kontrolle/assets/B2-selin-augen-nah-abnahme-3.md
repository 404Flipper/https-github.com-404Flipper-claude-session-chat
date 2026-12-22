# Asset-Abnahme B2 v3 – Selins Augen nah (Cel-Look)

Geprüft: `selin_augen_nah_v9.png` (Commit 3394909). Bilder: `B2v3_halb.png`, `B2v3_auge_4fach.png`.

| Punkt aus v2 | Status |
|---|---|
| 1 Entrauschen | **erledigt**: keine Krümel, keine Ringe |
| 2 Haut in Zelltönen | **erledigt**: 3 saubere Töne, keine Inseln, liest sich als Cel-Haut |
| 3 Tusche als eigene Ebene | **erledigt**: deckend und scharf. Die Linien sind kräftiger als im Sheet, das passt zum 90er-Standbild. |
| 4 Sommersprossen | entfallen; vertretbar im Cel-Look |
| 5 Iris mit Kante | **erledigt** |
| 6 Vergleich zu 85 | Cel-Look mit Sheet-Zügen; als dramatisches Standbild nach 85 stimmig |

Neu, noch offen (Sollte):
- **Die Iris liegt über dem Oberlid.** Beide Iriskreise sind vollständig sichtbar und überdecken die obere Lidlinie bzw. das Augenweiß am Lidrand. Im Anime schneidet das Oberlid die Iris oben ab. So wirkt sie aufgeklebt.
- **Augenweiß und Unterlid:** Unter beiden Iriden liegen graue Stufenflächen mit treppigem Rand (Augenweiß → Grau → Lila), die wie Rückstände wirken. Die untere Lidlinie fehlt.
- **Haare:** Zwischen den weißen Strähnen liegen graue Flecken in 2–3 Stufen. In der Halbtotale ist das unkritisch, als Standbild unruhig.

**Urteil B2 v3: NICHT ABGENOMMEN – kleine Nacharbeit.** Das **Verfahren `nah_cel` ist als `--cel` für Nahaufnahmen freigegeben**, mit zwei festen Regeln:
1. Eingesetzte Teile (Iris, Glanz) werden mit der Augenmaske auf das Augenweiß beschnitten. Das Oberlid liegt immer darüber.
2. Nach der Tonreduktion werden Flächen unter 400 px² in **allen** Bereichen (Haut, Augenweiß, Haare) mit der Nachbarfarbe zusammengelegt.

Anweisungen für B2 v4:
1. Iris an der Oberlidlinie abschneiden (oberes Viertel bis Drittel verdeckt), Glanzpunkt bleibt sichtbar.
2. Unter der Iris: Augenweiß bis zur unteren Lidlinie, darunter genau eine Schattenstufe; die untere Lidlinie als dünne Tuschelinie aus dem Sheet.
3. Haare: Grau auf eine einzige Schattenstufe reduzieren.
4. Prüfung: Augen 4-fach, Iris unter dem Lid, keine Treppenflächen.
