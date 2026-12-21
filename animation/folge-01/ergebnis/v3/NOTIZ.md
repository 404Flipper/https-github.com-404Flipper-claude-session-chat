# Beerenkrieg F01 – Prolog, Einstellungen 1–5 · Lieferung v3

**Anlass:** Korrekturliste der Qualitätskontrolle (Bericht `kontrolle/v1-bericht.md` auf `claude/beerenkrieg-kontrolle`, übermittelt von der Koordination) und Entscheidungen in `animation/SERIENREGELN-entscheidungen.md`. Die Koordination hatte sie als „v2“ angefordert. Da `ergebnis/v2/` bereits die erste Werkstatt-Fassung enthält, liegt diese Runde als **v3** vor.

**Datei:** `beerenkrieg-f01-prolog-v3.mp4` · 1920×1080 · 24 fps · 27,0 s · H.264 (CRF 24, 34 MB) + AAC
**Ohne Sprache:** Auf Wunsch von Sir (über Zid) sind die Off-Stimmen nicht eingemischt. Hintergrundton und Musik bleiben, die Untertitel bleiben im Bild. Musik und Atmo werden unter den Sätzen weiter abgesenkt, damit die späteren Aufnahmen Platz haben (`OHNE_STIMME=1 node song.js` → `out/music_ohne_stimme.wav`).
**Keyframes:** `keyframes/`, Prüfzeitpunkte aus dem Bericht: 0,5 / 6,5 / 10,8 / 16,8 / 19,5 / 24,5 s, dazu Anfang/Ende je Einstellung, Trommelschlag 3,79 s und Glitzern 9,17 s.
**Szenen:** `szenen/v3/` (e01 und e03 unverändert aus v2, die Clips wurden wiederverwendet).

## Umsetzung der Anweisungen
| Nr | Punkt | Stand |
|---|---|---|
| 1 Muss | Einst. 5: Max-Silhouette aus der Seitenansicht `max_ansicht2.png` | Erledigt. Max steht rechts auf der Felskante und blickt nach links; die Sonne kommt von links. Im Lichtsaum sind Haartolle, Ohr- und Hauerkante, Weste, Beerendolden, Beutel und Seil zu sehen. Die Figur ist bei 24,5 s etwa 0,55 Bildhöhen groß und hat keine Rechteckkanten. Nicht gespiegelt, weil die Seitenansicht im Sheet schon nach links blickt. Echter Dreiviertel-Rücken: siehe „Offen“. |
| 2 Muss | Einst. 4: Calis Rückansicht in Sheet-Qualität, Kopf 20–30° nach rechts | Aus `cali_ansicht2.png` retuschiert (`figuren/cali/cali_rueck34.png`, Beschreibung `cali_rueck34.json`) und gespiegelt, damit er nach rechts blickt. Gesicht, Mütze, Tunika, Gürtel, Tasche, Hand und Schleuder sind mit dem Robengrau des Sheets übermalt. Von der Wange bleibt ein schmaler Rand, das Elfenohr ragt aus der Kapuze. Die Robe reicht bis zur Wade, mit den Originalfalten des Sheets, drei zusätzlichen Faltenbahnen und einer Schattenstufe. Hain, Stein und Position links sind unverändert. |
| 3 Muss | Einst. 2: freigestelltes Büschel aus der Referenz vor gemaltem Kronenausschnitt | Das große Büschel aus der Kronenmitte von `vogelbeerbaum-nah.jpg` ist freigestellt (`kulissen-ebenen/vogelbeerbaum-nah_bueschel.png`) und hängt vor einem anderen Kronenausschnitt derselben Datei. Es pendelt auf Zweien um seinen Stiel. **Gemessener Ausschlag 84 px = 4,4 % der Bildbreite.** Die drei Glitzer liegen bei 9,0, 9,5 und 10,25 s. Der Hintergrund ist um den Faktor 1,18 aufgehellt. |
| 4 Sollte | Einst. 5: rote Felskante aus der Referenz, im Gegenlicht abgedunkelt | Erledigt: Land-Ebene aus `wiese-mauer-baum.jpg` mit Helligkeit 0,62 und warmer Tönung. |
| 5 Sollte | Einst. 4: Kappenschirm entfernen | Erledigt; der Schirm ist ausgeschnitten bzw. übermalt. |
| 6 Sollte | Einst. 4: Laub in 3 Tiefenebenen, Lichtung rechts heller | Erledigt. Die Ebenen von hinten nach vorn: kleine, blasse, warme Tupfen; dann mittlere; vorn große, kühle, dunkle Büschel an den Seiten. Die Lichtung rechts ist offen und hell. Der Hain ist weiterhin eigene Malerei, weil es keine Referenz gibt. |
| 7 Sollte | Stimmen | Entfällt durch die Vorgabe von Sir. Pegel und Grundton der bisherigen TTS-Sätze stehen unten. |
| 8 Kann | Banner und Wimpel mit Pinseltextur | Nicht umgesetzt (Zeit). |
| 9 Kann | Kronenrand Einst. 1 auflockern | Nicht umgesetzt (Zeit). |
| Regeln | Cali ohne Narbe und ohne Schleuder; Max orange bemalt | Die Schleuder ist in beiden Rückansichten entfernt. Die Bemalung von Max ist in der Silhouette nicht sichtbar, das Randlicht ist warm-gelb, nicht rot. |

