# Kontrollbericht – Folge 1, Prolog · Tonspur der Musikabteilung auf Bild v7

Geprüft: `ergebnis/v7-musik/beerenkrieg-f01-prolog-v7-musik.mp4` (Branch `claude/beerenkrieg-musik`, Commit 5c60ec7), dazu NOTIZ.md. Ohne Off-Stimmen, wie vorgesehen. Vergleich: `ergebnis/v7/` (Studio, Commit 229fe51).
**Nicht gehört, nur gemessen.** Gemessen habe ich:
- Lautheit nach EBU R128 und True Peak
- RMS in 100-ms-Fenstern, links und rechts getrennt
- Höhenband 3–9 kHz für Wind und Rascheln, mit L/R-Balance und Korrelation
- Einsatzerkennung über spektralen Fluss an allen Trefferpunkten
- Pegel an den Schnitten und unter den geplanten Satzfenstern aus NOTIZ.md v4

## A) Kurzurteil

Technisch sauber:
- Das Bild ist bitgleich mit v7.
- Kein Clipping, True Peak −1,5 dBTP.
- Keine Löcher oder Sprünge an den Schnitten.
- Unter jedem geplanten Satz wird das Bett deutlich abgesenkt.

Offen sind **0 × Muss**, **5 × Sollte** und **3 × Kann**:
- Donner 1 und Umhang-Böe 2 gehen in der Musik unter.
- Der Wind hat keine Richtung.
- Der lauteste und „kinohafteste“ Moment des Prologs ist der Trommelschlag am Baum, nicht der Donner am Ende.

## B) Prüfpunkte

### (b) Lautstärke und Balance

| Punkt | Messung | Urteil |
|---|---|---|
| Lautheit gesamt | −19,8 LUFS, LRA 10,4 LU, Spitze −1,5 dBFS, 0 Samples über 0,99 | **OK.** Ohne Stimme leiser zu bleiben, damit die Aufnahmen später ohne Neumischung auf ca. −16 LUFS kommen, halte ich für richtig. Bedingung: die Endmischung nachmessen (siehe Anweisung 8). |
| Platz für die Sprache | Bett im Satz gegen 0,8 s davor: Satz 1 −35,8/−26,8 · Satz 2 −34,2/−21,5 · Satz 3 −30,6/−23,1 · Satz 4 −33,2/−24,6 · Satz 5 −33,0/−26,6 dB | **OK.** 6–13 dB tiefer, keine Spitze im Satzfenster über −29 dB. |
| Übergänge an den Schnitten | 6 s: −17,6 → −18,9 · 11 s: −24,7 → −24,5 · 17 s: −22,2 → −24,6 · 22 s: −28,0 → −28,4 dB | **OK.** Höchstens 2,4 dB Sprung, keine Stille, kein Abriss. |
| Dramaturgie der Lautstärke | Lautester Moment: Trommelschlag-Treffer 3,7–4,1 s mit −11 bis −12 dB (100-ms-RMS). Donner 2 mit Orchesterschlag erreicht 26,0–26,2 s nur −15 bis −20 dB. | **Sollte.** Der Höhepunkt liegt am Anfang statt am Ende. Laut Konzept gehören die Kino-Mittel dem Donner. |

### (c) Kontinuität und Verdeckung der Soundeffekte

