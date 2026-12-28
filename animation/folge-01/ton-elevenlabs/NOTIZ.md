# Folge 1 – neue Tonspur mit ElevenLabs (Geräusche, Atmo, Musik)

Auftrag von Sir: neue Geräusche und Hintergrundmusik für die ganze Folge 1, mit ElevenLabs, mit Blick auf Stimmung und Lautstärke. Stimmen bleiben weg (Aufnahmen stehen aus).

**Bild:** Gesamtfassung v8 (Studio, `558fa57`), unverändert übernommen (`-c:v copy`).
**Vorschau:** `ergebnis/folge-01-elevenlabs/folge-01-elevenlabs_720p.mp4` (7:20, AAC 320 kbit/s).
**Nicht gehört, nur gemessen.** Ob es gut klingt, entscheidet Sir beim Hören.

## Was erzeugt wurde (ElevenLabs)
- **11 Musikstücke** (`music_v2_5`), je Block mit Kompositionsplan. Die Abschnitte liegen auf den Schnitten. Die Stimmung folgt der Handlung:
  - Prolog: golden, Flöte und Harfe, dann Spannung.
  - B01: Cello, Herzschlag-Puls.
  - B02: Lager, dann Wehmut, dann Selins Schatten.
  - B03: Plan; Stille beim Flüstern; Taiko-Ruf; Aufbruch.
  - B04: Marsch, dann Feind am Wiesenrand.
  - B05: Schlacht, Zeitlupe mit Chor, Crescendo bis zur Explosion.
  - B06: Komik, Verfolgung, Trauer.
  - B07: Standoff, Erinnerung (Spieluhr), Zweifel; nach der Explosion Abzug.
  - B08: Ausklang, dann das Omen in der Krone.
  - Vor Schlägen endet die Musik hart, damit der Schlag wirkt: Titel 46,0 s · Trommel 118,4 s · Fahrrad/Realitätsschnitt 161 s · Explosionen 273,3 s und 377,5 s · Gong 436,2 s.
- **51 Geräusche** (`eleven_text_to_sound_v3`) mit 68 Einsätzen.
- **5 Atmo-Flächen** als Loop: Wiese, Fels, Graben, Rückblende, Abend.
- Stilangaben ohne Namen echter Komponisten (ElevenLabs lehnt sie ab).
- Alle Prompts stehen in `plan.py`, die Dateien in `cache/`.

## Trefferzeiten
- Aus Einsätzen der alten Tonspur: Herzschläge, Titel, Schild, Zündschnur, Würfe, Gong.
- Aus Helligkeitssprüngen im Bild: Explosion 273,3 s und 377,5 s, Blitze 134,29 s.
- Jedes Geräusch wird ab seinem eigenen Einsatz gesetzt, Anfangsstille ist abgeschnitten.
- 60 von 68 Einsätzen messbar auf ±1 Bild (0 ms). Die übrigen 8 liegen im Nachhall eines anderen Geräuschs und sind so nicht messbar; gesetzt nach demselben Verfahren.

## Lautstärke (gemessen)
- **Master `out/ton.wav`:** −16,1 LUFS, True Peak −4,9 dBTP.
- **MP4 (AAC 320k), Fassung 2:** −16,3 LUFS, True Peak −4,4 dBTP.
  - Grenze des Limiters −5 dBFS, weil AAC an harten Schlägen bis 3 dB überschwingt. Bei 192k lag die MP4 zuerst bei +2,1 dBFS.
- **Satzlücken, Fassung 2** (nach Kontrollbericht `elevenlabs-ton-v1-bericht.md`, Muss). Sirs Entscheidung, Satzzeiten aus `zeitleiste.json`, 66 Sätze.
  - Fehler in Fassung 1: Nur Musik und Atmo wurden abgesenkt. Geräusche, die in einen Satz ragten, liefen voll weiter: Windstoß in 79, Klopfen in 20, Kratzen in 23 und 24. Meine Angabe „Bett ≤ −30,1 dBFS“ galt daher nicht für den fertigen Mix.
  - Jetzt wird der ganze Mix im Satzfenster begrenzt. Die Rampe beginnt 0,3 s vor dem Satz, am Satzbeginn ist voll abgesenkt.
  - Gemessen in der fertigen MP4 (100-ms-Hüllkurve, ab Satzbeginn bis Satzende): höchstens −31,3 dBFS. **0 von 66 Sätzen über −28 dBFS.**
  - Kleinste Absenkung gegen ein freies Fenster davor: 7,5 dB.