## Gemessen
- Schnitte bei 6 / 11 / 17 / 22 s; die Dauern stimmen.
- Eigene Bilder (mpdecimate):

  | Einstellung | Eigene Bilder in 5 s | pro Sekunde |
  |---|---|---|
  | 2 | 61 | 12 |
  | 4 | 61 | 12 |
  | 5 | 60 | 12 |

  Die Einstellungen 1 und 3 sind Kamerafahrten.
- Lautheit −16,1 LUFS (ohne Sprache).

## Off-Sätze (TTS-Referenz, nicht im Video)
Zeitplan für die eigenen Aufnahmen: der Satzbeginn im Film, dann die Länge der TTS-Fassung.

| Satz | Sprecher | Beginn | Länge | RMS | Spitze | Grundton |
|---|---|---|---|---|---|---|
| Das ist der Alte Baum. | Cali | 1,30 s | 1,35 s | −19,3 dBFS | −1,0 dBFS | 213 Hz |
| Wer ihn hält, hat Munition. | Max | 6,90 s | 1,57 s | −13,7 dBFS | −1,3 dBFS | 140 Hz |
| Wer ihn verliert, hat nichts. | Cali | 12,40 s | 1,45 s | −17,9 dBFS | −0,7 dBFS | 213 Hz |
| Früher gab es nur eine Armee. | Cali | 18,00 s | 1,81 s | −19,5 dBFS | −0,6 dBFS | 221 Hz |
| Meine Armee. Und mein kleiner Bruder war der Beste darin. | Max | 22,75 s | 3,01 s | −12,7 dBFS | −0,4 dBFS | 141 Hz |

Die Fassung mit TTS-Stimmen lässt sich jederzeit neu mischen: `node song.js` → `out/music.wav`.

## Offen / was nicht geht
- **Max als Dreiviertel-Rücken:** Lokal gibt es keine neue Zeichnung. Die Silhouette ist deshalb das Profil aus dem Sheet. Es liest sich als „nach links blickend gegen die Sonne“, ein echter Rückenanteil fehlt aber. Dafür bräuchte es `gemini` mit API-Schlüssel.
- **Calis Rückansicht** ist eine Retusche des Profils. Die übermalten Flächen sind flacher als die Strichzeichnung des Sheets. Eine echte Neuzeichnung ginge ebenfalls nur mit `gemini`.
- **Weichheit:** Die Nahaufnahmen in den Einstellungen 2 und 5 vergrößern 1024-px-Referenzen stark und wirken weich.
- Die Kann-Punkte 8 und 9 sind offen.
