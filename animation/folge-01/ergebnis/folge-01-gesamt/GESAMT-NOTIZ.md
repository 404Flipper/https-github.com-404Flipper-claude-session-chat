# Beerenkrieg – Folge 1, Gesamtfassung

Länge **7:20 min (440,0 s)**, 24 fps. Keine Sprachausgabe; enthalten sind Untertitel, Atmo, Geräusche und Musik.

## Dateien
| Datei | Inhalt | Auflösung | Länge | Video | Audio | Größe |
|---|---|---|---|---|---|---|
| `folge-01-gesamt_teil1.mp4` | **Hauptfassung Teil 1:** Prolog – Block 04 (Einst. 1–43) | 1920×1080 | 0:00–3:32 (212,0 s) | H.264 2-Pass, 1650 kbit/s | AAC 160 kbit/s | 48,1 MB |
| `folge-01-gesamt_teil2.mp4` | **Hauptfassung Teil 2:** Block 05 – 08 (Einst. 44–86) | 1920×1080 | 3:32–7:20 (228,0 s) | H.264 2-Pass, 1520 kbit/s | AAC 160 kbit/s | 48,1 MB |
| `folge-01-gesamt_720p.mp4` | Ansichtskopie, durchgehend | 1280×720 | 7:20 | H.264 2-Pass, 740 kbit/s | AAC 128 kbit/s | 48,0 MB |

Die frühere Einzeldatei `beerenkrieg-f01-gesamt.mp4` (1080p mit 760 kbit/s) ist **ersetzt und entfernt**. Für Tuschekanten war die Bitrate zu knapp.

Der Schnitt zwischen Teil 1 und Teil 2 liegt genau auf dem Ende von Block 04. Beide Teile stammen aus derselben durchgehenden Tonspur. An der Teilgrenze gibt es daher weder einen Pegelsprung noch eine Blende.

## Ton (gemessen über die ganze Folge)
- Master-Tonspur: **−16,1 LUFS**, True Peak −3,0 dBTP.
- Encodierte durchgehende Fassung (720p, AAC): **−16,5 LUFS**, True Peak **−1,3 dBTP**. Beides im Standard (−16 ± 1, ≤ −1).
- Teil 1 und Teil 2 tragen dieselbe Tonspur, geschnitten bei 212,0 s. Einzeln gemessen liegen sie bei −18,2 bzw. −15,4 LUFS: Der erste Teil ist ruhiger, der zweite enthält den Kampf. Der Standard gilt laut Anordnung für die ganze Folge.
- Die Absenkung unter den Sätzen beträgt in allen 51 Satzgruppen mindestens **8,1 dB**, auch im Prolog. Werte je Satz: `ton_pruefung.json`.

## Kantenprüfung (4-fach)
In `kantenpruefung/` liegt je ein Bild für 47 und 86, jeweils der Bildausschnitt mit der größten Kantendichte (86: Auge in Nahaufnahme). Jedes Bild zeigt drei Streifen untereinander:
1. Master, crf 16
2. 1080p-Teil
3. 720p-Fassung (Ausschnitt entsprechend)

Ergebnis: In keiner Fassung gibt es Blockartefakte, Ringing oder ausgefranste Tuschelinien. Die Irisstriche in 86 bleiben auch in 720p getrennt. Die Abweichung zum Master liegt bei PSNR 39,8/40,9 dB (1080p) und 38,7/40,0 dB (720p, gegen die 720p-Skalierung des Masters).

## Verwendete Fassungen
| Teil | Fassung | Stand |
|---|---|---|
| Prolog (Einst. 1–5) | `ergebnis/v10` | freigegeben. Bild = v9; Ton neu, Musik unter den Sätzen ≥ 9 dB geduckt |
| Block 01 (6–10) | `ergebnis/block-01/v2` | freigegeben |
| Block 02 (11–22) | `ergebnis/block-02/v3` | freigegeben |
| Block 03 (23–33, 27a) | `ergebnis/block-03/v2` | freigegeben. Die neue Plan-Krone ist KANN und noch nicht eingebaut. |
| Block 04 (34–43) | `ergebnis/block-04/v3` | freigegeben |
| Block 05 (44–55a) | `ergebnis/block-05/v3` | freigegeben |
| Block 06 (56–68) | `ergebnis/block-06/v4` | freigegeben. Asset N eingebaut, Einst. 59 ist kein Platzhalter mehr. |
| Block 07 (69–79) | `ergebnis/block-07/v2` | freigegeben |
| Block 08 (80–86) | `ergebnis/block-08/v5` | freigegeben |

## Aufbau
Skript: `szenen/gesamt_zusammensetzen.py`.
- Die Blöcke 01–08 werden für die Gesamtfassung in einem Durchgang neu gemischt, mit denselben Szenen, Atmos, Geräuschen, Akkorden und Regeln. An den Blockgrenzen gibt es deshalb keine Blenden.
- Der Prologton v10 schließt nahtlos an.
- Danach wird linear auf −16 LUFS normiert, mit Limiter.
- Das Bild wird zuerst als Zwischenmaster mit crf 16 zusammengesetzt und dann je Fassung im 2-Pass-Verfahren encodiert.

## Offen
- KANN: Block 03 mit der neuen Plan-Krone, nach Rücksprache.
- GEMINI-Kandidaten: siehe `ergebnis/GEMINI-NACHARBEIT.md`.
