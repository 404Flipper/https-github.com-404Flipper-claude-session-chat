# Beerenkrieg – Leitmotive und Klangwelt

Die Musik-Bibel der Serie. Hier steht, **was** die Musik erzählt; **wann** sie in einer Folge spielt, steht allein in der Partitur der Folge (`studio/<projekt>/score.js`, Objekt `musik`). Wie man Filmmusik baut, steht in der Skill `beerenkrieg-musik`.

## Grundhaltung

- Ernst, aber kindgerecht: Die Musik nimmt das Spiel der Kinder so ernst wie die Kinder selbst. Sie klingt nach großer Fantasy-Schlacht, nie nach Parodie.
- 90er-Fantasy-Anime als Heimat (Record of Lodoss War, Escaflowne): Orchester mit Holzflöte, Harfe und Chor, modale Melodien. Darüber, wo es kracht, moderne Kino-Mittel (Braam, Taiko, Ostinato, Shepard).
- Tonart der Serie: **D-Dorisch** (D E F G A B C). Moll mit heller Sexte: ernst, aber nicht düster.
- Der Alte Baum und der Hain werden nie verwandelt, also wird auch ihr Thema nie verzerrt oder „böse“ gespielt.

## Leitmotive

Schreibweise: Note·Länge in Achteln.

| Motiv | Wer/Was | Melodie | Klangfarbe |
|---|---|---|---|
| **Der Alte Baum** (Hauptthema) | der Baum, die Beeren, das, worum alle kämpfen | A4·1 D5·1 E5·1 F5·2 E5·1 D5·1 C5·1 D5·4, Antwort: A5·1 G5·1 F5·1 E5·1 D5·4 | Holzflöte über Harfe und Liegeton D; Antwort in den Streichern |
| **Wacht vom Hain** | Cali und ihre Armee (links) | D5·1 F5·1 G5·1 A5·2 C6·1 A5·2, aufsteigend, leicht | Flöte, Harfe; Akkorde F → C (hell) |
| **Donnersippe** | Max und seine Armee (rechts) | D–F (kleine Terz) als tiefer Zweiton-Ruf, gehämmert | Blech-Braam auf D, Taiko-Puls, tiefer Chor auf „o“ |
| **Niemandsland** | das Schlachtfeld um den Hügel | kein Thema: Spiccato-Ostinato Dm → B → C → Dm, steigende Shepard-Spannung | Streicher kurz, Liegeton D mit Tremolo |
| **Echt** | die Realitätsschnitte, die Kinder als Kinder | das Hauptthema auf der Spieluhr, eine Oktave höher, allein | Spieluhr, sonst Stille |

Regel aus dem Rezeptbuch des Studios: ein Thema, viele Kostüme. Das Hauptthema kommt zurück als Spieluhr (Realität), als Chor (Sieg), als Blech (Höhepunkt), aber immer erkennbar.

## Zuordnung Seite und Stereo

Wacht vom Hain links im Bild, Donnersippe rechts: Wacht-Motive leicht links, Donnersippe-Motive leicht rechts im Stereobild (±0,2 bis ±0,3). Der Alte Baum steht in der Mitte.

## Stand je Folge

