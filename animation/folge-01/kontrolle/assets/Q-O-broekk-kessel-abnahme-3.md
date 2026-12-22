# Asset-Abnahme Q v3 und O v3

Geprüft: Branch `claude/beerenkrieg-assets`, Commit a93eca9. Alle Bilder auf Blau #6E96C8, 2- bis 4-fach ohne Glättung. Bilder: `Q3_ellbogen_2fach.png`, `O3_henkel_3fach.png`, `O3_kessel42_haufen_3fach.png`.

## Q v3 (`broekk_ansicht1_haengend_v9`, Hände hinter dem Rücken)

Die Idee, die Hände hinter den Rücken zu legen, halte ich für richtig. Die Umsetzung trägt sie aber nicht.

| Frage | Befund | Urteil |
|---|---|---|
| Liest sich die Haltung eindeutig? | In der Totale nur halb. Unter dem Umschlag hängen zwei flache, hautfarbene Lappen schräg nach innen. Man erkennt eher abgeschnittene Arme als Hände, die hinter dem Rücken liegen. | Mangel |
| Kerbe, Streifen | Am äußeren Rand liegt zwischen Umschlag und Unterarm beidseitig ein **blauer Keil** (links ca. x 25–35, y 760–830). Die Tuschelinien der Umschlag-Unterkante laufen **seitlich über den Arm hinaus ins Leere**. Innen sitzt ein dunkleres, hart abgesetztes **Hautdreieck**. | Mangel |
| Vektor-Look | Die Unterarme sind **einfarbige Polygone mit gleich dicker, gerader Vektorlinie** und knickigem Unterrand. Das passt nicht zur Sheet-Tusche. | Mangel |
| Sheet-Treue Rumpf | Gesicht, Bart, Schürze, Hose und Stiefel entsprechen dem Sheet. Zwischen den Trägern unter dem Kragen ist das Hemd aber eine **Facetten-Collage aus Dreiecken** mit Stern-Naht (ca. x 400–580, y 600–900). Das Sheet zeigt dort glatten Stoff. | Mangel |

**Urteil Q v3: NICHT ABGENOMMEN.**

## O v3

| Auflage | Ist v3 | Urteil |
|---|---|---|
| 9a Splitter über der Öffnung entfernen | weg | erfüllt |
| 9b Blauen Schlitz schließen | geschlossen | erfüllt |
| 9c Henkel in Ösen | Jeder Ring hängt an einem **dünnen, geraden, gold-schwarzen Draht**, der waagerecht aus dem Rand ragt; darüber sitzt ein schwarzer Punkt. Das ist keine Öse, sondern ein Vektorstrich. Der Ring schwebt weiterhin neben dem Kessel. | Mangel |
| 10 Haufen aus 42 neu, Alpha 255, keine Streifen | Keine Streifen und keine Löcher mehr. Die neuen Beeren sind aber **identische, geklonte Kugeln** gleicher Größe mit Glanzrand und Rasterkaro-Füllung (Clip-Art-Look). Darunter liegen die gemalten Beeren aus dem Sheet: ein klarer Stilbruch. Am Rand sitzen schwarze Kleckse. | Mangel |
| README-Maße | 650×526 und 650×618 stimmen | erfüllt |

**Urteil O v3:**
- `kessel_v9`: ABGENOMMEN mit Auflage (nur Henkel).
- `kessel_42_v9`: NICHT ABGENOMMEN.

## Anweisungen an die Asset-Werkstatt

### Q

12. Die Unterarme nicht als Lappen malen, sondern **verkürzt**: Unter jedem Umschlag nur ein kurzes Stück, das nach hinten-innen hinter der Hüfte verschwindet.
    - Haut mit einer Schattenstufe.
    - Die Kontur mit Tusche in wechselnder Stärke, wie im Sheet.
    - Das Ende verdeckt der Rumpf, nicht der Bildrand der Ebene.
    - Keine Linie außerhalb der Arm-Silhouette, kein blauer Keil.
    - Erkennbar soll sein: Ellbogen leicht nach außen, Unterarm nach hinten.
13. Das Hemd zwischen den Trägern aus dem Sheet übernehmen (wie in `broekk_ansicht1_ohne_kessel_v9`), ohne Facetten und Stern-Naht.
14. Prüfung 4-fach an beiden Ellbogen und der Brust. Zusätzlich die ganze Figur auf ⅓ Bildhöhe verkleinert: Liest sich „Hände auf dem Rücken“?

### O

15. Henkel: Draht und Punkt entfernen. Am Rand je eine kleine gemalte Öse (Kesselstruktur, Tuschelinie) direkt unter der Randwulst setzen, den Ring **durch** die Öse hängen (Überlappung, keine Lücke).
16. `kessel_42`:
    - Statt geklonter Kugeln die gemalten Beeren aus `kessel_v9` verwenden: 6–10 verschiedene Ausschnitte, Größe ±20 % variieren, drehen und spiegeln.
    - Den Haufen von unten nach oben dichter und dunkler stapeln (eine Schattenstufe zwischen den Lagen).
    - Kein Glanzrand, kein Rasterkaro, keine schwarzen Kleckse.
    - Prüfung 3-fach neben `kessel_v9`: Gleicher Beeren-Stil?
