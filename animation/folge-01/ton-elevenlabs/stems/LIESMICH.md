# Stems ElevenLabs-Ton Folge 1, Fassung 5 (für M&E)

Sir hat am 30.12. entschieden: Für die Blöcke von Folge 1 gilt der ElevenLabs-Ton, Fassung 5 (Commit 5634a21). Für den Prolog gilt die Musik Runde 14 der Musikabteilung.

| Datei | Inhalt | Lautheit | Spitze (True Peak) |
|---|---|---|---|
| `F01_EL-F5_stem-musik.flac` | Musik (11 ElevenLabs-Stücke) | −17,7 LUFS | +0,2 dBFS |
| `F01_EL-F5_stem-atmo.flac` | Atmo (Wiese, Fels, Graben, Rückblende, Abend) | −20,8 LUFS | +0,1 dBFS |
| `F01_EL-F5_stem-sfx.flac` | Geräusche (51 Effekte, 68 Einsätze) | −14,2 LUFS | +2,5 dBFS |

## Format
- FLAC, verlustfrei, 48 kHz, 24 bit, Stereo. Bitgleich zu den WAV-Stems der Mischung (`out/stem-*.wav`; MD5 der PCM-Daten geprüft).
- Länge 438,167 s = 10 516 Bilder bei 24 fps, Bildvorlage Gesamtfassung v12. Die Synchro-Korrekturen für v13 verschieben nur Sätze, nicht das Bild. Bitte trotzdem an v13 prüfen, sobald sie da ist.
- Ohne Stimmen. Unter den Sätzen ist nichts abgesenkt (Entscheidung Sir, 26.12.).

## Wichtig beim Weiterverarbeiten
1. **0–27 s (Prolog):** Musik und Geräusche sind dort still. Die Atmo blendet ab **26,5 s** über 0,5 s ein, damit der Übergang am Schnitt bei 27,0 s weich ist. Im Master wird der Bereich 0–27,0 s durch den Prolog ersetzt. Prolog Runde 14 also bis 27,0 s legen und die Atmo ab 26,5 s darunter laufen lassen oder ab 27,0 s schneiden.
2. **Vor dem Limiter:** Die Stems tragen schon die Master-Verstärkung (−1,4 dB), aber nicht den Limiter. Der Master `ton.wav` ist mit `alimiter` (Grenze 0,56 = −5 dBFS, 4-fach überabgetastet) begrenzt. Deshalb ist die Summe der Stems lauter und spitzer als der Master: Effekte bis +2,5 dBFS. Für M&E neu begrenzen; Ziel war −16 LUFS integriert, True Peak ≤ −1 dBTP nach der AAC-Kodierung.
3. **Kein Ausblenden:** Die letzten 2,5 s blendet nur der Master aus, die Stems nicht.
4. **Zeitversatz:** Die Stems liegen sample-genau auf der Zeitleiste. Der Master `ton.wav` ist durch die Vorausschau des Limiters 48 Samples (1 ms) später; in der Folge macht das nichts aus. Summe der Stems gegen Master (mit 1 ms Versatz, 27 s bis Ende): Korrelation 0,98, der Rest von etwa −13 dB ist der Limiter.

## Neu erzeugen
`../mischen.py` mit `FASSUNG=v12` und `PROLOG_WAV=<Prolog-Musik, mindestens 27 s>`. Die ElevenLabs-Dateien liegen in `../cache/`; es wird nichts neu erzeugt. Der Prolog beeinflusst nur die Lautheitsregelung (Master-Verstärkung), nicht den Inhalt der Stems.
