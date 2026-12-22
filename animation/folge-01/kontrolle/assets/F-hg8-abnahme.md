# Asset-Abnahme F – HG8/HG9 (Wiese, Mauer)

Geprüft: `wiese-mauer-baum_01_land_v9.png` und `wiese-mauer-baum_02_mauer_v9.png` (je 1024², Branch `claude/beerenkrieg-assets`, Commit 1f90595). Die Land-Ebene lag allein auf Blau; die Mauer habe ich mit −50, 0 und +50 px Versatz eingesetzt, Ausschnitte 2-fach ohne Glättung. Bilder: `F_land_auf_blau.png`, `F_land_links_2fach.png`, `F_mauer_plus50_2fach.png`.

| Punkt | Ergebnis |
|---|---|
| Dunkler Block (Block 04/05) | **weg**: An den Stellen 36/37/Block 05 ist im Zusammenbau kein dunkler Block mit weicher Kante mehr zu sehen. |
| Land allein: eingesetzte Wiese links unten | **Mangel**: Die grüne Fläche unter der Mauer (Ebene etwa x 0–360, y 580–1024) ist ein **gespiegeltes bzw. wiederholtes Muster**: symmetrische Grasbüschel, paarweise gespiegelte rote Beeren, ein Kaleidoskop-Eindruck. Ihre Oberkante ist ein **regelmäßiger Sägezahn** und kein Graswuchs. Nach rechts endet sie an einer **senkrechten, weichen Naht** zur gemalten Wiese (Ebene x≈350–360). Ohne Mauer und bei Parallaxe ist das sichtbar. |
| Mauer ±50 px | **Mangel bei +50**: Die Mauer endet links mit einer **senkrechten, geraden Schnittkante** am Ebenenrand. Bei +50 px Versatz steht diese Kante frei im Bild, links daneben liegt die Wiese. Bei −50 und 0 ist das unproblematisch. |
| Mauer-Unterkante | kein Keil, keine Halbtransparenz (0,21 % halbtransparente Pixel = Kontur). Die Unterkante ist ein feiner Sägezahn, aber vom Gras der Land-Ebene verdeckt. **OK** |
| Land-Ebene oben links | Hinweis: Die Land-Ebene enthält links einen Streifen Himmel mit Wolken (Ebene y≈90–260) mit harter, schräger Oberkante gegen Transparenz. Hinter dem passenden Himmel-Layer fällt das nicht auf. **Kann**: dort auf Alpha 0 setzen, damit Land nur Land enthält. |

**Urteil F: NICHT ABGENOMMEN.**

Anweisungen an die Asset-Werkstatt:
1. Die grüne Fläche links unten neu füllen, und zwar nicht gespiegelt oder gekachelt: Gras aus verschiedenen Stellen der gemalten Wiese mit unterschiedlicher Drehung und Größe einsetzen und die Beeren einzeln und unregelmäßig verteilen. Die Oberkante als natürlichen Graswuchs mit unregelmäßigen Halmspitzen gestalten, ohne Sägezahn. Die senkrechte Naht bei x≈350–360 weich in die gemalte Wiese überblenden, über mindestens 60 px mit unregelmäßigem Verlauf.
2. Die Mauer-Ebene links um mindestens 60 px über den Ebenenrand hinaus fortsetzen (Leinwand nach links erweitern, Steine weiterführen), damit bei +50 px Parallaxe keine Schnittkante sichtbar wird. Alternativ in den Szenen den Mauerversatz nach rechts auf höchstens 0 begrenzen.
3. Prüfung: Land allein auf Blau 2-fach, kein gespiegeltes Muster, kein Sägezahn, keine senkrechte Naht. Mauer bei +50/0/−50 px, keine senkrechte Mauerkante im Bild.