- **Wind von links** (Sollte aus dem Kontrollbericht):
  - Die Außen-Atmo ist um ±3 dB nach links gekippt, Böen, Banner und Umhang sind nach links gepannt.
  - Höhenband 3–9 kHz L−R je Block: Prolog +0,1 · B01 +1,5 · B02 +4,5 · B03 +2,2 · B04 +3,2 · B05 +1,2 · B06 −0,7 · B07 +1,4 · B08 +1,2 dB.
  - In B05 bis B08 und im Prolog prägen Musik und Geräusche das Höhenband, nicht der Wind. Die Atmo noch weiter zu kippen, würde sie aus der Balance bringen. Offen, zur Entscheidung beim Hören.
- **Pegel je Block** (RMS dBFS, Musik / Atmo / Geräusche):

  | Block | Musik | Atmo | Geräusche |
  |---|---|---|---|
  | Prolog | −20,8 | −25,1 | −19,0 |
  | B01 | −22,4 | −28,4 | −19,8 |
  | B02 | −23,0 | −29,6 | −31,1 |
  | B03 | −23,3 | −24,9 | −20,9 |
  | B04 | −24,1 | −28,1 | −27,0 |
  | B05 | −19,1 | −23,5 | −17,6 |
  | B06 | −20,5 | −27,1 | −24,1 |
  | B07 | −21,6 | −27,3 | −18,4 |
  | B08 | −20,2 | −24,3 | −21,2 |

  Die Schlacht (B05) ist am lautesten, das Lager (B02) am leisesten.
- **Spektrum:** kein Pfeif- oder Brummton. Über die Folge gemittelt liegt die stärkste Linie zwischen 900 und 1600 Hz nur 6 dB über dem Umfeld.

## Neu bauen
```
python3 plan.py        # plan.json aus plan.py
python3 erzeugen.py    # fehlende Klänge bei ElevenLabs erzeugen (2 Anfragen gleichzeitig, Abo-Grenze)
python3 mischen.py     # out/ton.wav, out/stem-*.wav, out/messung.json
```
Der Schlüssel steht nirgends im Code. In der Cloud hängt ihn der Proxy an (Netzwerk-Secret für api.elevenlabs.io); lokal liest das Skript `ELEVENLABS_API_KEY`.

## Offen
- Sir hört ab und entscheidet, ob diese Spur den bisherigen Ton ganz ersetzt oder nur teilweise.
- Prüfung durch die Qualitätskontrolle: Stimmigkeit, Lautstärke, Kontinuität der Geräusche.
- Endmischung, sobald die Sprachaufnahmen da sind.

## Fassung 3: Musik ohne gesungenen Prompt
- **Fehler, von Sir beim Hören gefunden:** In den Musikstücken wurde mein Prompt gesungen bzw. gesprochen.
  - Ursache: Im Kompositionsplan ist das Feld `text` Liedtext. Ich hatte dort die Beschreibung jedes Abschnitts eingetragen.
  - Die Spracherkennung (ElevenLabs Scribe) bestätigt das in den alten Stücken Wort für Wort, z. B. B01: „Sparse solo cello, sad and quiet. Two brothers who became enemies …“.
- **Lösung:**
  - In `text` steht nur noch der Abschnittsname, z. B. `[Intro]`.
  - Die Beschreibung geht als kurze Stilangaben in `positive_styles`.
  - Gesang, Liedtext, gesprochene Worte und Stimme sind ausdrücklich ausgeschlossen.
- **Prüfung im Ablauf:** `erzeugen.py` lässt jedes neue Musikstück durch die Spracherkennung laufen und erzeugt es neu, wenn mehr als 2 Wörter erkannt werden (höchstens 4 Versuche). Alle 11 Stücke waren beim ersten Versuch ohne Worte.
- **Gegenprobe über die ganze fertige Tonspur (440 s):** 0 erkannte Wörter, nur `[wind blowing]`, `[instrumental music]` und `[thunder]`.
- **Neu gemessen:**
  - Master −16,2 LUFS, True Peak −4,9 dBTP.
  - MP4 −16,3 LUFS, True Peak −3,6 dBTP.
  - Satzlücken: Mix im Satz höchstens −31,8 dBFS, 0 von 66 über −28, kleinste Absenkung 9,7 dB.

