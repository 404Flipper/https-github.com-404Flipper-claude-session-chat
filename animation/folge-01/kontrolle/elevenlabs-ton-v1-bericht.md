# ElevenLabs-Tonspur Folge 1 (v1): Prüfung

Geprüft wurde Branch `claude/beerenkrieg-elevenlabs`, Commit baf9a95, Datei `ergebnis/folge-01-elevenlabs/folge-01-elevenlabs_720p.mp4`. Satzzeiten aus `ton-elevenlabs/zeitleiste.json` (66 Sätze).

**Ich habe nicht gehört, nur gemessen.** Ob Musik und Geräusche zu Bild und Stimmung passen und ob Baum und Hain nie bedrohlich klingen, kann ich daher nicht beurteilen. Das entscheidet Phils Ohr.

## Messungen

| Punkt | Messung | Urteil |
|---|---|---|
| Bild | Videostrom-MD5 identisch mit Gesamtfassung v8 (cc52f991…) | OK |
| Lautheit | −16,2 LUFS, LRA 13,5 LU, Spitze −4,1 dBFS | OK |
| Treffer | Die Hüllkurve steigt am Sollzeitpunkt und erreicht 50 ms später das Maximum:<br>• Explosion 55 (273,3 s) und 75 (377,5 s)<br>• Schild (248,0 s)<br>• Blitze (134,29 s)<br>• Gong (436,2 s, +0 ms)<br>• Trommel (118,4 s, +0 ms)<br>Titel 46,0 s: Die Musik bricht hart ab, danach folgt der Schlag. | OK |
| Schnitte | Sprünge > 8 dB nur bei 42, 100, 110, 262, 299, 436 s. 262 (Wurf 53), 436 (Gong) und 110 (Blockgrenze B03) sind gewollte Einsätze; 42, 100, 299 sind vermutlich Musikabschnitte. Beim Hören prüfen. | Hinweis |
| **Satzlücken** | 52 von 66 Sätzen mit Lücke ≥ 6 dB (vor oder nach dem Satz). Problemfälle siehe unten. **Die NOTIZ-Angabe „Bett im Satz ≤ −30,1 dBFS“ stimmt im fertigen Mix nicht:** Ich messe im Satz bis −18,3 dB. | **Muss** |
| Wind von links | Höhenband 3–7 kHz L−R je Block −0,8 … +1,4 dB. **Keine Richtung**: Die Atmo ist praktisch mittig. Die freigegebene Prolog-Spur der Musikabteilung hatte +3 … +9 dB. | Sollte |

## Satzlücken im Einzelnen (Hüllkurve 0,25 s um den Satz)

| Einst. | Satz | Befund |
|---|---|---|
| **79** (401,6 s) | „… Der Wind war falsch.“ | **Keine Lücke.** Das Bett liegt durchgehend bei −16 … −19 dB, auch im Satz. |
| **20** (95,4 s) | „Grimm fragt nie was …“ | Die ersten **1,2 s des Satzes laut** (−18 … −25 dB), erst dann fällt das Bett auf −33 dB. |
| **23** (110,8 s) | „Grimm vorn. Toni über den Hang …“ | Die ersten **≈ 1,5 s laut** (−18 … −23 dB), dann −29 … −35 dB. |
| **24** (116,4 s) | „Und Selin …“ | Die ersten ≈ 1 s laut (−18 dB), am Ende Spitze −14 dB (Vorlauf der Trommel 118,4 s) |
| 6, 7, 11, 13, 35, 37, 40, 59, 82, 83 | – | Bett im Satz −25 … −34 dB, die Lücke gegen das Umfeld liegt aber nur bei 2–6 dB, weil das Umfeld selbst leise ist (Schnitt bzw. Ausklang). Einzelne Geräuschspitzen im Satz (40: Kessel −18 dB) sind Handlung und vertretbar. |

Vermutung: In 20, 23 und 24 setzt die Absenkung **zu spät** ein, die Rampe beginnt erst am Satzanfang oder läuft zu langsam. In 79 greift sie gar nicht; vielleicht fehlt der Satz in der Steuerung oder er wird vom Abzugsthema überdeckt.

## Urteil

**Nicht freigegeben (1 Muss).**
- Lautheit, Spitze, Bild und Treffer sind sauber.
- Muss: Satzlücken in 79 (keine), 20, 23, 24 (zu spät).
- Sollte: Wind ohne Links-Richtung.

## Anweisungen

```
[F01 ElevenLabs · Satzlücken · Muss]
Ist: 79 ohne Absenkung; 20/23/24 erst 1–1,5 s nach Satzbeginn abgesenkt.
Soll: Absenkung -9 dB mit Rampe, die 0,3 s VOR Satzbeginn startet und am Satzbeginn voll greift;
      Musik UND Geräusche-Bett (außer Handlungsgeräusch) begrenzen. 79 in die Steuerung aufnehmen.
Prüfung: Hüllkurve 0,25 s ab Satzbeginn ≤ −28 dB in allen 66 Sätzen; Lücke ≥ 6 dB.

[F01 ElevenLabs · Wind · Sollte]
Atmo-Wind mit Richtung von links: Höhenband L−R ≥ +2 dB in Außenszenen.
```

## Nachprüfung Fassung 2 (Commit e249bbf)

