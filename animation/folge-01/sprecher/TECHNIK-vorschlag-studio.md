# Technische Vorgaben Sprachaufnahme – Vorschlag Studio (zur Abstimmung mit der Musikabteilung)

> **Überholt:** Gültig ist die gemeinsam festgelegte Fassung `07-technische-vorgaben.md` der Musikabteilung (claude/beerenkrieg-musik, d3ffacb). Dieser Vorschlag bleibt nur zur Nachvollziehbarkeit.

Stand 30.12.2026, Grundlage Gesamtfassung v12 (5b67c0f). Endgültig wird, was Musikabteilung und Studio gemeinsam festlegen.

## Bild und Zeit
- Bildrate **24 fps**, Timecode ab **00:00:00:00** (Bild 0 = erstes Bild des Prologs), nicht drop-frame.
- Länge Folge 1: **10 516 Bilder = 438,167 s** (00:07:18:04).
- Bildvorlage: `F01_bildvorlage_v12_720p.mp4` mit eingebranntem Timecode, Zeilen-ID, Fortschrittsbalken der Zeile und Vorwarnung zwei Sekunden vorher. Je Block ein Ausschnitt; dessen Dateiname trägt den Start-Timecode.

## Aufnahme (Vorschlag)
- WAV, **48 kHz / 24 bit, mono**, trocken (kein Hall, keine Kompression, kein Limiter, kein Rauschfilter).
- Spitze etwa **−12 dBFS**, laute Rufe nicht über **−6 dBFS**. Grundrauschen unter −60 dBFS.
- Mikrofonabstand gleichbleibend etwa 20–30 cm, Rufe mit größerem Abstand statt leiser.
- Je Datei eine Zeile, **0,5 s Vorlauf** und **0,5 s Nachlauf** Stille, Atmer drin lassen (wir schneiden).
- Dateiname: `F01_<Figur>_<ZeilenID>_T<Take>.wav`, z. B. `F01_Fenja_B03-004_T02.wav`. Figur ohne Umlaute/Leerzeichen (`Broekk`).
- Wildtracks je Figur: Anstrengung (Werfen, Heben), Treffer/Aufprall, Lachen, Schrecken, Weinen (Toni), Atmen nach Laufen. Dateiname `F01_<Figur>_WILD_<Art>_T<Take>.wav`.

## Anlegen im Bild
- Ein-Timecode der Zeile = Sollbeginn des ersten Lauts. Die Untertitelzeit ist die obere Grenze; die Zeile darf kürzer sein, nicht länger.
- Keine Mundanimation (Grundregel der Serie): aufgenommen wird nur nach Timing. Länge und Betonungen nah an der Untertitelzeit; die Zeilenbalken der Bildvorlage zeigen Beginn und Ende.
- Endmischung durch Studio: Sprache auf etwa −23 bis −20 LUFS (Dialognorm) und Gesamtmischung −16 LUFS ±1, True Peak ≤ −1 dBTP, keine Satzlücken in Musik und Atmo (Entscheidung Sir 26.12.).
