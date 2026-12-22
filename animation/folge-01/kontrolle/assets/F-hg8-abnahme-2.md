# Asset-Abnahme F v2 – HG8/HG9

Geprüft: Land- und Mauer-Ebene (Commits 7032251 und a117b79). Land allein auf Blau, 2-fach; Mauer mit Box [-0,0625; 0; 1; 1] bei +50, 0 und −50 px, Ausschnitt 3-fach ohne Glättung. Bilder: `F2_*`.

| Punkt | Ergebnis |
|---|---|
| 1 Land: Spiegelmuster, Sägezahn, Naht | **erledigt**: Die Fläche liest sich als Wiese mit Steinen, Gras und einzelnen Beeren, **kein Tupfteppich** und keine Wiederholung. Die Oberkante zeigt einzelne Halme statt Sägezahn, eine Naht ist nicht zu sehen. Der Himmelstreifen ist auf Alpha 0 gesetzt. |
| 2 Mauer bei +50 px | **nicht erledigt**: Die Erweiterung ist **angesetzt, nicht eingemalt**. An der Ansatzstelle (Ebene x≈64) liegt eine **senkrechte Stufe im oberen Mauerprofil** mit hellem Dreieck (Wiese scheint durch). Darunter sitzt mitten in der Mauer ein **eingefügtes Grasbüschel mit harter waagerechter Unterkante**, und darunter haben die Steine einen **gelben Lichtsaum** (Rest der Freistellung). Bild `F2_mauer_plus50_3fach.png`. |
| 2 Mauer bei 0 / −50 px | sauber, die Erweiterung liegt außerhalb des Bildes |
| 3 Mauer-Unterkante | OK |

**Urteil F v2: NICHT ABGENOMMEN**, wegen Punkt 2. Land ist abgenommen.

Anweisungen an die Asset-Werkstatt:
1. Die 64-px-Erweiterung der Mauer neu machen. Steinreihen aus der Mauer selbst fortsetzen (gleiche Höhe, gleiche Fugenlinien), die Oberkante als durchgehende, nach links ansteigende Linie ohne Stufe, kein heller Spalt.
2. Das Grasbüschel in der Mauer und den gelben Saum an den Steinen darunter entfernen.
3. Prüfung: Mauer bei +50 px, 3-fach, keine senkrechte Stufe, kein Fremdkörper, kein Saum.
4. Alternative ohne Nacharbeit: In allen Szenen den Mauerversatz nach rechts auf ≤ 0 begrenzen. Dann wäre F sofort abnehmbar.