| Folge | Cues | Stand |
|---|---|---|
| 1, Prolog (Einst. 1–5) | 1M1 Der Alte Baum (0–11 s) · 1M2 Niemandsland (11–17 s) · 1M3 Wacht vom Hain (17–21,75 s) · 1M4 Donnersippe (21,75–27 s) | Bild v7 (229fe51), Runde 2 nach Kontrollbericht `v7-musik-bericht.md` (Auflagen eingearbeitet). **Von der Qualitätskontrolle freigegeben** (`kontrolle/v7-musik-2-bericht.md`); Endmischung mit Stimmen (−16 LUFS ± 1, TP ≤ −1 dBTP, Stimme/Musik ≥ 10 dB) wird nach Phils Aufnahmen nachgemessen. Ohne Stimmen; Ducking über die geplanten Satzzeiten. −19,3 LUFS ohne Stimme (Referenz mit Platzhaltern −16,0), TP −2,6 dBTP. Runde 3: freiwillige Kann-Punkte (E2 Blätter links, E5-Wind +3,5 dB), freigegeben mit Auflage (`kontrolle/v7-musik-3-bericht.md`). Runde 4: E5-Wind unter Satz 5 wieder auf dem Stand von Runde 2, −19,2 LUFS, TP −2,4 dBTP. **Runde 4 (cc66cfe) von der Qualitätskontrolle freigegeben** und ersetzt Runde 2 als gültige Spur (`kontrolle/v7-musik-3-bericht.md`, Nachprüfung Runde 4). Vorschau: `folge-01/ergebnis/v7-musik-4/`. Runde 5 (Wunsch des Nutzers): einheitliche Gesamtlautstärke per Lautheitsregelung, −16,0 LUFS, LRA 1,3 LU, Einstellungen −15,4 … −16,5 LUFS; Satzlücken dafür aufgefüllt (Fassung mit Platz für die Stimmen: `PLATZ_FUER_STIMME=1`). Runde 5 von der Kontrolle NICHT freigegeben (Pumpen, Effekte verfälscht, Satzlücken weg). Runde 6: Runde 4 + statischer Ausgleich je Abschnitt + sanfte Kompression 2:1 mit Seitenkette, −16,0 LUFS, LRA 6,2, Spanne 7,3 LU; Satzlücken, Treffer und Effekte erhalten. **Runde 6 (a4d61ff) von der Kontrolle freigegeben**, ersetzt Runde 4. Runde 7: Hauptspur bitgleich mit Runde 6 (die Ausklang-Änderung war wirkungslos), dazu Prüf-Mischung mit Platzhalter-Stimmen (−15,7 LUFS, LRA 6,6). Vorschau `folge-01/ergebnis/v7-musik-7/`. Kontrolle: Einheitlichkeit erledigt, LRA-Ziel zurückgenommen. ~~Entscheidung „Satzlücken bleiben“~~ aufgehoben am 26.12. (siehe Serienregel unten). Zuletzt freigegebene Spur ist Runde 6 (a4d61ff), noch MIT Satzlücken; Runde 8 ohne Satzlücken (Auftrag der Koordination): −16,0 LUFS, LRA 4,4 LU, TP −1,4 dBTP, Treffer 8/8. Vorschau `folge-01/ergebnis/v7-musik-8/`. **Runde 8 (c78d8a0) von der Kontrolle freigegeben** (`kontrolle/v7-musik-8-bericht.md`) und damit die gültige Spur. Runde 9: Glitzern 2 +2 dB, sonst gleich Runde 8, **von der Kontrolle freigegeben (e74eeda) und gültige Spur, bis Runde 10 geprüft ist**. **Runde 10: KI-Filmmusik und KI-Effekte (ElevenLabs)** auf Wunsch des Nutzers, Abschnittsplan an den Schnitten, Sprachband-Absenkung statt Satzlücken (Stimme ≥ 10,5 dB im Sprachband), −15,9 LUFS, LRA 2,8; Runde 10 technisch freigegeben; Runde 11 mit den Hinweisen (Donner 1 +3 dB, Master −0,5 dB): −16,4 LUFS, TP −1,6 dBTP. Vorschau `folge-01/ergebnis/v7-musik-11/`. **Runde 11 (a495c22) von der Kontrolle freigegeben und von Sir abgenommen (28.12.: „Musik gefällt mir“), auch ohne die Serien-Leitmotive. Gültige Spur des Prologs.** Runde 12 (Wunsch von Sir): dieselbe KI-Musik mit den Leitmotiven darüber (Baum-Thema Flöte, Antwort Streicher, Wacht Flöte, Donnersippe-Ruf Blech), −16,1 LUFS, TP −2,2 dBTP; Vorschau `folge-01/ergebnis/v7-musik-12/`. Nach Nacharbeit (Motive machen 0,3 s vor jedem Treffer Platz) **von der Kontrolle freigegeben (7e9effd) und von Sir übernommen (28.12.: „Leitmotive übernehmen“). Gültige Prolog-Musik ist Runde 12.** Runde 13 (Wunsch von Sir: Ton weniger eindimensional): ein eigener KI-Klangraum je Gesamtszene (Baum nah und warm, Niemandsland karg, Hain hell und weit, Donnersippe dunkel und schwer), −16,1 LUFS, LRA 3,6; Vorschau `folge-01/ergebnis/v7-musik-13/`. **Von der Kontrolle freigegeben (5c52be4)**; Sirs Höreindruck steht aus, bis dahin bleibt Runde 12 gültig. Runde 14 (Wunsch von Sir, ElevenLabs freigegeben): neue, vielfältigere Komposition (Baum frei, Niemandsland treibend ≈ 146 bpm, Höhepunkt schwer), Klangräume und Motive wie R13; −16,0 LUFS, LRA 5,0; Vorschau `folge-01/ergebnis/v7-musik-14/`, bei der Kontrolle. Die Runde-12-Komposition bleibt per `MUSIK_R12=1` abrufbar. **Runde 14 (dc3959c) von der Kontrolle freigegeben und von Sir übernommen (30.12.). Gültige Prolog-Musik ist Runde 14**; M&E-Stems (Sprecherpaket Teil 6) neu gerechnet, Blöcke nach Sirs zweiter Entscheidung mit ElevenLabs-Ton Fassung 5 (be4a5f8). |

Arbeitsregel (Sir, 28.12.2026): Vorschauen für Sir enthalten **keine Platzhalter-Stimmen**. Die Probe-Mischung mit Platzhaltern (`PRUEF_VO=1`) ist nur intern, für die Messung Stimme gegen Musik durch die Kontrolle.

Serienregel (Entscheidung von Sir, 26.12.2026, 20:56 Berlin; eingetragen in `animation/SERIENREGELN-entscheidungen.md`, Commit 304250b): **Keine Satzlücken.** In der ganzen Folge werden Musik und Atmo unter den Sätzen nicht mehr abgesenkt; die Prüfung „≥ 6 dB unter jedem Satz“ entfällt. Weiter gelten Lautheit, True Peak, Balance, Schnittsprünge, Treffer und kein Pumpen. Sie hebt die Regel „Satzlücken bleiben“ (23.12.) auf.
Folge für die Arbeit: Die Absenkung `musik.voFenster` in `song.js` wird abgeschaltet; die Einheitlichkeit kommt weiter aus statischem Ausgleich und sanfter Kompression, nicht aus schneller Regelung (Runde 5 pumpte). Die Regel „keine Melodie in der Stimmlage unter einem Satz“ bleibt Handwerk der Musikabteilung, ist aber keine Prüfbedingung mehr.

Festgelegt in dieser Fassung:
- Kino-Mittel (Braam, Orchesterschlag, Shepard) nur beim Donner. Der Trommelschlag in Einst. 1 bekommt Taiko, Becken und Streicher-Swell. Spannung in 1M2 entsteht aus Streicher-Crescendo und Paukenwirbel.
- Der erste Donner bricht das Wacht-Motiv hart ab: Die Donnersippe fällt der Wacht ins Wort. Der zweite Donner ist der lauteste Moment des Prologs.
- Nichts schlägt vor einem Schnitt an. Flächen setzen auf dem Schnitt ein, Ostinati enden 0,3 s davor.
- Der Wind kommt von links (Grundwind und heller Hauch links), Böen wandern mit dem Stoff von links nach rechts.