| Ereignis | Messung (Einsatzstärke im Mix, × Median) | Urteil |
|---|---|---|
| Trommelschlag 3,75 s | 3,730 s (−20 ms), 9,6× | OK, klar. |
| Harfe auf Schnitt 6,05 s | 6,030 s (−20 ms), 5,6× | OK. |
| Ostinato auf Schnitt 11,0 s | stärkster Einsatz schon bei 10,880 s (−120 ms = 3 Bilder vor dem Schnitt), 3,0× | **Kann.** Das könnte Shepard bzw. Fläche sein. Die NOTIZ nennt −40 ms. Prüfen, ob etwas vor dem Schnitt anschlägt. |
| Umhang-Böe 1 17,2 s | 17,180 s (−20 ms), 3,0× | OK. |
| Umhang-Böe 2 ~19,9–20,9 s | kaum nachweisbar (1,1×). Laut Abteilung −5,4 dB unter dem Wacht-Motiv | **Sollte**, verdeckt. |
| Donner 1 21,55/21,75 s | 1,2–1,3×, praktisch nicht nachweisbar; laut Abteilung −2,5 dB unter Musik | **Sollte**, verdeckt. Donner 1 ist der Bruch zwischen Wacht und Donnersippe, er muss hörbar sein. |
| Braam/Chor 22,25 s | 22,330 s (+80 ms), 1,6× | OK (weicher Einsatz). |
| Donner 2 25,95 s | 25,930 s (−20 ms), 3,5× | OK. |
| Wind von links | Höhenband 3–9 kHz L−R je Einst.: E1 −0,6 · E2 −1,9 · E3 −0,2 · E4 +0,1 · E5 −0,4 dB (v7-Original gleich) | **Sollte.** Der Wind hat keine hörbare Richtung, in E2 liegt er sogar leicht rechts. |
| Wind über die Einstellungen | Höhenband-Pegel E1 −38 · E2 −33 · E3 −37 · E4 −41 · **E5 −49 dB** | **Kann.** Auf dem Donnerfelsen bewegen sich Haar, Weste und Beutel im Wind, der Wind fällt dort aber um 8 dB gegenüber E4 ab. |

### (a) Stimmigkeit (nur Struktur, nicht gehört)

Die Besetzung (Liegeton, Harfe, Flöte, Streicher, Spiccato-Ostinato, Taiko, Chor) und die Aufteilung passen zur Vorgabe 90er-Fantasy-Anime und zum Bild:
- ruhige Heimat-Farbe am Baum
- Ostinato und Crescendo über dem Niemandsland
- helles Wacht-Motiv im Hain, das der Donner abbricht
- tiefer Chor und Taiko für die Donnersippe

Die Melodien liegen in den Satzlücken, das ist gut gelöst.
Zwei Mittel sind moderne Trailer-Mittel und keine 90er-Mittel:
- **Braam** auf dem Trommelschlag in 1M1. Das widerspricht dem eigenen Grundsatz „Kino-Mittel nur beim Donner“ (Sollte).
- **Shepard-Ton** in 1M2 (Kann).

Ob es wirklich nach Lodoss/Escaflowne klingt, kann nur das Ohr entscheiden. Das bleibt bei Phil.

## C) Anweisungen an die Musikabteilung (zum Kopieren)

