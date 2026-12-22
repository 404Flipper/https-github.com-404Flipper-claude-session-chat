# Beerenkrieg – Folge 1, Gesamtfassung

Datei: `beerenkrieg-f01-gesamt.mp4`, 1920×1080, 24 fps, **7:20 min (440,0 s)**, 49,2 MB (2-Pass H.264, 760 kbit/s Video, AAC 128 kbit/s). Keine Sprachausgabe; Untertitel, Atmo, Geräusche und Musik sind enthalten.

## Messung
- Lautheit **−16,5 LUFS**, True Peak **−1,5 dBTP**, beides im Standard (−16 ± 1, ≤ −1).
- Absenkung unter den Sätzen, Blöcke 01–08: mindestens **8,2 dB** in jeder Satzgruppe (`ton_pruefung.json`, Referenz ist das Bett davor). Vor dem ersten Satz von Block 02 liegt die stille Titelkarte, dort dient das Bett danach als Referenz.
- Prolog: Der Ton ist der freigegebene Prologton (v8/v9), unverändert. Die Absenkung dort liegt bei 2,4–11,8 dB je Satz. Soll der Prolog nachträglich auf den Blockstandard (≥ 6 dB) gebracht werden, lässt sich die Musik dort neu ducken.

## Übergänge
Der Ton der Blöcke 01–08 ist für die Gesamtfassung in einem Durchgang neu gemischt, mit denselben Szenen, Atmos, Geräuschen, Akkorden und Regeln. Dadurch gibt es an den Blockgrenzen weder Aus- und Einblendungen noch Lautstärkesprünge. Der Prologton schließt nahtlos an. Danach ist alles linear auf −16 LUFS normiert, mit Limiter. Das Skript liegt unter `szenen/gesamt_zusammensetzen.py`.

## Verwendete Fassungen
| Teil | Fassung | Stand |
|---|---|---|
| Prolog (Einst. 1–5) | `ergebnis/v9` | freigegeben |
| Block 01 (6–10) | `ergebnis/block-01/v2` | freigegeben |
| Block 02 (11–22) | `ergebnis/block-02/v3` | freigegeben |
| Block 03 (23–33, 27a) | `ergebnis/block-03/v2` | freigegeben. Die Krone im Plan-Asset (KANN) ist neu, aber Block 03 ist damit noch nicht neu gerendert: In 23/24 steht noch die Krone mit Innenbögen. |
| Block 04 (34–43) | `ergebnis/block-04/v3` | freigegeben |
| Block 05 (44–55a) | `ergebnis/block-05/v3` | freigegeben |
| Block 06 (56–68) | `ergebnis/block-06/v3` | v2 freigegeben mit Auflage 57, v3 setzt die Auflage um und liegt bei der Kontrolle |
| Block 07 (69–79) | `ergebnis/block-07/v2` | freigegeben |
| Block 08 (80–86) | `ergebnis/block-08/v2` | v1 freigegeben mit Auflage 82/83, v2 setzt sie um und liegt bei der Kontrolle |

## Offen
- **Einst. 59 ist ein Platzhalter** (Toni rennt geduckt), bis Asset N abgenommen ist.
- GEMINI-Kandidaten: siehe `ergebnis/GEMINI-NACHARBEIT.md` und die NOTIZ der einzelnen Blöcke.
