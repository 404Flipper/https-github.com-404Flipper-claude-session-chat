# Block 01 – Teil A Rest (Einst. 6–10) · v1

**Datei:** `block-01.mp4` · 1920×1080 · 24 fps · 23,0 s · 14,7 MB · ohne Sprechausgabe, Untertitel aktiv, Atmo, Geräusche und Musik; an den Satzstellen sind Bett und Musik um 6 dB abgesenkt.
**Szenen:** `szenen/block-01/e006–e010.json`, Block: `szenen/block-01/block.json`.
**Gebaut mit:** `python3 -m zeichenwerkstatt block ../folge-01/szenen/block-01/block.json ../folge-01/ergebnis/block-01/v1` (neuer Werkstatt-Befehl).
**Zeiten der Sätze:** `zeiten.json` (Start und Ende je Satz im Block, für die Aufnahmen). **Keyframes:** `keyframes/`, je Einstellung Anfang, Mitte und Ende.

| Nr | Dauer | Umsetzung | Ton |
|---|---|---|---|
| 6 | 5 s | Hain (HG2). Calis Hand als Nahaufnahme aus dem Sheet (Ausschnitt, 3-fach hochgerechnet und nachgeschärft), die Beere sitzt in der Faust. Langsamer Zoom 1 → 1,15. **Notlösung → GEMINI.** | Hain-Atmo (Wind, Grillen, Laub) |
| 7 | 5 s | Donnerfelsen (HG10, Prolog-Ebenen). Max im Profil (`max_ansicht2`), Bildausschnitt Brust bis Knie mit Blick auf den Gürtel mit den Büscheln. Der Kopf liegt außerhalb des Bildes, **der Mund ist also nie sichtbar**. Wind im Westensaum. | Wind am Fels |
| 8 | 5 s | Calis Augen (Sheet-Ausschnitt, ohne Narbe) vor HG12. Ab 1,4 s verengen sich die Lider (neue Werkstatt-Option `lider`), dazu leichter Zoom. Der Mund liegt außerhalb des Ausschnitts. | Herzschlag bei 1,4 s und 2,4 s |
| 9 | 4 s | Max' Augen mit oranger Bemalung (Ausschnitt oberhalb der Hauer, **Mund nicht im Bild**). Die Lider verengen sich ab 0,8 s. | zweiter Herzschlag bei 0,8 s |
| 10 | 4 s | Der Alte Baum als Gegenlicht-Silhouette (`silhouette_muster`) vor HG12 mit Speedlines; ab 1,0 s der Titel „BEERENKRIEG“ (neuer Effekt `schrift`). | Wusch beim Schnitt, Orchesterschlag mit dem Titel |

## Gemessen
- Schnitte bei 5 / 10 / 15 / 19 s.
- Eigene Bilder:

  | Einst. | Eigene Bilder | Art |
  |---|---|---|
  | 6 | 91 in 5 s | Kamerafahrt (Zoom) |
  | 7 | 59 in 5 s | |
  | 8 | 55 in 5 s | |
  | 9 | 42 in 4 s | |
  | 10 | 48 in 4 s | Speedlines und Titel auf Zweien |

- Lautheit −14,7 LUFS (loudnorm auf −16; bei 23 s Länge liegt der Wert etwas darüber).

## Offen / Notlösungen
- 6, 8, 9 sind Nahaufnahmen aus 800-px-Sheets: hochgerechnet und nachgeschärft, aber weicher als die Totalen. Sie stehen in `ergebnis/GEMINI-NACHARBEIT.md`.
- 8/9: Das Verengen der Augen ist ein Warp des Lidbandes, keine neu gezeichneten Lider.
- Der Titel ist eine einfache Schrift mit Kontur. Sobald die Titelkarte aus `effekte_kampf.py` da ist, kann sie sie ersetzen.
