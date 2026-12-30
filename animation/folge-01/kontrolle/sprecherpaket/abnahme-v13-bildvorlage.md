# Endprüfung Zeitcodes an v13 und Abnahme Bildvorlage (Studio 0762862)

## v13 Gesamtfassung (720p)
- 10 516 Bilder, 1280×720, 24 fps, H.264 – wie v12.
- Untertitel bildgenau vermessen (weißer Text mit dunkler Kontur im Untertitelband, Ein/Aus je Zeile): **66 Intervalle, 66/66 Zeilen innerhalb ±2 Bilder** gegen `F01_timecodes_v12.csv` (Stand v13); größte Abweichung 1 Bild.
- Alle 66 TC identisch mit Dialogbuch 40c39eb.
- Die sechs verschobenen Zeilen: B01-002 0/0, B04-001 0/0, B06-001 0/+1, B06-010 +1/0, B07-005 +1/+1, B07-006 0/+1 Bilder. 007 kursiv bestätigt.
- **Zeitcodes endabgenommen.**

## Bildvorlage `F01_bildvorlage_v13_720p.mp4`
- 10 516 Bilder, H.264, Ton ohne Stimmen, −16,2 LUFS / −1,8 dBTP.
- Eingebrannt (Sichtprüfung 33,5 / 160,3 / 386,9 s): Timecode oben links, Zeilen-ID mit Einstellung und Zeilenbalken oben rechts, Vorwarnung „gleich B04-001 in 1,2 s“. Lesbar, verdeckt keine Figur.
- 9 Block-Ausschnitte mit Start-TC im Dateinamen (Schema der Koordination).

## Vorbehalt
v13 und Bildvorlage tragen noch Prolog R12 und den bisherigen Block-Ton. Sir hat danach entschieden: **Prolog R14, Blöcke ElevenLabs-Ton (Fassung 5)**. Für die Sprecher reicht die Bildvorlage zum Timing (Bild und Zeitcodes ändern sich nicht); vor der Auslieferung des Pakets soll ihr Ton gegen die neue M&E getauscht werden. Die Gesamtfassung bekommt den neuen Ton als v14.

Urteil: **Teil 5 abgenommen** (Zeitcodes und Bildvorlage), Tontausch als Auflage.

## Nachtrag: Studio 47e2e5f – Ton nach Sirs Entscheidungen – **Auflage erfüllt**
- Videoströme von 720p und Bildvorlage MD5-gleich mit 0762862 → Untertitel-Prüfung (66/66 ±2 Bilder) gilt unverändert; Timecode-CSV unverändert.
- Ton v13 720p: 0–27 s gegen R14 (dc3959c) Versatz 0, −0,2 dB, Korrelation 0,997; ab 27 s gegen ElevenLabs Fassung 5 (5634a21) Versatz 0, −0,06 dB, Korrelation 0,999.
- Bildvorlage-Ton gegen v13: Versatz 0, Korrelation 0,992; Prolog ohne Stimmen (Sprachband max. +0,7 dB gegen R14-Vorschau); keine Satzlücke (leisestes 0,5-s-Fenster nur ganz am Anfang).
- Lautheit: 720p −16,3 LUFS / −2,4 dBTP, Bildvorlage −16,4 / −2,1 – bestätigt.
**v13 und Bildvorlage abgenommen.** Teil 6 (M&E) muss nach Neuberechnung denselben Ton ohne Stimmen liefern; Abgleich mit der Bildvorlage bei der M&E-Prüfung.

## Nachtrag 2: Studio 5bdc1d5 – M&E-Summe be4a5f8 eingesetzt – **abgenommen**
- Bild unverändert (MD5 720p c49ee019…, Bildvorlage 666c977a… wie 0762862).
- Ton gegen F01_ME_gesamt.flac (be4a5f8): 720p Versatz 0, −0,10 dB, Korrelation 0,998 (AAC 320k); Bildvorlage Versatz 0, −0,22 dB, Korrelation 0,989 (AAC 192k); Ausschnitt B06 ebenso, an der Episodenzeit 00:04:40:12 deckungsgleich.
- Restabweichung nur Codec; die verlustfreie Referenz für die Mischung ist F01_ME_gesamt.flac.
**Sprecherpaket Folge 1 vollständig abgenommen.**

## Nachtrag 3: Studio 9a500c9 – M&E 3e8f4b3 – **abgenommen**
- Bild unverändert (MD5 wie 0762862).
- Ton gegen F01_ME_gesamt.flac 3e8f4b3 bei 1-Sample-Auflösung: Prolog und Blöcke **Versatz 0** in 720p und Bildvorlage (Korrelation 720p 0,994/0,999; Bildvorlage 0,951/0,991).
- Bildvorlage-Prolog: −0,76 dB, Rest −10 dB, fast nur über 4 kHz (AAC 192k, oberhalb 16 kHz beschnitten); unter 4 kHz −19 dB. Für die Bildvorlage als Abhör- und Timing-Spur unerheblich; maßgeblich für die Mischung ist die FLAC.
**Sprecherpaket Folge 1 endgültig abgenommen.**
