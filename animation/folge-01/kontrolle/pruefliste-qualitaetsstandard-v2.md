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

## Logikprüfung mit Gemini-Bilderkennung (Anordnung Sir, 28.12.2026: „solche Logikfehler dürfen nicht passieren“)

Diese Prüfung ist Pflicht für jeden Clip, **bevor** er an die Kontrolle geht. Die Koordination führt sie aus (API-Zugang), mit einem Bildmodell (Gemini, Video-Eingabe oder Kontaktbogen aus jedem 4. Bild). Ergebnis als JSON neben dem Clip: `eNNN_logik.json`. Bei einem einzigen „nein“ geht der Clip nicht an die Kontrolle.

Fragen an das Modell, je Figur:
1. **Laufrichtung:** In welche Richtung schaut die Figur, und in welche Richtung bewegt sie sich gegenüber dem Boden bzw. Hintergrund? Stimmen beide überein (kein Rückwärtslaufen)?
2. **Vorankommen:** Kommt eine gehende oder rennende Figur gegenüber dem Boden voran, oder läuft sie auf der Stelle (Hintergrund steht, Figur bleibt am selben Bildort)?
3. **Gliedmaßen:** genau zwei Arme, zwei Beine, zwei Ohren; keine zusätzliche Hand, kein Arm aus dem Körper; Ärmellänge wie im Sheet.
4. **Figurentreue:** Gesicht, Kostüm, Farben und Requisiten gegen das angehängte Sheet; keine Kapuze, Schnauze oder Bärenkopf, wo das Sheet keine zeigt.
5. **Gegenstände:** Was fliegt, ist eine kleine orange Vogelbeere oder Max' Büschel, kein Apfel, keine Waffe. Zahl der Büschel bzw. Beeren konstant.
6. **Mund:** geschlossen oder verdeckt, keine Sprechbewegung.
7. **Anschluss:** Laufrichtung und Position passen zur vorigen und nächsten Einstellung (Kontaktbogen der Nachbarn anhängen).
8. **Bewegungscharakter:** Wirkt die Bewegung wie 90er-Cel-Animation mit gehaltenen Schlüsselposen, oder wie gleichmäßig weich interpoliert („zu flüssig“)?

Zusätzlich misst die Kontrolle selbst:
- die Hintergrundverschiebung gegen die Blickrichtung (Phasenkorrelation des Hintergrundstreifens);
- die Zeichnungen pro Sekunde und die Haltebilder.

## Anschlussprüfung (Anordnung Sir an die Werkstatt, 28.12.2026: saubere Anschlüsse, nichts entsteht aus dem Nichts oder verschwindet)

Für jeden Clip vergleicht die Koordination (Gemini-Logikprüfung, Frage 7) und danach die Kontrolle:
- das **letzte Bild der vorigen Einstellung** mit dem **ersten Bild** des Clips;
- das **letzte Bild des Clips** mit dem ersten Bild der nächsten Einstellung.

Zu vergleichen sind:
1. **Bild- und Laufrichtung** jeder Figur. Die Achse wird nicht übersprungen: Wer nach links rennt, rennt auch in der nächsten Einstellung nach links, außer es ist eine sichtbare Wendung.
2. **Bildseite**, auf der die Figur steht oder ankommt.
3. **Größe** (Einstellungsgröße passt zum Schnitt).
4. **Licht und Tageszeit.**
5. **Requisiten und Zustand**: Beeren- und Büschelzahl, verschmierte Brille, Saft auf der Kleidung, Schild, Toni über der Schulter. Nichts taucht auf oder verschwindet ohne Handlung.

Die **räumliche Grundordnung** der Folge 1 gilt für jede Anschlussprüfung: Die Wacht verteidigt die Alte Eberesche und wirft vom Baum **nach rechts** zum Hang; die Angreifer kommen vom Hang und laufen **nach links** zum Baum. Ausnahme ist der Abzug am Ende (076/077): Grimm und Max gehen nach rechts davon.

