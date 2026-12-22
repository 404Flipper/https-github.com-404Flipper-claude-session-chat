# Nachprüfung Block 01 v2 (Einst. 6–10) und Vergleich Prolog v9 alt/neu

Geprüft: `ergebnis/block-01/v2/block-01.mp4` (Branch `claude/beerenkrieg-studio`, Commit 74739d2), nur die Befunde 1–10 aus `block-01-v1-bericht.md`. Bilder: `block-01-v2/`.

## Befunde 1–10

| Nr | Status | Befund v2 |
|---|---|---|
| 1 Muss Schleuderrest 6 | **erledigt** | Asset E eingesetzt, Faust mit Beere ohne Schleuder |
| 2 Muss Papierweiß 7 | **erledigt** | zwischen den Seilschlaufen ist Hintergrund zu sehen |
| 3 Muss Bildrand 8 | **erledigt** | kein HG12-Streifen am linken Rand (10,3 / 13,5 s) |
| 4 Muss Teller 10 | **erledigt** | Silhouette endet an der Wurzellinie, Fuß unter dem Bildrand, kein Saum |
| 5 Sollte Titel 10 | **erledigt** | Titel mit dem Orchesterschlag, mittig über dem Baum |
| 6 Sollte Untertitel | **erledigt** | Inter SemiBold 46 px, Kontur, Off kursiv |
| 7 Sollte Robensaum 6 | **erledigt** | kein heller Streifen am linken Rand |
| 8 Sollte Oberkante 9 | **erledigt** | Ausschnitt reicht bis zur Oberkante |
| 9 Sollte Ton | **erledigt** | −16,7 LUFS, −2,6 dBFS; Schnitte unverändert bei 5/10/15/19 s |
| 10 Kann NOTIZ | **erledigt** | richtiggestellt |

Einst. 12 (6 Büschel) gehört zu Block 02 und wird dort nachgeprüft (in Block 02 v1 waren am Anfang alle 6 sichtbar).

## Neu: Augenfarbe Cali (Hinweis an Phil)

In Einst. 8 sind Calis Augen **grau** (Bild `e8_augen_grau_t12.0.png`, 0 % grüne Pixel im Bild). Das abgenommene Asset A (`cali_front_v9.png`, für 18/30/46 usw.) zeigt **grüne** Augen. Das Model Sheet `cali.png` hat graue bis graugrüne Augen, die Serienregel nennt „grüne Augen“. Diese Abweichung steht nicht in `SERIENREGELN-entscheidungen.md`.

- Nach Phils Grundsatz (Aussehen = Sheet) wären die Augen grau. Dann müsste Asset A zurückgefärbt werden.
- Nach der Serienregel wären sie grün. Dann müsste der Augenausschnitt in 8 (und 47, 60a, 73, 86-Selin nicht betroffen) grün werden.
- **Entscheidung nötig.** Bis dahin ist es ein Sollte: In der Folge muss die Augenfarbe überall gleich sein.

## Urteil Block 01 v2

**FREIGABE** (mit dem offenen Hinweis zur Augenfarbe, der für alle Cali-Augen gilt).

## Stichprobe Prolog v9 alt (af4a89c) gegen neu gemischt (7559132)

Pixeldifferenz je Bild (RGB, 0–255):

| Zeit | Mittel | Max | Pixel mit Differenz > 8 |
|---|---|---|---|
| 0,5 s | 1,3 | 30 | 0,64 % |
| 2,0 s | 1,8 | 48 | 1,21 % |
| 4,0 s | 1,8 | 51 | 1,22 % |
| 5,8 s | 1,8 | 23 | 1,29 % |
| 24,5 s (Einst. 5) | 0,0 | 0 | 0 % |

Die Differenz in Einst. 1 ist zum größten Teil gleichmäßiges Rauschen der Neukodierung (Korn) über das ganze Bild. **Eine echte Änderung** gibt es nur am Baumfuß: Die dunkle Kontaktschattenlinie unter den Wurzeln ist im neuen Bild etwas weicher und heller (Differenzbild `prolog-v9_differenz_x10_t2.0.png`, Vergleich `prolog-v9_baumfuss_alt-neu_t2.0.png`). Der Baum steht weiterhin auf dem Hügel, es gibt keinen Teller und keinen Saum. **„Bild identisch“ trifft also nicht ganz zu, die Abweichung ist aber unkritisch.** Die Freigabe von Prolog v9 bleibt bestehen.
