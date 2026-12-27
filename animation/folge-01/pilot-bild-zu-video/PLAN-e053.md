# Pilot Bild-zu-Video: Einstellung 53 (Max' Wurf)

Anordnung von Sir am 27.12.: Die Einzelbild-Methode (Gemini zeichnet jede Zeichnung neu) ist nicht flüssig und reicht qualitativ nicht. Deshalb wird **eine** Einstellung als Pilot mit einem Bild-zu-Video-Modell erzeugt und direkt neben die jetzige Fassung gelegt. Erst nach Sirs Sichtung wird über die ganze Folge entschieden.

## Befund der jetzigen Fassung (`e053_gemini_einzelbilder.jpg`)
- Es sind 18 Einzelbilder für 6 s; einzelne stehen bis zu 20 Filmbilder lang.
- Jedes Bild ist unabhängig gezeichnet. Dadurch wechselt der Wurfarm die Seite (Bilder 4–6 rechts, ab 7 links), Haltung und Größe springen, und die Büschelzahl am Gürtel schwankt.
- Ergebnis: Die Bewegung kocht und springt statt zu fließen.

## Verfahren
1. **Schlüsselbild:** Ein einziges, sauberes Startbild in 1920×1080. Max steht von hinten auf der Wiese am Graben und hält das Büschel in der rechten Hand. Am Gürtel hängen genau 5 Büschel plus 1 in der Hand, ohne Zündschnur. Gemini zeichnet Figur und Kulisse in einem Bild (gleiche Bildsprache), Sheet `referenzen/figuren/max.png` als Referenz. Kontrolle prüft das Bild gegen das Sheet, bevor animiert wird.
2. **Optional Endbild:** Dasselbe Bild nach dem Wurf (Arm im Nachschwung, Büschel weg, 5 am Gürtel). Damit kann das Modell zwischen Start und Ende interpolieren, falls es Start- und Endbild unterstützt.
3. **Animation:** Bild-zu-Video, z. B. Veo über den vorhandenen Gemini-API-Zugang. Wenn das nicht verfügbar ist, ein vergleichbares Modell; die Wahl trifft der Koordinator. Clip ≥ 6 s, 16:9. Prompt (englisch):
   > 1990s TV anime, hand-drawn cel animation, clean dark ink lines, flat cel colours with one hard shadow tone, light from the upper left. Static camera, slight push-in. A young orc boy seen from behind on a grassy meadow by a ditch winds up and throws a bunch of orange rowan berries far into the distance in slow motion: weight shifts back, right arm swings back over the shoulder, short pause, then a powerful overhand throw, the bunch flies away toward the distant tree, follow-through, he settles and breathes. Keep his outfit, colours and the berry bunches on his belt exactly as in the first frame. No fuse, no sparks, no text, no extra characters, no camera cuts.
4. **Nachbearbeitung:**
   - auf 24 fps bringen und auf 6,0 s schneiden;
   - Lichtangleich wie im Pilot-xsheet (R×1,10 G×1,05 B×0,92), Ton aus der Gesamtfassung;
   - optional „auf Zweiern“ ausdünnen, also jedes zweite Bild halten, für den 90er-Look. Davon gibt es beide Varianten zum Vergleich.
5. **Vergleich für Sir:** Ein Video mit links der jetzigen Fassung von 53 und rechts dem Pilot, danach den Pilot noch einmal allein in voller Größe.

## Prüfpunkte (Kontrolle, vor der Vorlage an Sir)
- Gesicht und Kostüm wie im Sheet, Farben nach den Hexwerten im Zeichenauftrag (Beeren #E8682A). Kein Verformen der Figur während der Bewegung.
- Der Wurfarm bleibt durchgehend derselbe Arm. Am Gürtel hängen 5 Büschel plus 1 in der Hand, keine Zündschnur.
- Füße haften am Boden, kein Gleiten. Keine Geisterbilder oder schwimmenden Linien, auch nicht in 4-facher Vergrößerung.
- Die Bewegung liest sich als Ausholen, Pause, Wurf und Nachschwung.

## Entscheidung danach
Trägt der Pilot, wird das Verfahren auf die Schlüsseleinstellungen ausgeweitet (Würfe, Sprünge, Läufe), danach auf die ruhigen Einstellungen. Die vorhandenen Zeichenaufträge (`zeichenauftraege/eNNN.json`) liefern weiterhin Pose, Kontinuität und Farben und werden pro Einstellung zu je einem Schlüsselbild und einem Bewegungs-Prompt verdichtet. Trägt er nicht, kommen die Alternativen Rig-Animation oder reduzierte Animation zur Entscheidung.

Stand: Plan der Werkstatt; die Ausführung liegt beim Koordinator. Der API-Schlüssel läuft nur in seiner Session, und Guthaben ist nötig.
