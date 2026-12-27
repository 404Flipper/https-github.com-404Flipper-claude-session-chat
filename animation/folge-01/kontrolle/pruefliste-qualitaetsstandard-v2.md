# Prüfliste der Kontrolle nach Qualitätsstandard v2 (ab 26.12.)

Grundlage: `animation/QUALITAETSSTANDARD-v2.md` (Branch `claude/charming-darwin-3h2ryu`, b70012b), Anordnung von Sir über die Koordination. Gilt für alle Neulieferungen, zuerst den Pilot 53–55a. Die Serienregeln gelten weiter.

**Jede Einstellung wird einzeln geprüft, nicht nur in Stichproben. Ein einziger Muss-Punkt verhindert die Freigabe.**

## Je Einstellung

| # | Prüfung | Verfahren | Muss, wenn … |
|---|---|---|---|
| 1 | Für die Einstellung gezeichnet | Vergleich mit Sheet und mit Assets der Bibliothek; Pixel-Diff gegen bekannte Sheet-Ausschnitte; Warp-Spuren (gedehnte Textur, Kanten-Treppen) 4-fach | ausgeschnitten, gewarpt oder retuschiert statt gezeichnet |
| 2 | Keine Notlösung | Pose laut Plan vorhanden? | Rückansicht, Totale, abgeschnittene Hände oder Knie oder Silhouette als Ersatz |
| 3 | Model-Sheet-Treue | Tafel Einstellungsbild neben Sheet (Gesicht, Kostüm, Requisiten, Proportionen laut Größenvergleich). Farben: ΔE (CIEDE2000) je Fläche ≤ 6 | ΔE > 6 an Haut, Haar, Kostüm-Grundfarbe oder sichtbare Abweichung von Gesicht oder Kostüm |
| 4 | Eine Bildsprache | Linienstärke Figur gegen HG (Strichbreite messen), Lichtrichtung (Schattenseite), Bodenschatten vorhanden | flacher Ausschnitt vor gemaltem HG, fehlender Bodenschatten, Licht gegenläufig |
| 5 | Bildrate | mpdecimate bzw. eindeutige Bilder je Sekunde in Bewegungsabschnitten: Action ≈ 12/s, sonst ≈ 8/s | Action deutlich unter 12/s oder Normalbewegung über 12/s (zu flüssig) |
| 6 | Kein Standbild > 1,5 s | Längste Folge identischer Bilder (Figurmaske) ohne Nebenbewegung (Atem, Blinzeln, Haar, Stoff, Wind) | Stillstand > 1,5 s |
| 7 | Schlüsselposen | Antizipation, Aktion, Nachschwung als Einzelbilder belegt; Wurf ≥ 5 Zeichnungen | fehlende Antizipation oder Nachschwung, Wurf < 5 Zeichnungen |
| 8 | Zwischenbilder sauber | Alle Zwischenbilder 4-fach: kein Morphing, kein Geisterbild, keine schwimmenden Linien | sichtbares Morphing bzw. Überblendung zwischen Posen |
| 9 | Kein Gleiten | Fußpunkt-Verfolgung: Fuß in Standphase ortsfest (≤ 2 px), Laufzyklus vorhanden | Gleiten, rutschende Füße |
| 10 | Kamera | Schwenk und Zoom mit Parallax ≥ 2 Ebenen (Ebenen-Verschiebung messen) | Schwenk ohne Parallax |
| 11 | Kontinuität | Beeren, Büschel, Brille, Spritzer, Kessel, Blickrichtung, Achse | Bruch |
| 11a | Keine sichtbare Zündschnur | Büschel in jeder Einstellung 4-fach: kein Docht, kein Glimmpunkt, kein Funke am Büschel (Drehbuch 53/74: „SFX: Zündschnur“ nur als Geräusch) | sichtbare Zündschnur oder Glimmpunkt am Büschel |
| 12 | Synchro | Serienregel (kein sichtbarer Mund beim Sprechen, solange es keine Stimmen gibt) | sichtbarer Mund beim Satz |

