# Pilot 53–55a (Gemini) v1: Prüfung nach Qualitätsstandard v2

Geprüft: Branch `claude/charming-darwin-3h2ryu`, Commit 3602d4f, `animation/folge-01/gemini/`. Bestand: 18 Max-Zeichnungen (e053), 8 Büschel-Zeichnungen (e054), Explosion und Blätter (e055), Ring (e055a), X-Sheets und `pilot_53-55a.mp4` (19 s, 1080p).

Maßstab: `referenzen/figuren/max.png`. Gemessen habe ich:
- Bounding Box und Fußpunkt je Zeichnung.
- Farbe von Haar und Beeren je Zeichnung.
- Lila bzw. Magenta-Pixel.
- Ausschnitte 2-fach auf Gold.

Bilder: `pilot-v1/`.

## A) Kurzurteil

**NICHT FREIGEGEBEN (3 Muss).** Bewegung und Aufbau sind ein großer Schritt nach vorn:
- echter Wurf mit Antizipation, Aktion und Nachschwung,
- Füße fest am Boden,
- Büschelzahl stimmt,
- kein Glimmpunkt.

Die Zeichnungen sind aber **farblich nicht konstant** und haben einen **lila Saum**.

## B) Einst. 53 (Max wirft, von hinten)

| Prüfung | Befund | Urteil |
|---|---|---|
| 1/2 Gezeichnet, keine Notlösung | 18 eigene Zeichnungen, Rückansicht laut Plan (Synchro) | OK |
| 7 Schlüsselposen | Stand 0–2 (Atmen), Antizipation 3–9 (Arm zurück, Hold 8/9 mit Zittern), Wurf 10–13 auf Zweiern mit Smear-Bogen, Nachschwung 14–17. Wurf ≥ 5 Zeichnungen. | OK |
| 5 Bildrate | Wurf auf Zweiern, sonst 4–6er-Halte; Video ≈ 11 eindeutige Bilder/s | OK |
| 6 Standbild | Längster Halt 20 Bilder (0,83 s) | OK |
| 9 Gleiten | Fußpunkt aller 18 Zeichnungen y 980–982 | OK |
| G1 Seite | Büschel und Wurf durchgehend in der rechten Hand | OK |
| G2 Büschel | Vor dem Wurf 5 am Gürtel + 1 in der Hand, danach 5 | OK |
| G3 Größe | Figurhöhe 682 → 657–664 px. Der Sprung um 3 % bei Zeichnung 3 ist das Einsinken der Antizipation, also gewollt. | OK |
| 11a Zündschnur | kein Docht, kein Glimmpunkt | OK |
| **3 Farbe Beeren** | Zeichnung 0–5 orange (Farbton ≈ 21°, wie im Sheet). Ab Zeichnung 6 driften die Beeren zu **dunkelrot bis weinrot/violett** (Farbton −3 … −42°). Am Gürtel sind in Zeichnung 16 alle fünf Büschel weinrot statt orange (`e053_z00_z16_farbdrift.png`). Im Video flackert die Büschelfarbe beim Wechsel der Zeichnungen. | **Muss** |
| **3 Farbe Haar** | Zeichnung 0–13 braun (RGB ≈ 87/63/45), Zeichnung 14–17 **graugrün-oliv** (≈ 82/78/66, ΔE deutlich > 6). Max' Haare wechseln beim Nachschwung die Farbe (`e053_z00_z14_haar.png`). | **Muss** |
| **G4 Saum** | Um die ganze Figur liegt eine **lila bzw. magentafarbene Konturlinie**, außen an Haar, Stiefeln und Fingern. Auch die Büschelstiele sind lila. 2 800–9 300 lila Pixel je Zeichnung; im Video an den Stiefeln als rosa Rand sichtbar (`e053_z08_saum.png`, `e053_video_stiefelsaum.png`). | **Muss** |
| 4 Bildsprache | Bodenschatten vorhanden, Licht warm angeglichen, Linie ähnlich wie im HG | OK |

## C) Einst. 54, 55, 55a

| Einst. | Befund | Urteil |
|---|---|---|
| 54 Büschel fliegt | Saubere Zeichnung, 8 Phasen auf Zweiern, wächst zur Kamera. Aber: Die Beeren sind **knallrot mit Glanzpunkt und haben ein Fiederblatt**, die Büschel am Gürtel orange ohne Blatt. Ein anderer Stil als 53 und das Sheet. | Sollte (Kontinuität Farbe/Form) |
| 55 Explosion | Kräftige, gezeichnete Cartoon-Explosion: Blitz → Feuerball → Rauch mit Glut → Rauchreste, auf Zweiern mit Ausklang. Der Baum ist unbeschädigt, die Blätter fallen. | OK |
| 55a Druckwelle | Ring mit radial freigelegtem Gras. Der Ring ist anfangs ein kleiner, dünner weißer Kreis (bei 16,2 s etwa 100 px) und liest sich dort eher wie eine Markierung als wie eine Druckwelle; später als Staubring gut. | Kann |
| Ton | Das Pilotvideo hat keine Tonspur, Prüfung beim Blockeinbau | – |

## D) Anweisungen

```
[Pilot · Einst. 53 · Muss] Farbkonstanz
Ist: Beeren ab Zeichnung 6 weinrot/violett statt orange; Haar in Zeichnung 14–17 graugrün statt braun.
Soll: Alle 18 Zeichnungen auf die Farbwerte von Zeichnung 0 bzw. das Sheet bringen (Palette fest vorgeben bzw. nachkolorieren):
      Beeren orange (Farbton 18–24°), Haar braun (≈ 87/63/45). ΔE ≤ 6 je Fläche gegen Zeichnung 0.
Prüfung: Farbe von Haar und Beeren je Zeichnung messen.

[Pilot · Einst. 53 · Muss] Lila Saum
Ist: Lila/magentafarbene Außenkontur und lila Büschelstiele (Gemini-Magenta-Hintergrund).
Soll: Despill vor dem Freistellen (Magenta → Kontur Dunkelbraun #2a1e1a), Alpha-Kante 1–2 px einziehen; Stiele braun wie im Sheet.
Prüfung: keine Pixel mit R>G+25 und B>G+25 an der Kante; 4-fach auf Gold sauber.

[Pilot · Einst. 54 · Sollte]
Ist: Rotes Glanzbüschel mit Blatt.
Soll: Dasselbe orange Büschel ohne Blatt wie am Gürtel in 53 (gleicher Stil, gleicher Farbton).
```

## E) Urteil

**Pilot v1: NICHT FREIGEGEBEN.** Bewegung, Kontinuität und Explosion erfüllen den neuen Standard. Was fehlt, ist die Farbkonstanz der Gemini-Zeichnungen und eine saubere Freistellung. Beides ist eine Nachbearbeitung, keine neue Zeichnung. Hinweis zur Gemini-Zweitprüfung gegen `max.png`: Sie hat diese Drift nicht erfasst. Ich empfehle, Farben dort **über alle Zeichnungen einer Folge** zu vergleichen, nicht nur jede Zeichnung einzeln gegen das Sheet.
