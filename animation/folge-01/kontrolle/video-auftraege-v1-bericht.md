# Prüfbericht Video-Aufträge v1 (Commit cc3f000, Branch claude/beerenkrieg-assets)

27.12.2026. Gegen die Prüfliste „Bild-zu-Video“ (a7e67c3) und den freigegebenen Pilot e053.

## Ergebnis: NACHARBEIT an den Bewegungs-Prompts; Schlüsselbild-Teil in Ordnung

In Ordnung:
- 94 Aufträge plus der Pilot 053; Reihenfolge Aktion vor ruhig.
- Schlüsselbild-Prompts mit festen Hexwerten, Sheet-Anhang und Kulisse.
- Abgabe auf Zweiern; Synchro-Regel und „no fuse“ enthalten.
- Prüffelder je Einstellung vorhanden.

## Befunde

1. **X-Sheet-Zeitachse 1:1 übernommen.**
   - Die Takte stammen aus den Haltezeiten der Einzelbild-Fassung. Dort trug jede Zeichnung 2–3 Filmbilder; als Zeitachse für ein Videomodell werden daraus 0,1-s-Bewegungen.
   - In 29 Aufträgen stehen Aktionstakte (Heben, Wurf, Ausholen, Drehen, Sprung) mit ≤ 0,15 s, zum Beispiel:
     - 067: Grimm hebt Toni in 0,6 s auf die Schulter;
     - 061: Cali dreht sich und wirft in 0,6 s;
     - 027: Max holt aus und zeigt in 0,3 s.
   - Das Modell folgt entweder und wird zu schnell (Prüfkriterium „zu schnelle Animation“), oder es ignoriert die Zahlen.
   - Der Pilot e053 lief mit einem Prompt ohne Sekundenraster („in slow motion … short pause … follow-through“) und hat genau deshalb getragen.
2. **30 Takte mit Dauer 0** (z. B. 061 „1.0–1.0 s: smear“). Das ist für ein Videomodell nicht ausführbar.
3. **Prompts bis 18 900 Zeichen** (035, 038, 044, 076, 077, 034):
   - Gehzyklen sind Takt für Takt ausgeschrieben, 4 Takte je Schritt, für jede Figur einzeln.
   - Bei dieser Länge gehen Kostüm- und Verbotszeilen unter, und die Modelle kappen den Prompt.
4. **Freeze-Frames mit wechselnden Speedlines** (061, 1,0–4,0 s): Ein Videomodell kann das nicht sauber. Das gehört in die Nachbearbeitung: Bild halten und die Speedline-Ebene darüberlegen.

## Auflagen für v2 der Bewegungs-Prompts

- Zeitachse in **Phasen** statt X-Sheet-Takten, je Phase mindestens 0,5 s, so wie im Pilot. Richtwerte:

  | Bewegung | Dauer |
  |---|---|
  | Ausholen | 0,6–1,0 s |
  | Wurf | 0,3–0,5 s |
  | Nachschwung | ≥ 0,5 s |
  | Heben einer Figur | ≥ 1,5 s |
  | Drehung | ≥ 0,5 s |

- Zyklen als eine Zeile: „walks left at a steady pace, about 2 steps per second, heels planted, no sliding“.
- Keine Takte mit Dauer 0. Smear und Speedlines als Stilhinweis oder in der Nachbearbeitung.
- Prompt-Länge höchstens etwa 2 500 Zeichen. Kostümzeilen und Verbote („no fuse“, Mund) stehen vorne.
- Freeze-Frames in der Nachbearbeitung, nicht im Modell.

Die Schlüsselbilder können ab sofort erzeugt und zur Abnahme geschickt werden. Die Nacharbeit betrifft nur den Animationsschritt.

---

## Nachprüfung v2 (Commit 89249a5), 27.12.2026

### Ergebnis: FREIGEGEBEN mit zwei kleinen Auflagen

Alle 94 Aufträge automatisch geprüft:

| Punkt | Ergebnis |
|---|---|
| Schlüsselbild-Teile | unverändert gegen v1 |
| Aktionsphasen < 0,5 s | keine. 006, 025, 050 und 083 liegen bei 0,4999 s; das ist eine Gleitkomma-Rundung, die Phasen dauern 0,5 s. |
| Takte mit Dauer 0 | keine |
| Posen dichter als 0,2 s je Pose | keine |
| Phasen lückenlos bis Einstellungsende | ja, außer 063 und 082 (siehe Auflage 1) |
| Prompt-Länge | höchstens 2 500 Zeichen; Ausnahme 004 mit 2 994 Zeichen (4 Figuren), akzeptiert |
| Verbot Zündschnur | in allen Prompts mit Beeren vorhanden |
| Zyklen | einzeilig, „no sliding“ |
| Beispiele | 067 Heben 0–2,0 s, 061 Drehung und Wurf 0–1,7 s: Das trägt. |

## Auflagen

1. **063 und 082: leere Aktionszeile** („Action: Toni: .“, `phasen` leer).
   - In den Zeichenaufträgen stehen Wiederholungs-Posen mit `pose: null` (halten 10). Daran verschluckt sich der Generator.
   - Beide sind ruhige Einstellungen (Toni sitzt, atmet, blinzelt). Gewünscht ist je eine Phase „0.0–5.0 s: hold — … (alive)“.
   - Den Generator bitte so ändern, dass `pose: null` als Wiederholung der vorigen Pose gilt.
2. **061: Speedlines nicht im Prompt erwähnen.**
   - Der Satz „(a freeze frame with speed lines is added in post-production)“ verleitet das Modell dazu, Speedlines selbst zu zeichnen.
   - Im Prompt reicht „hold the follow-through pose steadily“. Der Rest steht schon in `nachbearbeitung`.

---

## Nachprüfung v2.1 (Commit e54eda0), 27.12.2026

### Ergebnis: FREIGEGEBEN, alle 94 Aufträge

| Punkt | Ergebnis |
|---|---|
| Leere Aktion oder „Keep: .“ | keine mehr |
| 063 und 082 | je „0.0–5.0 s: hold — … (alive)“ |
| 061 | kein Speedline-Satz mehr im Prompt; das Freeze steht nur in `nachbearbeitung` |
| Aktionsphasen unter 0,5 s | keine |
| Zündschnur-Verbot | in allen Prompts mit Beeren |
| Prompt-Länge | höchstens 2 500 Zeichen; 004 mit 2 994 ist akzeptiert |
| Einstellungen ohne Figur | Sie beschreiben jetzt Effekte oder Umgebungsbewegung (054 Drehung und Zoom, 010 Wind und Wolken). |

Ursache der leeren Aktionszeilen war der Smear-Filter, der „smeared“ (verschmierte Brille) mitnahm. Das ist behoben.

Hinweis, keine Auflage: Effektzeilen beginnen mit dem deutschen Etikett (054: „Büschel rotiert:“). Das Modell kommt damit zurecht. Sauberer wäre ein englisches Etikett oder gar keins.
