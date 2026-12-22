# Asset-Abnahme B – Selin (lila Haut, orange Iris, Schattenfassung)

Geprüft: `selin_ansicht{1,2}_v9.png`, `_iris_maske`, `_iris_leuchten`, `selin_ansicht{1,2}_schatten_v9.png` (Branch `claude/beerenkrieg-assets`, Commit d0d0181) und die Tafeln B. Den Maskenumriss habe ich 6-fach ohne Glättung über das Asset gelegt (`B_iris_maske_ansicht*_6fach.png`, cyan = Maskenkante).

| Punkt | Ergebnis |
|---|---|
| Haut lila | **OK**: klar lila, Farbton wie im Sheet. Die Sättigung ×1,5 ist **nicht zu grell**, liegt näher am Sheet-Eindruck als die vorher ausgewaschene Fassung. |
| Iris | **OK**: #E8892A mit Schattenstufe, dunkle Pupille, weißer Glanzpunkt; sofort orange lesbar (vorher blassgrau) |
| Kontur | sauber, keine Säume; Haare und Schal unverändert |
| Schattenfassung | **OK**: Helligkeit gesenkt ohne Entsättigung, die Haut bleibt lila. Die Iris bleibt hell und leuchtet aus dem Schatten, das passt zu „Selin im Schatten“. Die weißen Haare werden im Schatten grau; das ist physikalisch richtig. |
| Iris-Maske | **deckt sich**: Die Maskenkante liegt in beiden Ansichten auf dem Irisrand, die Pupille ist eingeschlossen. In Ansicht 1 gibt es über dem rechten Auge eine winzige Insel (≈ 2×4 px) außerhalb der Iris, das ist ein Kann. |

Sollte (für 86): Der Irisrand ist pixelgenau hart (Treppen von 1 px). In den Totalen fällt das nicht auf. In **86 (Standbild Selins Augen, stark vergrößert)** werden die Treppen sichtbar. Für 86 die Iris in voller Auflösung neu zeichnen (oder mit 1 px Kantenglättung) und nicht das Sheet-Asset hochskalieren. Gleiches gilt für den Glanzpunkt.

Kann: die Insel in der Maske von Ansicht 1 entfernen.

**Urteil: ABGENOMMEN** für 21, 22, 25 (Schatten), 26 (Aufleuchten über `_iris_leuchten`, nur die Iris), 35, 85. Für 86 mit der Sollte-Auflage zur Irisauflösung.
