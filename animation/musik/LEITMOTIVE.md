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
| 1, Prolog (Einst. 1–5) | 1M1 Der Alte Baum (0–11 s) · 1M2 Niemandsland (11–17 s) · 1M3 Wacht vom Hain (17–21,75 s) · 1M4 Donnersippe (21,75–27 s) | Auf Bild v7 (Studio 229fe51) gelegt, Zeiten aus `ev`/`S`/`vo` abgeleitet. Ohne Stimmen, Ducking über die geplanten Satzzeiten. −19,8 LUFS ohne Stimme (Referenz mit Platzhaltern −16,0), TP −1,5 dBTP. Vorschau: `folge-01/ergebnis/v7-musik/beerenkrieg-f01-prolog-v7-musik.mp4`, Messwerte und Notiz daneben. Bei der Qualitätskontrolle zur Prüfung. |

Neu in dieser Fassung: Der erste Donner bricht das Wacht-Motiv ab (die Donnersippe fällt der Wacht ins Wort); vor dem zweiten Donner bleiben 0,45 s ohne Taiko-Puls.
