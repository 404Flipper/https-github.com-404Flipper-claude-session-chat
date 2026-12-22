# Folge 1: Endabnahme der Gesamtfassung v1

Geprüft wurde Branch `claude/beerenkrieg-studio`, Commit 1a454f8, Ordner `ergebnis/folge-01-gesamt/`. Die Fassung besteht aus drei Dateien:
- `teil1` (1080p, 212,0 s, 5088 Bilder)
- `teil2` (1080p, 228,04 s, **5473 Bilder**)
- `720p` (439,99 s, 10 559 Bilder)

Gegenstücke waren die freigegebenen Blockdateien: Prolog v10, B01 v2, B02 v3, B03 v2, B04 v3, B05 v3, B06 v4, B07 v2, B08 v5.

Bilder: `gesamt-v1/`.

## A) Kurzurteil

**Nacharbeit (1 Muss).** Die gesamte Bildspur ist um **ein Bild verschoben**. Am Anfang steht ein zusätzliches Bild, deshalb beginnt `teil2` mit einem Blitzbild aus Einst. 43. Alles andere ist in Ordnung:
- Inhalt identisch mit den freigegebenen Blöcken.
- Saubere Blockübergänge.
- Ton im Standard.
- Untertitel vollständig.
- Kanten sauber.

## B) Prüfungen

| Punkt | Messung | Urteil |
|---|---|---|
| Inhalt = freigegebene Blöcke | Bildgenauer Vergleich (Bildnummern, 240×135) an Stichproben in allen 9 Teilen. Mit einem Bild Versatz liegt die PSNR bei 43–49 dB, also Encode-Unterschied, gleicher Inhalt. Auch die Zeitstichproben (4 je Block, 1080p und 720p) liegen nach Versatzkorrektur bei 41–43 dB. | erfüllt |
| **Bildversatz** | Bild N+1 der Gesamtfassung entspricht Bild N der Blockdatei, durchgehend vom Prolog (Bild 300) bis Block 08 (Bild 830). Folgen: (1) `teil1` endet ein Bild vor dem Ende von Block 04; (2) **`teil2` beginnt mit genau diesem letzten Bild von Einst. 43** (Bild 0 von `teil2` gegen das letzte Bild von `teil1`: 42 dB, gegen Block 05 Bild 0: 11,8 dB), also ein Blitzbild; (3) Bild gegen Ton: Bei der Explosion in 55 kommt der Bildsprung in Block 05 17 ms nach dem Ton-Einsatz, in der Gesamtfassung **68 ms** danach. | **Muss** (Blitzbild), Sync Sollte |
| Blockübergänge | An allen 7 Blockgrenzen ein einzelner, sauberer Schnitt, kein doppeltes Bild (nur gewollte Holds) | OK |
| Schnitt teil1/teil2 | Ton nahtlos (letzte und erste 20 ms −22,8 / −25,1 dB, gleiches Bett). Bild siehe Blitzbild. Im 720p bei 212 s nur ein sauberer Schnitt. | Muss (Bild) |
| Gesamtton | 1080p `teil1` + `teil2` zusammengesetzt: −16,5 LUFS, Spitze −1,6 dBFS. 720p: −16,5 LUFS, Spitze −1,3 dBFS. | OK |
| Absenkung | 51 Satzgruppen, eigene RMS-Messung. Zwei Gruppen fallen im Fenster vorher unter 6 dB: 50,8 s (davor die gewollte Stille nach der Titelkarte, danach 14 dB) und 317,1 s „Waaah!“ (davor der Treffer-Effekt; gegen das Bett bei 316,5 s ca. 7–10 dB). Beide in Ordnung. | OK |
| Titelkarte Ende B01 | Musik blendet bei 49,5 s für 0,5 s auf Stille, wie in der freigegebenen B01 v2: gewollt | OK |
| Untertitel | An allen 51 Satzgruppen (Start + 1 s) ist im unteren Bildband Schrift mit Kontur zu erkennen | OK |
| Kanten 47/86 | 1080p und 720p 4-fach (eigene Ausschnitte): Tuschelinien ohne Blockartefakte oder Ringing, die Irisstriche in 86 auch in 720p getrennt | OK |
| Kontinuität | Folgt aus dem bildgleichen Inhalt der freigegebenen Blöcke; Stichproben (Büschel, Kessel, Brille, Spritzer) wie in den Blockberichten | OK |

## C) Anweisung ans Studio

```
[Folge 1 · Gesamtfassung · Muss]
Ist: Die Bildspur hat am Anfang ein zusätzliches Bild. Alles ist um 1 Bild verschoben,
     teil2 beginnt mit dem letzten Bild von Einst. 43 (Blitzbild), Bild läuft 68 ms hinter dem Ton
     (Blockdatei: 17 ms).
Soll: Zwischenmaster ohne das zusätzliche erste Bild aufbauen, sodass Bild n der Gesamtfassung = Bild n der Blockfolge ist.
      Dann teil1 = Bilder 0–5087, teil2 = ab Bild 5088 (5472 Bilder), 720p = 10 560 Bilder.
Prüfung: teil2 Bild 0 = Block 05 Bild 0; Bild 300 = Prolog Bild 300; Explosion 55: Bild gegen Ton ≤ 20 ms.
```

## D) Urteil

**Gesamtfassung v1: Nacharbeit.** Es ist nur der Bildversatz zu beheben. Danach erwarte ich eine schnelle Nachprüfung (Bildnummern-Abgleich, teil2-Start, Sync).

## Nachprüfung v2 (Commit 392f6ac)

| Punkt | Messung | Urteil |
|---|---|---|
| Bildzahlen | `teil1` 5088, `teil2` 5472, `720p` 10 560 (gezählt) | erfüllt |
| Bildversatz | Bildgenaue Stichproben: Prolog 300, B02 700, B04 1170, B05 2, B06 800 (720p), B07 500, B08 830. Versatz 0, PSNR 43–47 dB. Wo ±1 auftritt, ist es ein Hold mit gleichem Bild. | erfüllt |
| teil2-Start | Bild 0–2 = Block 05 Bild 0–2 (48,7 / 48,4 / 47,0 dB), **kein Blitzbild**. Das letzte Bild von `teil1` = das letzte Bild von Block 04 (44,4 dB). | erfüllt |
| Sync | Explosion 55: Bild 17 ms nach dem Ton-Einsatz, gleich wie in der Blockdatei (< 1 Bild) | erfüllt |
| Ton 720p | −16,5 LUFS, Spitze −1,2 dBFS | OK |

**Gesamtfassung v2: FREIGEGEBEN.** Folge 1 ist damit abgenommen.