```
[F01 Prolog · 1M1 · Sollte]  1
Ist: Auf dem Trommelschlag 3,75 s liegen Taiko + Chor + Braam; 3,7–4,1 s ist mit −11 dB (100-ms-RMS) der lauteste Moment des Prologs.
Soll: Braam dort streichen; Treffer aus Taiko + Becken/Pauke + kurzem Streicher-Swell. Pegel des Treffers so, dass er mindestens 3 dB unter Donner 2 bleibt.
Prüfung: 100-ms-RMS-Maximum im Fenster 3,6–4,2 s ≥ 3 dB unter dem Maximum im Fenster 25,9–26,4 s.

[F01 Prolog · 1M4 · Sollte]  2
Ist: Donner 2 + Orchesterschlag erreicht nur −15 bis −20 dB (100-ms-RMS) und ist damit leiser als der Baum-Treffer.
Soll: Donner 2 wird der lauteste Moment des Prologs: Orchesterschlag + Chor + Donner ca. +3 dB, True Peak weiter ≤ −1,0 dBTP.
Prüfung: wie 1; True Peak ≤ −1,0 dBTP.

[F01 Prolog · 1M3/1M4 · Sollte]  3
Ist: Donner 1 (21,55/21,75 s) im Mix kaum nachweisbar (Einsatz 1,2–1,3× Median), laut Messung −2,5 dB unter der Musik.
Soll: Donner 1 mindestens +4 dB über der Musik: Musik 21,4–22,2 s um 4 dB absenken oder Donner 1 um 6 dB anheben. Das Wacht-Motiv bricht hörbar am Donner ab.
Prüfung: Fx − Musik bei Donner 1 ≥ +3 dB (messung.js).

[F01 Prolog · 1M3 · Sollte]  4
Ist: Umhang-Böe 2 (20,1–20,9 s) 5,4 dB unter dem Wacht-Motiv, im Mix nicht nachweisbar.
Soll: Wacht-Motiv in 20,1–20,9 s um 4 dB absenken (Ducking an der Böe) und die Böe um 2 dB anheben.
Prüfung: Fx − Musik bei Böe 2 ≥ 0 dB.

[F01 Prolog · Atmo · Sollte]  5
Ist: Wind ohne Richtung, L−R im Band 3–9 kHz zwischen −1,9 und +0,1 dB.
Soll: Wind von links hörbar machen: Grundwind 3 dB nach links, jede Böe (Banner, Umhang, Haar) wandert in ca. 0,8 s von −40 % L nach +30 % R.
Prüfung: Höhenband L−R je Einstellung ≥ +2 dB; während einer Böe ist die Bewegung von L nach R in der Messung sichtbar.

[F01 Prolog · Atmo E5 · Kann]  6
Ist: Wind auf dem Donnerfelsen 8 dB leiser als im Hain (Höhenband E4 −41, E5 −49 dB), obwohl Haar, Weste und Beutel wehen.
Soll: Wind in E5 auf ca. −42 dB (Höhenband) anheben, unter Satz 5 weiter mit absenken.
Prüfung: Höhenband E5 innerhalb von 3 dB von E4.

[F01 Prolog · 1M2 · Kann]  7
Ist: Shepard-Ton (modernes Trailer-Mittel); stärkster Einsatz 120 ms vor dem Schnitt 11,0 s.
Soll: Shepard durch klassisches Streicher-Crescendo mit Paukenwirbel ersetzen; nichts schlägt vor 11,0 s an.
Prüfung: Einsatzerkennung: stärkster Einsatz im Fenster 10,85–11,15 s bei 11,00 s ± 42 ms.

[F01 Prolog · Endmischung · Kann]  8
Ist: −19,8 LUFS ohne Stimme (bewusst, für die Aufnahmen).
Soll: Nach dem Anlegen von Phils Aufnahmen die Endmischung nachmessen: −16 LUFS ± 1, True Peak ≤ −1 dBTP, Abstand Stimme zu Musik ≥ 10 dB.
Prüfung: ebur128 und messung.js an der Endfassung.
```

Nicht ändern: Cue-Aufteilung und Treffer auf Schnitten, Ducking unter den Satzfenstern, Melodien in den Satzlücken, Übergänge an den Schnitten, Bild.

## D) Urteil

**Freigegeben mit Auflagen.** Die Tonspur taugt als Grundlage für die Sprachaufnahmen. Die Sollte-Punkte 1–5 sollen vor der Endmischung erledigt sein. Die Nachprüfung erfolgt per Messung an den genannten Fenstern.

## Grenzen

- Nicht gehört. Klangfarbe, Stil und Stimmung sind nur aus Struktur und NOTIZ abgeleitet.
- Die Einsatzerkennung arbeitet auf der fertigen Mischung, ohne Stems; schwache Einsätze (unter 1,5× Median) sind unsicher. Die Werte „Fx − Musik“ stammen aus der Messung der Abteilung, ich habe sie nur im Mix plausibilisiert.
- Die Satzfenster stammen aus den TTS-Längen (NOTIZ v4). Phils Aufnahmen können länger sein.