## Je Lieferung

- 1080p; Kantenprüfung 4-fach, PSNR ≥ 40 dB gegen Master, keine Blockbildung.
- Ton: **Von Sir direkt entschieden (26.12., später im Chat mit der Kontrolle): KEINE Satzlücken, in der ganzen Folge.** Die frühere Bestätigung „Satzlücken bleiben“ ist damit aufgehoben. Der Prüfpunkt „≥ 6 dB unter jedem Satz“ entfällt. Weiter geprüft werden: Lautheit −16 ± 1 LUFS, True Peak ≤ −1 dBTP, Balance, Schnittsprünge, Treffer, kein Pumpen. Hinweis an Sir bei der Endmischung mit Stimmen: Die Stimmen müssen dann über dem Bett stehen (Verständlichkeit wird separat geprüft).
- Bericht mit Tafel je Einstellung (Bild | Sheet), Messwerten und Muss/Sollte/Kann.

## Zusatz für Gemini-Zeichnungen (Anordnung über die Koordination, 26.12.)

| # | Prüfung | Verfahren | Muss, wenn … |
|---|---|---|---|
| G1 | Seitenrichtigkeit | Hand und Requisit gegen Sheet bzw. Vorzeichnung, über alle Zeichnungen einer Folge (Wurfhand, Schild, Büschelseite) | Hand oder Requisit auf der falschen Seite bzw. Seitenwechsel innerhalb der Folge |
| G2 | Büschelzahl | Je Zeichnung zählen | Abweichung von der Kontinuität (vor bzw. nach dem Wurf) |
| G3 | Größenkonstanz | Kopf- und Figurhöhe sowie Fußpunkt je Zeichnung messen; erlaubt sind nur gewollte Squash/Stretch-Bilder | Größensprung > 3 % zwischen Nachbarzeichnungen ohne Absicht |
| G4 | Farbsäume | Kantenpixel (2 px um die Alphakante) auf Magentaanteil (R und B hoch, G niedrig) prüfen, 4-fach auf Blau und Gold | sichtbarer Magenta- oder Pinksaum |

Termin: Fortlaufende Prüfung jeder Lieferung, Urteil direkt ans Studio (Kopie an die Koordination). Endabnahme der Gesamtfassung ab 11:30 Berliner Zeit.

## Bild-zu-Video (Entscheidung Sir 27.12.: Verfahren nach Pilot e053 ausweiten)

Für jede Einstellung, die mit Bild-zu-Video entsteht, prüft die Kontrolle:

1. **Schlüsselbild vor der Animation abnehmen:**
   - Sheet-Treue.
   - Hexfarben, ΔE ≤ 6; das Beeren-Orange schon im Schlüsselbild korrigieren.
   - Büschelzahl.
   - Keine Zündschnur.
   - Luft unter den Füßen, wenn ein Push-in geplant ist.
2. **Abgabe auf Zweiern** (Standard). Eine flüssige 24-fps-Fassung nur auf ausdrückliche Anordnung.
3. **Geisterbilder:** 4-fache Vergrößerung an Überlappungen (Büschelpaare, Hände vor dem Körper, Haare vor dem Hintergrund). Gehaltene Zweier-Bilder dürfen kein Überblendbild sein; sonst ein sauberes Nachbarbild halten.
4. **Seitentreue und Zählung über den ganzen Clip:** Wurf- und Haltearm, Büschel, Kostümteile. Die Gemini-Prüfer-Zählung wird von Hand nachgezählt.
5. **Füße:** kein Gleiten in den Stehphasen.
6. **Kamera:** Push-in gleichmäßig; die Figur skaliert mit dem Hintergrund (G3).
7. **Farbkorrektur:** nur maskiert. Hintergrund unverändert, kein Farbsaum.
