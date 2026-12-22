# Kontrollbericht – Folge 1, Block 01 (Einst. 6–10) · v1

Geprüft: `ergebnis/block-01/v1/block-01.mp4` (Branch `claude/beerenkrieg-studio`, Commit 9e8bb58; 1920×1080, 24 fps, 23,0 s), mit NOTIZ.md, zeiten.json und GEMINI-NACHARBEIT.md (6, 8, 9) gegen PRODUKTIONSPLAN.md, die Serienregel-Entscheidungen und die Konturregeln.

Geprüft habe ich:
- je Einstellung drei Standbilder
- 13 Ausschnitte 4-fach ohne Glättung
- Schnitte, eigene Bilder und Untertitelzeiten (aus dem Bild gemessen)
- Pegel unter den Sätzen

Bilder: `block-01-v1/`.

## A) Kurzurteil

Timing, Untertitelzeiten, Bewegung und Synchro-Regel stimmen. Es gibt **4 × Muss**:
- ein Schleuderrest in Calis Hand
- Papierweiß zwischen Max' Seilen
- ein ungefüllter Bildrand in 8
- der Baum-„Teller“ in 10

Dazu **5 × Sollte** (Titel, Untertitel-Schrift, Ton, Robenrand, Oberkante in 9) und **1 × Kann**. Die Notlösungen 6, 8, 9 sind weich (hochgerechnet), aber bis auf die genannten Punkte sauber.

## B) Allgemein (gemessen)

| Punkt | Messung | Urteil |
|---|---|---|
| Schnitte und Dauern | 5 / 10 / 15 / 19 s → 5 / 5 / 5 / 4 / 4 s | OK |
| Untertitel | sichtbar 0,67–3,67 · 5,75–8,25 · 12,83–14,75 · 16,75–18,83 s, deckt sich mit zeiten.json (±0,07 s) | OK |
| Eigene Bilder | 6: 91/5 s (Zoom) · 7: 59/5 s · 8: 55/5 s · 9: 42/4 s · 10: 48/4 s | OK, Figuren ≤ 12/s |
| Synchro-Regel | 6 nur Hand, 7 Kopf außerhalb des Bildes, 8/9 nur Augen, kein Mund | OK |
| Serienregeln | Cali ohne Narbe, Max orange bemalt (Lage wie im Sheet), Augenfarben wie im Sheet | OK, außer Schleuderrest (Muss 1) |
| Licht | Teil A golden/warm, Hain wie im Prolog | OK |
| Ton | −14,7 LUFS, Spitze −0,4 dBFS. Bett unter den Sätzen 6/7 nur 3–4 dB tiefer als daneben (−15,4 gegen −11,4 bzw. −18,1 gegen −15,3/−13,7), unter 8/9 6–11 dB | **Sollte** (siehe 7) |

## C) Mängel je Einstellung

| Einst. | Kategorie | Befund | Schwere |
|---|---|---|---|
| 6 | Kontinuität / Serienregel | In Calis Faust steht eine **schwarze Bogen- und Hakenlinie**: der Griff der Steinschleuder aus dem Sheet, nicht übermalt (x≈1000–1060, y 600–720 bei 2,5 s). Die Entscheidung sagt: Schleuder entfernen. Bild `e6_schleuderrest`. | Muss |
| 7 | Bildfehler | **Papierweiß** des Sheets steht zwischen den Seilschlaufen unten, ein senkrechter weißer Streifen (x 973–1000, y 925–1080 bei 7,5 s), auch in normaler Größe sichtbar. Bild `e7_papierweiss`. | Muss |
| 8 | Bildfehler | Der Augenausschnitt **füllt das Bild nicht**. Am linken Rand ist HG12 als brauner Streifen mit der Kante des Ausschnitts zu sehen (x 0–≈70 px bei 10,3 s, x 0–≈33 px bei 13,5 s, verschwindet mit dem Zoom). Bild `e8_bildrand`. | Muss |
| 10 | Kontur (wie Prolog N1) | Der Silhouettenbaum steht auf einem **flachen „Teller“** mit gerader Unterkante und Lichtsaum (x≈860–1240, y≈985–1000 bei 20,0 s). Das ist dieselbe Ursache wie Prolog N1: Boden in der Baumebene. Bild `e10_baumteller`. | Muss |
| 10 | Stil | Titel „BEERENKRIEG“ in einfacher Grotesk mit Kontur, oben rechts, hart eingeblendet. Die Titelkarte aus `effekte_kampf.py` (fe41edc) ist noch nicht eingesetzt. | Sollte |
| alle | Stil / Konsistenz | Die Untertitel nutzen eine **andere, fettere Schrift** als der Prolog (Prolog: Inter 46 px, Off kursiv). Bild `untertitel_prolog-vs-block01`. | Sollte |
| 6 | Kontur | Am linken Robenrand läuft ein **heller Saum** als senkrechter Streifen zwischen Robe und Hain (x≈95–110, y 465–615 bei 2,5 s). Bild `e6_robenrand`. | Sollte |
| 9 | Bildfehler | An der **Oberkante** zeigt sich ein 3–4 px hoher brauner Streifen (HG12), der Ausschnitt reicht nicht ganz bis oben. Bild `e9_oberkante`. | Sollte |
| 6–9 | Ton | Lautheit −14,7 LUFS und Spitze −0,4 dBFS, also über Prolog-Stand und Regel (TP ≤ −1). Die Absenkung unter den Sätzen 6 und 7 beträgt nur 3–4 dB statt der genannten 6 dB. | Sollte |
| 7 | Doku | Die NOTIZ nennt `max_ansicht2` (Profil), zu sehen ist die Vorderansicht (`max_ansicht1`: Schnürung mittig, beide Arme). Durch den Kopf außerhalb des Bildes ist das inhaltlich OK; „Blick auf den Gürtel“ ist so nicht lesbar. | Kann |

