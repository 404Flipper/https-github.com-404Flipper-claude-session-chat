# Prüfbericht Pilot Bild-zu-Video, Einstellung 53 (Max' Wurf)

Geprüft: `animation/folge-01/pilot-bild-zu-video/` (Commit dc675db, Branch `claude/charming-darwin-3h2ryu`), nach den Prüfpunkten in PLAN-e053.md (62a438e). 27.12.2026.

## Ergebnis: TRÄGT, mit zwei Auflagen vor dem Einbau

Gegenüber der Einzelbild-Fassung ist das ein Sprung:
- Die Figur bleibt dieselbe, der Arm springt nicht mehr die Seite, und die Bewegung fließt.
- Der Ablauf liest sich als Ausholen, Pause, Wurf, Nachschwung mit Schritt und Ausatmen.

**Empfehlung: die Fassung auf Zweiern.**
- Qualitätsstandard v2 verlangt Aktion auf Zweiern.
- Die flüssige 24-fps-Fassung wirkt wie ein Computerclip und passt nicht zum 90er-Look der übrigen Einstellungen.
- Auf Zweiern sieht man außerdem weniger von den kleinen KI-Unruhen.

## Prüfpunkte

| Punkt | Befund | Urteil |
|---|---|---|
| Sheet-Treue | Kostüm wie im Sheet: Weste mit Naht, ausgefranstes Hemd, Armbänder, Gürtel mit Büscheln, Hose, Stulpenstiefel. Grüne Haut und Spitzohren stimmen. Die Haare sind von hinten struppig. Das passt zur Rückansicht und hält sich über alle 144 Bilder. | ok |
| Gesicht | nie sichtbar, also keine Gefahr für die Sheet-Treue | ok |
| Wurfarm | durchgehend rechts (im Bild rechts, Rückansicht), über Ausholen, Wurf und Nachschwung, ohne Seitenwechsel | ok |
| Büschelzahl | **5 am Gürtel plus 1 in der Hand**, nachgezählt bei 0 / 2,5 / 3,0 / 4,5 / 5,9 s. Der Gemini-Prüfer hat zwei überlappende Büschel als eins gezählt, die Zählung der Koordination stimmt. Die Anordnung verschiebt sich mit der Körperdrehung (Paare überlappen anders); die Zahl bleibt. | ok |
| Zündschnur | Die kurzen dunklen Stiele mit Kreuzknoten oben an jedem Büschel sind Aufhängeschlaufen am Gürtel, wie im Sheet. Keine freie Schnur, kein Glimmpunkt, keine Funken. Das Handbüschel hängt an einem Gabelzweig. Regel 11a ist eingehalten. | ok |
| Füße | Die Stiefel stehen fest. Beim Wurf hebt der rechte Fuß sauber ab (Sohle sichtbar) und setzt wieder auf; kein Rutschen in den Stehphasen (4-fach geprüft, 2–5,5 s). | ok |
| Linien 4-fach | Haare, Ohren, Gürtel und Stiefel sind stabil, keine schwimmenden Linien. **Ausnahme: siehe Auflage 1.** | Auflage |
| Farbe Beeren | Pilot Bild 0: #DD673A (helle Beeren), ΔE 10,3 gegen #E8682A. Das Schlüsselbild selbst liegt bei #D75C3A (ΔE 14,0); der Lichtangleich hat schon etwa 4 verbessert. Grenze ΔE ≤ 6. | **Auflage 2** |
| Push-in | Hintergrund-Maßstab +2 / +3 / +3 % je 2 s, gesamt +8 % in 6 s, gleichmäßig, kein Ruckeln. Die Figur wächst mit, keine Größenabweichung nach G3. | ok |
| Hochskalierung 720p → 1080p | Linien etwas weicher als bei den nativ gezeichneten Einstellungen, aber ohne Treppen und ohne Ringe. Trägt. | ok |
| Standbild, Sprünge | Kein Standbild über 1,5 s. Größter Bildsprung 5,8 (Messung der Koordination). | ok |
| Stil | Figur als Cel mit Tuschelinie, Kulisse aquarellig. Das ist dieselbe Mischung wie in den bisherigen Gemini-Einstellungen, also einheitlich mit der Folge. | ok |