| Punkt | Messung | Urteil |
|---|---|---|
| Bild | MD5 = v8 | OK |
| Lautheit | −16,3 LUFS, Spitze −4,4 dBFS. LRA 16,6 LU (v1 13,5); der Anstieg kommt von den jetzt tieferen Satzlücken. | OK |
| Satzlücken | 100-ms-Hüllkurve im Satz höchstens **−32,1 dB**, 0 von 66 über −28; alle 66 mit Lücke ≥ 6 dB. Die Problemfälle 79/20/23/24 liegen ab Satzbeginn bei −34 … −55 dB. | **erfüllt** |
| Wind von links | Höhenband L−R je Block: Prolog +0,4 · B01 +0,7 · B02 +4,1 · B03 +2,5 · B04 +2,8 · B05 +1,2 · B06 +0,3 · B07 +1,4 · B08 +0,5 dB. Im Mix bestimmen Musik und Geräusche das Höhenband, der Atmo-Anteil allein ist ohne Stems nicht messbar. Die Richtung ist in den ruhigen Außenblöcken (B02–B04) vorhanden. Weiter kippen würde die Balance verschieben. | Kann (akzeptiert) |

**ElevenLabs-Ton Fassung 2: FREIGEGEBEN (gemessen).** Klang, Stimmung und Wirkung (Baum und Hain nicht bedrohlich) sind ungehört; das entscheidet Phil beim Abhören. Kann: Wind im Prolog nach dem Abhören eventuell etwas weiter links.

## Nachprüfung Fassung 3 (Commit e366649, Musik neu ohne Gesang)

| Punkt | Messung | Urteil |
|---|---|---|
| Bild | MD5 = v8 | OK |
| Lautheit | −16,3 LUFS, Spitze −3,6 dBFS, LRA 15,9 LU | OK |
| Satzlücken | Hüllkurve im Satz höchstens −29,3 dB, 0 von 66 über −28, kleinste Lücke 6,8 dB | OK |
| Balance je Block | Gesamt-RMS gegenüber Fassung 2 nur ±0,8 dB verändert (Prolog −18,7 · B02 −24,5 · B05 −17,8 …). Die Dramaturgie ist erhalten: Lager am leisesten, Schlacht am lautesten. | OK |
| Harte Musikschlüsse | Vor dem Schlag Musik in den letzten 0,1 s: Titel 46,0 s −41,9 dB, Trommel 118,4 s −54,2 dB (beide klar abgerissen). Explosion 273,3 / 377,5 und Gong 436,2: Bett −25 … −27 dB, danach −7 … −8 dB, also 17–20 dB Sprung, der Schlag wirkt. | OK |
| Schnittsprünge > 8 dB | 42, 46, 100, 262, 299, 436 s, dieselben Stellen wie in Fassung 2, Einsätze bzw. Schläge | Hinweis (beim Hören) |
| Stimme/Sprache | Ein Spracherkenner steht mir nicht zur Verfügung. Ein Silbenrhythmus-Index (3–7-Hz-Modulation im Sprachband) unterscheidet Fassung 2 (mit gesungenem Prompt) nicht von Fassung 3, weil Pauke und Arpeggio im selben Rhythmus liegen. **Nicht aussagekräftig.** Das Scribe-Ergebnis der Abteilung (0 Wörter) ist der bessere Beleg. | nicht prüfbar |
| Stimmung je Block | ungehört | Phil |

**Fassung 3: FREIGEGEBEN (gemessen).** Ob die neue Musik die Stimmung trifft und wirklich frei von Gesang ist, entscheidet Phil beim Abhören.

---

## Fassung 5 auf Gesamtfassung v12 (Commit 5634a21), 28.12.2026: FREIGEGEBEN

| Punkt | Gemessen | Urteil |
|---|---|---|
| Bild | MD5 aller drei Dateien = v12 | ok |
| Lautheit / TP | 720p −16,3 / −2,4; Teil 1 −16,8 / −2,4; Teil 2 −15,9 / −4,3 (Teile 0,9 LU auseinander, im Rahmen ±1) | ok |
| Treffer (Toneinsatz gegen Bildsprung) | 055: 272,90 / 273,00 · 061 Wurf: 309,25 (Abwurf) · 074 Wurf: 373,30 (Abwurf im Dreier-Clip ca. 373,2) · 075: 376,54 / 376,58 · 075a: 379,97 / Impact ab 380,0 | alle innerhalb von 2–3 Bildern, ok |
| Übergang 27 s | Donner 2 −9 dB, Ausklang, dann Cello um −27 dB, ohne Loch | ok, gewollt |
| Stille | einziges Fenster unter −45 dB ist das Ende bei 438 s | ok, keine Satzlücken |
| Stimmung je Block | nicht messbar | Sir |

**Entscheidung Sir (30.12., an die Kontrolle): Für die Blöcke von Folge 1 gilt der ElevenLabs-Ton (Fassung 5, 5634a21).** Zusammen mit Prolog-Musik Runde 14. Folgen: v13/Bildvorlage mit ElevenLabs-Ton in den Blöcken; M&E-Stems (Sprecherpaket Teil 6) aus ElevenLabs-Ton + R14-Prolog neu rechnen; Kontrolle prüft beides erneut (Länge 438,167 s, Summe, Versatz, Stimmenfreiheit, −16 LUFS / TP ≤ −1).