## Fassung 4: ohne Satzlücken (Entscheidung von Sir, 26.12.)
- Sir: „Die Verringerung der Lautstärke bei den einzusprechenden Texten raus nehmen.“ Musik, Atmo und Geräusche laufen jetzt unter den geplanten Sätzen in voller Lautstärke durch.
- Abschalten statt Löschen: `SATZLUECKEN=1 python3 mischen.py` schaltet die Absenkung wieder ein, z. B. für die Endmischung mit Stimmen.
- Gemessen in der MP4: −16,3 LUFS, True Peak −3,9 dBTP. LRA 5,4 LU, vorher 15,9, weil die tiefen Lücken wegfallen.
- Achtung für die Endmischung: Im Satzfenster liegt der Mix jetzt bis −10,5 dBFS (100 ms). Mit Stimmen wird das zu laut. Dann muss entweder `SATZLUECKEN=1` wieder an, oder die Stimmen kommen deutlich über das Bett.

## Fassung 5: auf Gesamtfassung v12, Prolog Runde 12 (28.12.)
Sirs Auftrag: „so, dass es Sinn ergibt“, also die neue Tonspur dort einsetzen, wo sie passt. Entscheidung und Gründe:
- **Prolog (0–27 s): Runde 12 der Musikabteilung bleibt.** Sir hat sie als gültige Musik gewählt, und sie trägt die Leitmotive der Serie, auf die sich die ganze Folge bezieht. Sie wird verlustfrei aus `song.js` gerendert (Branch claude/beerenkrieg-musik, 5cf1bbb) und unverändert eingesetzt (`PROLOG_WAV`). Korrelation mit dem Prolog in v12: 0,94; der Rest ist die AAC-Kodierung.
- **Block 1–8 (27–438,17 s): ElevenLabs** (Musik, Geräusche, Atmo). Vorher lief hier Synth-Ton aus der Werkstatt. So hat die ganze Folge eine einheitliche Klangwelt, auch der Prolog Runde 12 arbeitet mit ElevenLabs-Klängen.
- **Auf v12 umgerechnet:** Einstellung 34 ist 4,5 s statt 5 s lang, 74 ist 4 s statt 5 s, und in Block 7 fehlen weitere 0,33 s. Die Folge dauert jetzt 438,17 s statt 440 s.
  - `zeitleiste_v12.json` stammt aus den zeiten.json der v12-Blöcke.
  - Jede Zeit aus `plan.py` wird über ihre Einstellung umgerechnet: gleiche Einstellung, gleicher Abstand zum Einstellungsbeginn.
- **Neue Treffer in v12**, aus der GESAMT-NOTIZ des Studios und an den Weißblitzen im Bild nachgemessen:
  - 055 Explosion: 272,9 s
  - 061 Wurf: 309,25 s
  - 075 Einschlag: 376,54 s
  - 075a Explosion: 379,6 s, Aufprall 380,04 s
  - Die Musik reißt vor 55 und 75 ab.
  - Gegenprobe mit den Einsätzen der Studio-Tonspur v12 (Herz, Titel, Trommel, Ziiing, Schild, Zündschnur, Gong): alle auf 0 ms.
- **Keine Satzlücken** (Standard laut Sir).
- **Fassungen** in `ergebnis/folge-01-elevenlabs/`, Bild jeweils bitgleich mit v12:

  | Datei | Länge | Lautheit | True Peak |
  |---|---|---|---|
  | `folge-01-v12-elevenlabs_720p.mp4` | 438,17 s | −16,3 LUFS | −2,4 dBTP |
  | `…_teil1.mp4` (1080p, 0–212 s) | 212,0 s | −16,8 LUFS | −2,4 dBTP |
  | `…_teil2.mp4` (1080p, 212–438,17 s) | 226,17 s | −15,9 LUFS | −4,3 dBTP |

  Der Ton ist AAC mit 320 kbit/s. Die Spitze von −2,4 dBTP stammt aus dem Prolog Runde 12, der ohne Limiter unverändert bleibt.
- **Übergang 27 s:** Auf den nahen Donner folgt das leise Cello von Block 1 (−14 → −26 dB). Das ist gewollt, beim Hören prüfen.
- **Spracherkennung über die ganze Spur:** 0 Wörter.
- Die frühere Vorschau auf Bild v8 (`folge-01-elevenlabs_720p.mp4`) ist entfernt, die v12-Fassungen ersetzen sie.

Neu bauen: `PROLOG_WAV=<Prolog Runde 12>/out/music.wav python3 mischen.py`, dann die drei Videos mit `-c:v copy` belegen. `FASSUNG=v8` und ohne `PROLOG_WAV` ergibt die alte Fassung.