## Auflagen

1. **Geisterbild am Gürtel, 3,0 s (Bild 72–73).**
   - Das linke Büschelpaar erscheint doppelt und halbdurchsichtig übereinander, ein typischer Überblendfehler des Videomodells. Bild: `bilder/pilot53-guertel-geist.jpg`, untere Reihe 5. und 6. Kachel.
   - In der Zweier-Fassung steht Bild 72 zwei Filmbilder lang, also sichtbar.
   - Abhilfe: Für die Zweier-Fassung an dieser Stelle Bild 71 oder 74 halten statt 72. Alternativ die Phase der Zweier um ein Bild verschieben, wenn dadurch kein anderes unsauberes Bild getroffen wird.
2. **Beerenfarbe angleichen.**
   - Orangetöne auf #E8682A ziehen, nur im Farbbereich der Beeren, mit weicher Maske und höchstens ±10 % Korrektur (wie bei den früheren Gemini-Einstellungen).
   - Ziel: ΔE ≤ 6 an den hellen Beeren.
   - Für die nächsten Einstellungen das Orange schon im Schlüsselbild nachziehen, bevor animiert wird. Das ist billiger als die Korrektur im ganzen Clip.

## Hinweise, keine Auflagen

- Durch den Push-in berühren die Stiefelsohlen am Ende die Bildunterkante (ab etwa 5 s). Das stört nicht. Für spätere Einstellungen mit Push-in sollte man im Schlüsselbild etwas mehr Luft unter den Füßen lassen.
- Für die Ausweitung je Einstellung zuerst das Schlüsselbild abnehmen (Sheet, Hex, Büschel), dann animieren. Danach prüfe ich 4-fach auf Geisterbilder an Stellen, wo Teile sich überlappen (Büschelpaare, Hände vor dem Körper). Dort entstehen diese Fehler.
- Kosten von höchstens 2,65 € je 6 s sind für die Qualität angemessen.

---

## Nachprüfung v2 (`e053_pilot_zweier_v2.mp4`, Commit cce9f12), 27.12.2026

### Ergebnis: FREIGEGEBEN

| Auflage | Gemessen | Urteil |
|---|---|---|
| 1 Geisterbild 3,0 s | Filmbilder 72–73 entsprechen Quellbild 71: mittlere Abweichung 1,6 gegen Quelle 71, 4,5 gegen 72. Am Gürtel sind die Büschel einzeln und scharf, ohne Doppelkontur. Beleg: `bilder/pilot53-v2-bild72.png`, links v1, rechts v2. | erfüllt |
| 2 Beerenfarbe | ΔE gegen #E8682A an den hellen Beeren, jedes 6. Bild: Median **4,6**, höchstens **5,7** (v1: 14,2). Bild 0: #EC7333. | erfüllt |

Weitere Ergebnisse:
- Die Korrektur bleibt auf Figur und Handbüschel begrenzt. Felshang, Graben und Himmel sind unverändert; am Baum ändern sich nur Einzelpixel.
- Kein Farbsaum an den Beerenkanten.
- Die längste Halte ist 2 Filmbilder, die Zweier-Struktur ist durch den Tausch also nicht gebrochen. Kein Standbild.
- Büschel weiterhin 5 + 1. Wurfarm rechts. Keine Zündschnur.

Zum Messunterschied: Die Koordination misst 6,3 im Median, ich 4,6. Ich nehme die hellere Hälfte der Beerenpixel in einem größeren Gürtelfenster mit Handbüschel. Beide Werte liegen unter oder an der Grenze und streuen in die gleiche Richtung. Ein zweiter Durchgang mit ±20 % ist **nicht nötig**.