Hinweis für Block 02, Einst. 12 (genau 6 Büschel): In der Vorderansicht des Sheets sind weniger als 6 Büschel zu sehen. Für 12 müssen sichtbar 6 gesetzt werden.

## D) Anweisungen ans Studio (zum Kopieren)

```
[Folge 1 · Einst. 6 · Muss]
Ist: Schleudergriff aus dem Sheet als schwarze Bogen-/Hakenlinie in Calis Faust (x≈1000–1060, y 600–720 bei 2,5 s).
Soll: Griff vollständig mit Haut- und Fingerfarbe übermalen; Finger als geschlossene Faust mit Tuschelinie, die Beere zwischen Daumen und Zeigefinger.
Prüfung: Ausschnitt 2,5 s, 4-fach: keine Linie, die nicht zu Fingern oder Beere gehört.

[Folge 1 · Einst. 7 · Muss]
Ist: Papierweiß zwischen den Seilschlaufen (x 973–1000, y 925–1080 bei 7,5 s).
Soll: Freistellung von max_ansicht1 innerhalb der Seilschlaufen nachziehen (Innenflächen transparent), farbe_ausbluten und alpha_einziehen 2 px.
Prüfung: Ausschnitt 7,5 s unten Mitte, 4-fach: kein Weiß über 240 im Seilbereich.

[Folge 1 · Einst. 8 · Muss]
Ist: Linker Bildrand nicht gefüllt, HG12 und Ausschnittkante sichtbar (x 0–70 px bei 10,3 s).
Soll: Augenausschnitt so skalieren oder versetzen, dass er über die ganze Einstellung alle vier Bildränder um ≥ 20 px überdeckt.
Prüfung: Bilder 10,0 / 12,5 / 14,9 s: an keinem Rand HG12 sichtbar.

[Folge 1 · Einst. 10 · Muss]
Ist: Silhouettenbaum auf einem flachen Teller mit gerader Unterkante und Lichtsaum (x≈860–1240, y≈985–1000 bei 20,0 s).
Soll: Wie Prolog N1: Boden unter der Wurzellinie aus der Baumebene entfernen, Silhouette endet an den Wurzeln, kein Saum an der Unterkante (saum_aus_unten).
Prüfung: Ausschnitt 20,0 s am Baumfuß, 4-fach.

[Folge 1 · Einst. 10 · Sollte]
Ist: Titel als einfache Grotesk mit Kontur, hart eingeblendet.
Soll: Titelkarte aus effekte_kampf.py (fe41edc) einsetzen; Einblendung mit dem Orchesterschlag, Titel mittig über oder unter dem Baum, nicht am Bildrand.
Prüfung: Standbild 22,8 s.

[Folge 1 · alle · Sollte]
Ist: Untertitel in einer fetteren Schrift als im Prolog.
Soll: Gleiche Untertitel-Vorgabe wie Prolog v8: Inter 46 px, Kontur wie dort, unten mittig, Off-Sätze kursiv. Als Werkstatt-Standard für alle Blöcke festlegen.
Prüfung: Untertitel 2,5 s neben Prolog 24,5 s: gleiche Schrift und Größe.

[Folge 1 · Einst. 6 · Sollte]
Ist: Heller Saum am linken Robenrand (x≈95–110, y 465–615 bei 2,5 s).
Soll: alpha_einziehen 2–3 px und farbe_ausbluten auf der Cali-Ebene.
Prüfung: Ausschnitt 2,5 s, 4-fach: kein heller Streifen zwischen Robe und Hain.

[Folge 1 · Einst. 9 · Sollte]
Ist: 3–4 px hoher HG12-Streifen an der Oberkante.
Soll: Ausschnitt um ≥ 20 px über die Oberkante hinaus.
Prüfung: Bild 16,5 s, oberste 10 Zeilen.

[Folge 1 · Block-Ton · Sollte]
Ist: −14,7 LUFS, Spitze −0,4 dBFS; Absenkung unter den Sätzen 6/7 nur 3–4 dB.
Soll: Wie Prolog v8: −16 LUFS ± 1 ohne Stimme, True Peak ≤ −1 dBTP, Bett unter jedem Satz ≥ 6 dB tiefer als 0,8 s davor. (Die Musikabteilung ersetzt die Musik später; Atmo und Effekte bleiben.)
Prüfung: ebur128 und RMS-Messung je Satzfenster.

[Folge 1 · Einst. 7 · Kann]
Ist: NOTIZ nennt max_ansicht2, sichtbar ist max_ansicht1.
Soll: NOTIZ berichtigen.
```

Nicht ändern: Schnitte, Dauern, Untertitelzeiten, Bildausschnitte ohne Mund, Herzschläge, Speedlines in 10.

## E) Urteil

**Nacharbeit.** Die vier Muss-Punkte sind klein, aber in normaler Größe sichtbar. Die Nachprüfung erfolgt an den genannten Bildern. Notlösungen 6, 8 und 9 sind als GEMINI-Kandidaten korrekt eingetragen; ihre Weichheit werte ich nicht als Mangel.

## Grenzen

Ton nicht gehört, nur gemessen. Die Bildkoordinaten gelten für die genannten Zeitpunkte; in 6 und 8 wandern sie mit dem Zoom.
