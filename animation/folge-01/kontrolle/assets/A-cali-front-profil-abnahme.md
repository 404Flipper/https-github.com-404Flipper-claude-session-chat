# Asset-Abnahme A / A2 – Cali von vorn und im Profil

Geprüft: `assets/korrigiert/cali_front_kapuze_v9.png`, `cali_front_v9.png` (je 782×1626) und `cali_profil_v9.png` (582×1630), Branch `claude/beerenkrieg-assets`, Commit 335868e, dazu die Tafeln A und A2. Die Assets lagen auf Magenta, Ausschnitte 2- bis 4-fach ohne Glättung. Bilder: `A_schattenkante_4fach.png`, `A2_huefte_2fach.png`, `A2_stiefel_papierweiss_2fach.png`.

## A – Cali von vorn (mit und ohne Kapuzenschatten)

| Punkt | Ergebnis |
|---|---|
| Augen | frei und grün, Glanzpunkt erhalten |
| Kapuzenschatten | deckend #BD9280 über Nase und Mund bis zum Hals, keine durchscheinenden Linien, kein heller Wangenstreifen |
| Robe links und Faust | keine Kerbe, Faust geschlossen mit Tuschelinie |
| Schleuder | ganz entfernt (Holz, Messing, Riemen) |
| Kontur | harte Alpha-Kante (0,38 % halbtransparent), kein Saum |
| Papierweiß | 75 Pixel über 240, das sind die Glanzpunkte der Augen |

Kann: Die Oberkante des Schattens zeigt bei 4-fach noch leichte Treppen. Eine Glättung um 1 px würde genügen.

**Urteil A: ABGENOMMEN** (für 8, 18, 30, 46, 47, 60a, 73 und die Totalen).

## A2 – Cali im Profil

| Punkt | Ergebnis |
|---|---|
| Schleuder | entfernt, aber Reste: ein kleiner heller Holzsplitter mittig über der Hüfte und Linienstücke |
| Aufgefüllte Fläche Hüfte | **fleckig**: flache Blöcke in Dunkelgrau und Braun mit geraden Schnittkanten und Treppen, eine lange dünne Diagonallinie quer über die Fläche, mehrere lose senkrechte Linienstücke. Tunika, Hose und Robe sind nicht als Stoff lesbar (`A2_huefte_2fach.png`). |
| Faust | hält jetzt nichts mehr; links neben der Faust läuft eine lose senkrechte Linie durch die Fläche, rechts davon ein verwaschener Rest des Griffendes |
| Papierweiß | **zwischen den Stiefeln** ein weißer Keil (x≈255–285, y≈1370–1520, gut 500 Pixel über 240) (`A2_stiefel_papierweiss_2fach.png`) |
| Kontur sonst | sauber |

**Urteil A2: NICHT ABGENOMMEN.**

Anweisungen an die Asset-Werkstatt:
1. Hüftbereich (ca. x 60–300, y 860–1080) neu malen statt flach auffüllen. Die Tunika (dunkelblau) endet am Gürtel. Darunter folgt die Hose (olivbraun) mit 2–3 Faltenlinien, darüber fällt die Robe mit ihrer Kante. Jede Fläche bekommt eine Schattenstufe und eine geschlossene Tuschelinie, ohne gerade Schnittkanten und ohne lose Linienstücke.
2. Die lange Diagonallinie und alle losen senkrechten Linien entfernen, ebenso den hellen Splitter.
3. Faust als leere, geschlossene Faust zeichnen (Finger eingerollt, eine Fingerlinie mehr). Die lose Linie links und den Griffrest rechts übermalen.
4. Papierweiß zwischen den Stiefeln transparent machen (farbe_ausbluten, alpha_einziehen 2 px).
5. Prüfung: Hüfte 4-fach ohne Glättung: keine Fläche ohne Struktur über 40×40 px, keine Linie, die nirgends hinführt. Zwischen den Stiefeln kein Pixel über 240.

## Nachtrag: Iris grau (Commit 2496a95)

Geprüft wurde nur die Iris von `cali_front_kapuze_v9.png` und `cali_front_v9.png` gegen `cali.png` (Tafel `A_iris_grau_tafel.png`). Die Iris ist grau mit Glanzpunkt wie im Sheet, im Augenbereich gibt es 0 grüne Pixel, keine grüne Randlinie bleibt. Der Rest des Assets ist unverändert.

**Iris: ABGENOMMEN.** Gilt nach der vorläufigen Entscheidung „grau“ (c6884f1/eafc3de), Phils Bestätigung steht aus.