## Taktung der Bild-zu-Video-Clips (Entscheidung Sir, 28.12.2026: „Dreier mit Halten“)

- Abgabe **auf Dreiern** (8 Zeichnungen/s), nicht mehr auf Zweiern.
- **Schlüsselposen halten**, je 3–6 Bilder: Antizipation, Absprung, höchster Punkt, Aufprall bzw. Landung, Endpose.
- Die Standbildgrenze von 1,5 s bleibt.
- Prüfung: Zeichnungen pro Sekunde bei etwa 8 (Abweichung nur in den Halten), Halte an den Schlüsselposen sichtbar.
- Gilt für alle neuen Clips und für die Neuabgabe der bereits freigegebenen (Taktung lokal aus dem Rohclip, ohne neue Erzeugung).

**Präzisierung Sir (28.12., über die Werkstatt):** Den Vergleich „Endbild der Vor-Einstellung gegen Startbild“ (Bildposition, Bildseite) gibt es nur bei durchgehender Handlung (`anschluss.art = "handlung"`: 059a, 044b, 050a, 063, 079), und auch dort ist er optional. Bei allen anderen Anschlüssen (`"kontinuitaet"`, eigener Ausschnitt) werden nur Grundordnung (Richtung), Zustand und Requisiten geprüft, keine Bildposition.

## Gemini-Videoprüfung „menschlich, nicht künstlich“ (Wunsch Sir, 28.12., über die Werkstatt)

Jeder Clip bringt `gemini_pruefung` mit fünf Werten mit: Logik, Bodenhaftung, menschliches Timing, Model und Schönheit, jeweils 1–5. Abgabe nur, wenn alle Werte mindestens 4 erreichen.

**Muss-Punkt der Kontrolle: Keine Figur gleitet oder rutscht über den Hintergrund.** Die Kontrolle prüft zusätzlich selbst:
- Fuß im Bodenkontakt: Während ein Fuß aufsteht, wandert er gegenüber dem Boden höchstens um 2 % der Figurhöhe.
- Schrittweite passt zum Weg: Weg je Zyklus gleich etwa zwei Schrittlängen.
- Gewicht: Absenken beim Aufsetzen, Nachschwung von Haar, Kleidung und Schwanz.

„Flüssig“ im Sinne Sirs heißt natürlich und gewichtig, nicht gleichmäßig weich interpoliert. Die Entscheidung „Dreier mit Halten“ bleibt bestehen.

## Büschel- und Beerenzahl (Entscheidung Sir, 28.12.2026: „Empfehlung annehmen“)

- **Nah und Halbnah** (Büschel bzw. Beeren deutlich lesbar, z. B. 012, 027, 044a, Calis Beutel in 038 und 048): Die genaue Zahl ist Pflicht. Fehlende Büschel werden **lokal im Schlüsselbild eingesetzt** (wie die 5. Beere in 075a), nicht per Gemini-Edit. Im Clip prüft die Kontrolle, dass die Zahl über alle Bilder konstant bleibt.
- **Totalen** (Büschel nur wenige Pixel groß, z. B. 043, 077): Es gilt „**Zahl bleibt im ganzen Clip gleich**“ statt einer genauen Zahl.
- Für beide gilt: Nichts taucht auf oder verschwindet ohne Handlung (Objektpermanenz).

**Entscheidung Sir (28.12., über die Koordination):** Für die Gemini-Bewertung gilt die Schwelle „alle fünf Werte ≥ 4“ (Median aus 3 Läufen) als **Pflicht vor der Abgabe**. Die Übergangsregel „nur Hinweis“ ist aufgehoben. Ein Clip braucht beides: das Gemini-PASS und die Abnahme der Kontrolle. Die 16 bereits freigegebenen Clips werden nachbewertet; was unter 4 bleibt, kommt auf eine Nachbesserungsliste für Sir und bleibt bis zu seinem Wort in der Gesamtfassung.
