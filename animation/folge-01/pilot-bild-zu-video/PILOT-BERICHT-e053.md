# Pilot Bild-zu-Video, Einstellung 53: Ergebnis

Verfahren nach PLAN-e053.md (Werkstatt, 62a438e). Ausgeführt am 27.12. von Zid.

## Dateien
- `e053_schluesselbild.png`: Schlüsselbild 1920×1080. Gemini 3 Pro Image zeichnet Figur und Kulisse in einem Bild. Vorlage war das bisherige Bild 0 von 053, Referenz das Sheet max.png.
- `e053_roh_omni.mp4`: Rohclip, Gemini Omni 1.2 Flash, Bild-zu-Video, 6,04 s, 1280×720, 24 fps. Prompt in `e053_prompt.txt`.
- `e053_pilot_fluessig.mp4`: Aus dem Rohclip abgeleitet: hochskaliert auf 1920×1080, Lichtangleich R×1,10 G×1,05 B×0,92, geschnitten auf 6,0 s, 144 Bilder.
- `e053_pilot_zweier.mp4`: Gleiche Fassung, aber auf Zweiern: jedes zweite Bild wird gehalten, das ergibt 12 Zeichnungen pro Sekunde.
- `e053_vergleich.mp4`: Für Sir. Zuerst links die jetzige 053 (v8) und rechts der Pilot, danach der Pilot flüssig und auf Zweiern jeweils in voller Größe. Ohne Ton.

## Prüfung (Zid)
- Automatisch nach video_nach.py, Anker Bild 0:
  - Farbdrift höchstens 1,5 (flüssig) bzw. 2,3 (Zweier), Grenze 12.
  - Kein Standbild über 1,5 s.
  - Größter Bildsprung 5,8, Grenze 40, also kein Morphing-Sprung.
- Schlüsselbild, Gemini-Prüfer: 5 Büschel am Gürtel, 1 in der rechten Hand, Gesicht nicht sichtbar, Stil von Figur und Kulisse einheitlich. Der Prüfer meldete „fuse/string“. Gemeint sind die kurzen Aufhängestiele am Gürtel. Eine Zündschnur ist nicht zu sehen; bitte trotzdem prüfen.
- Clip, Gemini-Prüfer (Video gegen Sheet):
  - Wurfarm durchgehend rechts, Gesicht nie sichtbar.
  - Kein Morphing, kein Gleiten, kein Schnitt, durchgehend 2D-Cel.
  - Ablauf liest sich als Ausholen, Pause, Wurf und Nachschwung.
  - Keine schweren oder leichten Mängel.
- Büschelzahl: Der Prüfer zählte 4. Eigene Zählung in `e053_guertel_pruefung.png` bei 0 / 2,5 / 4,5 / 5,9 s: durchgehend 5 am Gürtel, die zwei äußeren Paare überlappen. Bitte nachzählen.
- Offene Punkte für die Kontrolle:
  - Leichter Push-in mit Bildverschiebung, so im Prompt verlangt.
  - Kontrolle in 4-facher Vergrößerung auf schwimmende Linien.
  - Hochskalierung von 720p auf 1080p.

## Kosten (Kassenbuch)
| Posten | Modell | Kosten |
|---|---|---|
| Schlüsselbild | gemini-3-pro-image | ca. 0,14 € |
| Videoclip 6 s, 34 752 Videotokens | gemini-omni-1.2-flash | Schätzung höchstens 2,50 € (genauer Preis in AI Studio ablesen) |
| Prüfer | gemini-3.5-flash | unter 0,01 € |
| **Summe** | | **höchstens ca. 2,65 €** |

## Fassung v2 (Auflagen der Kontrolle aus de90ec7)
Datei: `e053_pilot_zweier_v2.mp4`, auf Zweiern, wie von der Kontrolle empfohlen. Skript: `e053_auflagen_fix.py`.
- **Auflage 1, Geisterbild:** Statt Quellbild 72 steht jetzt Bild 71 auf den Filmbildern 72–73. Beleg: `e053_v2_bild70-72-74.png`, Ausschnitte der Filmbilder 70, 72 und 74, ohne doppeltes Büschelpaar.
- **Auflage 2, Beerenorange:**
  - Die Maske erfasst nur die hellen Beeren: Farbton orange, S > 170, V > 170, kleine Flecken. Felshang und Graben sind ausgeschlossen.
  - Weich verblendet, Lab-Verschiebung höchstens ±10 % je Bild.
  - Ergebnis ΔE gegen #E8682A (CIELab, Median der hellen Beeren): vorher 15,1, nachher 6,3, höchstens 7,9.
  - Die Grenze ±10 % lässt keine stärkere Korrektur zu. Bei der nächsten Einstellung wird das Orange schon im Schlüsselbild korrigiert.
- **Messung nach video_nach.py:** Drift, Standbild und Sprung siehe Commit, alles ohne Befund.
- **Kosten:** keine neuen. Die Nachbearbeitung lief lokal.
