# Auftrag: Sprecherpaket Folge 1 (Koordination, 30.12.2026)

Sirs Anweisung: Die Bild-Erzeugung ruht. Der Fokus liegt auf der Vorbereitung für echte Sprecherinnen und Sprecher (Voice Actors) für Folge 1. Alle Abteilungen arbeiten mit.

## Ziel
Ein Paket, mit dem ein Studio und die Sprecher ohne Rückfragen aufnehmen können. Ordner: `animation/folge-01/sprecher/` auf dem Zweig `claude/charming-darwin-3h2ryu`. Jede Abteilung liefert auf ihrem eigenen Zweig und meldet mir Commit und Pfad; ich führe alles hier zusammen.

## Bestandteile und Zuständigkeit
| Nr | Teil | Inhalt | Zuständig |
|---|---|---|---|
| 1 | Dialogbuch | Jede Zeile von Folge 1 mit ID (z. B. `B03-012`), Einstellung, Timecode Ein/Aus aus der aktuellen Gesamtfassung (v12), Figur, Text, on/off (Bild/Off/Gedanke), Regieanweisung (Emotion, Lautstärke, Tempo), Länge in Sekunden und Silben. Als CSV und lesbares Markdown. | ElevenLabs-Abteilung (Text und Takte der Probestimmen) mit Studio (Timecodes aus v12) |
| 2 | Rollenprofile / Casting-Briefs | Je sprechende Figur: Alter, Wesen, Stimmfarbe, Tempo, Sprechweise, Akzent/Eigenheiten, zwei bis drei Schlüsselzeilen als Vorsprechtext, Model-Sheet-Bild, Anzahl Zeilen und Gesamtlänge. | Asset-Werkstatt (Figuren), ElevenLabs-Abteilung (Stimmcharakter der Probestimmen) |
| 3 | Aussprache-Glossar | Alle Namen und Eigenbegriffe (Brökk, Grimm, Cali, Selin, Fenja, Pip, Toni, Max, Wacht, Alte Eberesche, Donnerfelsen …) in Lautschrift und einfacher Umschrift, mit Betonung. | ElevenLabs-Abteilung |
| 4 | Takeliste je Sprecher | Aus dem Dialogbuch gefiltert: welche Zeilen, in welcher Reihenfolge aufgenommen werden (nach Figur und Szene gebündelt), mit geschätzter Studiozeit. | Koordination (ich) |
| 5 | Bildvorlage zum Sprechen | Gesamtfassung v12 mit eingebranntem Timecode, Zeilen-ID und Untertitel, OHNE Probestimmen; dazu je Block ein Ausschnitt. Mundbewegungen: Liste der Einstellungen mit sichtbarem Mund (Lippensynchron nötig) vs. Off. | Studio |
| 6 | Ton ohne Sprache (M&E) | Musik und Effekte ohne Stimmen, getrennt als Stems, gleiche Länge und Timecode wie die Bildvorlage; Pegelvorgabe für die Sprachaufnahme. | Musikabteilung |
| 7 | Technische Vorgaben | Format (48 kHz/24 bit WAV, mono, Raumklang trocken), Dateinamensschema `F01_<Figur>_<ZeilenID>_T<Take>.wav`, Pegel, Abstand, Atmer, Wildtracks (Anstrengung, Lachen, Schreie). | Musikabteilung mit Studio |
| 8 | Abnahme | Prüft das Paket auf Vollständigkeit: jede Untertitelzeile im Dialogbuch, Timecodes stimmen mit v12, Synchro-Regel (Mund zu bei Off), Glossar deckt alle Namen ab. | Kontrolle |

## Regeln
- Keine Gemini- oder ElevenLabs-Erzeugung ohne Sirs ausdrückliche Freigabe. Lokale Arbeit (Auswerten, Schneiden, Mischen, Schreiben) ist frei.
- Grundlage ist die Gesamtfassung v12 (Studio, 5b67c0f). Ändert sich der Schnitt, werden die Timecodes nachgezogen.
- Platzhalter-Stimmen bleiben intern; Sir bekommt Vorschauen ohne sie.
- Persönliche Daten von Sir oder späteren Sprechern gehören nicht ins Repo.
