# Beerenkrieg – Folge 1: Dialogbuch (v12)

Teil 1 des Sprecherpakets (`AUFTRAG-sprecherpaket.md`). Erstellt von der ElevenLabs-Abteilung aus den Timecodes des Studios (`claude/beerenkrieg-studio` 0e485d1, Gesamtfassung v12 5b67c0f) und der Figurenzuordnung der Kontrolle (`referenz-untertitel-v12.csv`). Maschinenlesbar: `F01_dialogbuch_v12.csv`. Erzeugt mit `dialogbuch.py`, Prüfprotokoll `pruefung-dialogbuch.txt`.

## Grundregeln für die Aufnahme

- **Kinder, die Krieger spielen.** Alle Figuren sind echte Kinder (7–12) an Max' Geburtstag. Gespielt wird mit kindlichem Ernst und Pathos. Keine Monster-, Ork-, Bären- oder Elfenstimmen, keine verstellten Erwachsenenstimmen. Max und Cali sind leibliche Brüder.
- **Keine Lippensynchronität.** In der Serie spricht niemand mit sichtbarem Mund. Die Timecodes sind reine **Timing-Fenster** laut Bildvorlage: Die Zeile soll im Fenster Ein–Aus liegen, gespielt wird frei.
- **Modus:** *Bild* = Figur im Bild, aber von hinten, im Profil mit geschlossenem Mund oder verdeckt; normal gesprochen. *Off* = Figur nicht im Bild (oder Mund nicht zu sehen), hörbar gesprochen. *Gedanke* = innere Stimme: leiser, nah am Mikrofon, nicht laut gespielt. *Erzähler* = Prolog, beide Brüder aus dem Off, rückblickend.
- **Regie** steht als *Emotion · Lautstärke · Tempo*.
- **Länge:** *Fenster* = Ein bis Aus laut Untertitel. *Silben/s* = Silben ÷ Fenster (Grenze 6). *Sprechlänge* = Silben ÷ 4,5 (ruhiges Kindertempo), eine Schätzung als Orientierung.
- **Bildlage** (Studio, Mundliste): O = Off/verdeckt, F = Figur klein oder fern, P = Prüffall Synchro-Regel (Mund im Bild).
- Zeitbasis 24 fps, nicht drop-frame, TC ab 00:00:00:00. Folge 1 = 10 516 Bilder = 00:07:18:04.

## Übersicht je Figur

| Figur | Zeilen | Bild | Off | Gedanke | Erzähler | Silben | Fenster gesamt | Sprechlänge ca. |
|---|---|---|---|---|---|---|---|---|
| Max | 24 | 8 | 3 | 11 | 2 | 186 | 67.6 s | 41 s |
| Cali | 16 | 8 | 2 | 3 | 3 | 110 | 42.3 s | 24 s |
| Fenja | 8 | 7 | 1 | 0 | 0 | 53 | 22.0 s | 12 s |
| Pip | 6 | 6 | 0 | 0 | 0 | 36 | 15.0 s | 8 s |
| Brökk | 5 | 4 | 1 | 0 | 0 | 36 | 14.0 s | 8 s |
| Toni | 4 | 4 | 0 | 0 | 0 | 22 | 10.8 s | 5 s |
| Grimm | 2 | 1 | 1 | 0 | 0 | 4 | 2.9 s | 1 s |
| Selin | 1 | 1 | 0 | 0 | 0 | 10 | 3.1 s | 2 s |
| **Summe** | **66** | | | | | **457** | **177.7 s** | |

## Hinweise an Studio und Kontrolle (Synchro-Regel)

Die Mundliste des Studios führt 16 Zeilen als Prüffall (Mund im Bild). Für das Dialogbuch gilt: Der Mund bewegt sich nie. Steht die Figur im Bild, muss ihr Mund geschlossen oder verdeckt bleiben. Max spricht nur von hinten, hinter dem Schild oder klein im Hintergrund.

Die Kontrolle hat die Prüffälle im Bild geprüft (`kontrolle/sprecherpaket/abnahme-mundliste.md`, be08d92). Fünf Zeilen verstoßen gegen die Regel und sind hier als Off bzw. Gedanke geführt:

| Zeile | Einst. | Figur | Befund | im Dialogbuch | Timecode |
|---|---|---|---|---|---|
| B01-002 | 007 | Max | Max halbnah im Bild | Gedanke | unverändert |
| B04-001 | 034 | Brökk | Mund sichtbar | Off-Ruf, vorgezogen ans Ende von 033 | **folgt vom Studio** |
| B06-001 | 056 | Fenja | erste 0,4 s Mund sichtbar | Off, Einsatz ca. 0,4 s später | **folgt vom Studio** |
| B06-010 | 067 | Grimm | Gesicht frontal | Off ans Ende von 066, 067 stumm (sonst Entscheidung Sir) | **folgt vom Studio** |
| B07-005 | 076 | Max | Max mittelgroß im Profil | Off über den Schnitt in 077, Einsatz ca. 386,3 s | **folgt vom Studio** |

Außerdem als Gedanke geführt: B06-004 (059, Max nicht im Bild) und B07-004 (074, Max grinst mit geschlossenem Mund; laut Kontrolle bleibt er zu). Die Timecodes in dieser Fassung sind noch die von v12. Sobald das Studio die Verschiebungen umgesetzt hat, wird das Dialogbuch mit den neuen Timecodes neu erzeugt.

Die übrigen Prüffälle sind andere Figuren im Profil oder halbnah. Für sie gilt dasselbe: geschlossener oder verdeckter Mund, Timing frei.

- B01-002 (Max, Einst. 007): Goblin mit Kriegsbemalung, Halbnah im Profil, Mund im Bild
- B02-001 (Brökk, Einst. 011): Rotbart am Kessel, Halbtotale, Gesicht frontal-seitlich
- B02-003 (Pip, Einst. 013): Junge mit Trank, Profil
- B02-006 (Pip, Einst. 017): Junge mit Rucksack, Profil
- B02-008 (Pip, Einst. 019): Junge mit Rucksack, Profil
- B02-009 (Cali, Einst. 019): Junge mit Rucksack, Profil
- B03-004 (Fenja, Einst. 028): Fuchsmädchen, Sprung, am Ende Hand am Mund (Ruf)
- B03-007 (Fenja, Einst. 031): Fuchsmädchen im Profil
- B04-001 (Brökk, Einst. 034): Rotbart mit Kessel, Halbtotale im Gehen (Dreier-Clip)
- B04-003 (Pip, Einst. 037): Junge läuft, Profil (Dreier-Clip)
- B06-001 (Fenja, Einst. 056): Fuchsmädchen, Halbtotale, Mund sichtbar (Dreier-Clip)
- B06-004 (Max, Einst. 059): Goblin mit Brille läuft, Profil (Dreier-Clip) – Zeile kursiv, Sprecher evtl. Off
- B06-007 (Toni, Einst. 063): Goblin mit Brille, Halbnah im Profil
- B06-010 (Grimm, Einst. 067): Bärenkapuze trägt Goblin, beide Gesichter sichtbar (Dreier-Clip)
- B07-004 (Max, Einst. 074): Goblin mit Kriegsbemalung, Halbtotale (Dreier-Clip) – Zeile kursiv
- B07-005 (Max, Einst. 076): Bärenkapuze und Goblin, Halbtotale im Profil (Dreier-Clip)

## Dialogbuch


### Prolog

| ID | Einst. | Ein | Aus | Figur | Modus | Text | Regie | Fenster | Silben | Silben/s |
|---|---|---|---|---|---|---|---|---|---|---|
| P00-001 | P01 | 00:00:01:05 | 00:00:03:08 | Cali | Erzähler | Das ist der Alte Baum. | ruhig, sachlich, wie ein Geheimnis eröffnen · leise bis mittel · langsam, Punkt nach „Baum“ halten | 2.12 s | 6 | 2.8 |
| P00-002 | P02 | 00:00:06:19 | 00:00:09:04 | Max | Erzähler | Wer ihn hält, hat Munition. | rückblickend, selbstsicher, kein Kommandoton · mittel · ruhig | 2.38 s | 8 | 3.4 |
| P00-003 | P03 | 00:00:12:07 | 00:00:14:13 | Cali | Erzähler | Wer ihn verliert, hat nichts. | nüchtern, leise Bitterkeit · leise · langsam, „nichts“ fallen lassen | 2.25 s | 6 | 2.7 |
| P00-004 | P04 | 00:00:17:22 | 00:00:20:12 | Cali | Erzähler | Früher gab es nur eine Armee. | erinnernd, ein Hauch Wehmut auf „Früher“ · leise · langsam | 2.58 s | 9 | 3.5 |
| P00-005 | P05 | 00:00:22:16 | 00:00:26:11 | Max | Erzähler | Meine Armee. Und mein kleiner Bruder war der Beste darin. | Stolz mit Rest Wehmut, kleine Pause nach „Meine Armee.“ · mittel · ruhig, zweiter Satz wärmer | 3.79 s | 16 | 4.2 |

### Block 01

| ID | Einst. | Ein | Aus | Figur | Modus | Text | Regie | Fenster | Silben | Silben/s |
|---|---|---|---|---|---|---|---|---|---|---|
| B01-001 | 006 | 00:00:27:14 | 00:00:30:14 | Cali | Bild | Dann ist er gegangen. Einfach so. | verletzt, aber beherrscht; Gegenschnitt-Monolog zu Max (getrennte Orte) · leise · langsam, „Einfach so.“ nachgeschoben; im Bild nur Calis Hand | 3.00 s | 9 | 3.0 |
| B01-002 | 007 | 00:00:32:17 | 00:00:35:05 | Max | Gedanke | Einer musste ja gehen. | trotzig-gleichgültig gespielt, darunter schlechtes Gewissen · leise, nah · ruhig; Max im Bild, Mund zu (Abnahme Mundliste: Gedanke) | 2.50 s | 7 | 2.8 |
| B01-003 | 008 | 00:00:39:19 | 00:00:41:17 | Cali | Bild | Jetzt ist er der Feind. | kalt entschlossen, Wut unterdrückt · leise · langsam, jedes Wort gesetzt | 1.92 s | 5 | 2.6 |
| B01-004 | 009 | 00:00:43:17 | 00:00:45:19 | Max | Bild | Jetzt bin ich der Feind. | Antwort auf Cali, halb Trotz, halb Grinsen · leise · langsam, Spiegel zu B01-003 | 2.08 s | 5 | 2.4 |

### Block 02

| ID | Einst. | Ein | Aus | Figur | Modus | Text | Regie | Fenster | Silben | Silben/s |
|---|---|---|---|---|---|---|---|---|---|---|
| B02-001 | 011 | 00:00:50:19 | 00:00:53:19 | Brökk | Bild | Zweiundvierzig Schuss. Alle reif. | zufrieden, nüchtern, zählt wie ein Buchhalter · mittel · bedächtig, Punkt hinter jedem Satz | 3.00 s | 8 | 2.7 |
| B02-002 | 012 | 00:00:56:14 | 00:00:59:22 | Max | Bild | Sechs Büschel. Mehr gab die Hecke nicht her. | unzufrieden, knapp, Anführer-Ernst · mittel · zügig | 3.33 s | 10 | 3.0 |
| B02-003 | 013 | 00:01:01:14 | 00:01:04:05 | Pip | Bild | Heiltränke sind auch fertig! | stolz, strahlend · mittel bis laut · eifrig-schnell | 2.62 s | 7 | 2.7 |
| B02-004 | 014 | 00:01:06:14 | 00:01:09:10 | Toni | Bild | Drei Fallen, Chef! Drei Stück! | begeistert, kaum zu bremsen, will Max beeindrucken · laut · schnell, „Drei Stück!“ hinterhergerufen | 2.83 s | 6 | 2.1 |
| B02-005 | 015 | 00:01:12:00 | 00:01:13:10 | Max | Bild | Mhm. | beiläufige Bestätigung, nicht beeindruckt · leise · kurz, geschlossener Mund („Mhm“) | 1.42 s | 2 | 1.4 |
| B02-006 | 017 | 00:01:19:17 | 00:01:22:14 | Pip | Bild | Cali? Kommt Max heute auch? | hoffnungsvoll, etwas schüchtern · leise bis mittel · zögernd, Pause nach „Cali?“ | 2.88 s | 7 | 2.4 |
| B02-007 | 018 | 00:01:24:19 | 00:01:26:22 | Cali | Bild | Max kommt immer. | ruhige Gewissheit, kein Lob · mittel · knapp; Cali steht im Bild, Mund im Kapuzenschatten | 2.12 s | 4 | 1.9 |
| B02-008 | 019 | 00:01:29:14 | 00:01:32:10 | Pip | Bild | Früher hat er mir die Tränke getragen. | leise traurig, vermisst den alten Max · leise · langsam | 2.83 s | 11 | 3.9 |
| B02-009 | 019 | 00:01:33:00 | 00:01:34:14 | Cali | Off | Früher. | ein Wort, abschließend, leise Bitterkeit · leise · kurz, kein Nachdruck | 1.58 s | 2 | 1.3 |
| B02-010 | 020 | 00:01:35:10 | 00:01:38:07 | Max | Gedanke | Grimm fragt nie was. Deshalb mag ich ihn. | warm, fast zärtlich über Grimm · leise, nah · ruhig | 2.88 s | 9 | 3.1 |
| B02-011 | 020 | 00:01:38:14 | 00:01:39:17 | Grimm | Bild | Hm. | brummige Zustimmung, freundlich · leise · kurz, geschlossener Mund („Hm“) | 1.12 s | 1 | 0.9 |
| B02-012 | 021 | 00:01:40:14 | 00:01:43:17 | Selin | Bild | Cali kommt bestimmt zuerst. Wie immer. | kühl-amüsiert, wissend · leise, gedämpft durch Schal · ruhig | 3.12 s | 10 | 3.2 |
| B02-013 | 022 | 00:01:45:14 | 00:01:49:00 | Max | Bild | Soll er ruhig. Der Kleine hat eh schon Angst. | lässig-großspurig, will vor Selin cool wirken · mittel · zügig, „Der Kleine“ mit Spott | 3.42 s | 11 | 3.2 |

### Block 03

| ID | Einst. | Ein | Aus | Figur | Modus | Text | Regie | Fenster | Silben | Silben/s |
|---|---|---|---|---|---|---|---|---|---|---|
| B03-001 | 023 | 00:01:50:19 | 00:01:54:05 | Max | Off | Grimm vorn. Toni über den Hang. | Plan erklären, konzentriert, Anführer · mittel · zügig, sachlich | 3.42 s | 8 | 2.3 |
| B03-002 | 024 | 00:01:56:10 | 00:01:58:10 | Max | Off | Und Selin … | verschwörerisch, bricht ab · leise · langsamer werdend, Satz offen lassen | 2.00 s | 3 | 1.5 |
| B03-003 | 027 | 00:02:10:02 | 00:02:12:14 | Max | Bild | Donnersippe! Zum Baum! | Schlachtruf, voll und mitreißend, Kind mit großem Pathos · laut (gerufen) · kräftig, kurz | 2.50 s | 6 | 2.4 |
| B03-004 | 028 | 00:02:18:00 | 00:02:19:14 | Fenja | Bild | Sie kommen! | Alarmruf im Sprung, atemlos · laut (gerufen) · schnell | 1.58 s | 3 | 1.9 |
| B03-005 | 029 | 00:02:21:17 | 00:02:24:22 | Fenja | Bild | Die Donnersippe. Zum Baum. | Meldung an Cali, wach, noch außer Atem · mittel · zügig | 3.21 s | 7 | 2.2 |
| B03-006 | 030 | 00:02:27:19 | 00:02:30:10 | Cali | Bild | Dann sind wir zuerst da. | entschlossen, ruhig · mittel · knapp | 2.62 s | 6 | 2.3 |
| B03-007 | 031 | 00:02:32:14 | 00:02:35:14 | Fenja | Bild | Gegen Max? Auf offenem Feld? | skeptisch, frech · mittel · zügig, zwei Fragen | 3.00 s | 8 | 2.7 |
| B03-008 | 032 | 00:02:38:00 | 00:02:40:07 | Cali | Bild | Gerade gegen Max. | trotzig, fest · mittel · knapp, Betonung auf „Gerade“ | 2.29 s | 6 | 2.6 |

### Block 04

| ID | Einst. | Ein | Aus | Figur | Modus | Text | Regie | Fenster | Silben | Silben/s |
|---|---|---|---|---|---|---|---|---|---|---|
| B04-001 | 034 | 00:02:43:10 | 00:02:44:19 | Brökk | Off | Abmarsch. | trocken, gemütlich-entschlossen, Ruf an die Gruppe · mittel · ein Wort, ruhig; wird als Off-Ruf ans Ende von 033 vorgezogen, neuer TC folgt vom Studio | 1.38 s | 2 | 1.5 |
| B04-002 | 035 | 00:02:48:02 | 00:02:50:17 | Max | Gedanke | Vier gegen vier. Gerecht. | zufrieden, fair-spielerisch · leise, nah · ruhig | 2.62 s | 6 | 2.3 |
| B04-003 | 037 | 00:02:57:07 | 00:02:59:10 | Pip | Bild | Wartet auf mich! | außer Atem, ängstlich zurückgelassen · laut (gerufen) · im Lauf, hechelnd | 2.12 s | 4 | 1.9 |
| B04-004 | 038 | 00:03:03:17 | 00:03:05:02 | Cali | Off | Erster. | leiser Triumph · leise · ein Wort, kurz | 1.38 s | 2 | 1.5 |
| B04-005 | 039 | 00:03:07:05 | 00:03:10:02 | Cali | Gedanke | Sieben Beeren. Sieben Treffer. | konzentriert, kühl zählend · leise, nah · langsam, Parallelbau betonen | 2.88 s | 8 | 2.8 |
| B04-006 | 040 | 00:03:12:02 | 00:03:15:17 | Brökk | Bild | Der Kessel bleibt hier. Wer was braucht, fragt. | streng, Regelmensch · mittel · bedächtig | 3.62 s | 9 | 2.5 |
| B04-007 | 041 | 00:03:17:02 | 00:03:21:22 | Cali | Bild | Fenja links am Stamm. Brökk am Kessel. Pip hinter die Wurzeln. | Posten verteilen, ruhig und klar · mittel · zügig, drei kurze Befehle | 4.83 s | 15 | 3.1 |
| B04-008 | 042 | 00:03:23:02 | 00:03:25:17 | Fenja | Bild | Mich trifft sowieso keiner. | grinsend, angeberisch-lässig · mittel · locker | 2.62 s | 7 | 2.7 |
| B04-009 | 043 | 00:03:27:02 | 00:03:30:22 | Max | Gedanke | Er war schneller. Natürlich war er schneller. | ärgerlich und heimlich stolz auf Cali · leise, nah · langsam, „Natürlich“ seufzend | 3.83 s | 11 | 2.9 |

### Block 05

| ID | Einst. | Ein | Aus | Figur | Modus | Text | Regie | Fenster | Silben | Silben/s |
|---|---|---|---|---|---|---|---|---|---|---|
| B05-001 | 045 | 00:03:43:17 | 00:03:46:22 | Fenja | Bild | Nur drei. Wo ist die Dunkelelfe? | misstrauisch, Ohren gespitzt · leise bis mittel · zügig, Frage offen | 3.21 s | 9 | 2.8 |
| B05-002 | 046 | 00:03:48:07 | 00:03:50:17 | Cali | Bild | Egal. Erst Max. | kalt fokussiert · mittel · knapp | 2.42 s | 4 | 1.7 |
| B05-003 | 051 | 00:04:13:19 | 00:04:16:22 | Max | Bild | Ein Wurf, ein Treffer? Von wegen! | spöttisch-provozierend, gerufen · laut · zügig | 3.12 s | 8 | 2.6 |
| B05-004 | 052 | 00:04:17:22 | 00:04:21:02 | Max | Gedanke | Guter Wurf, Kleiner. Aber nicht gut genug. | Anerkennung, die er nicht laut sagt; Grinsen · leise, nah · ruhig | 3.17 s | 11 | 3.5 |

### Block 06

| ID | Einst. | Ein | Aus | Figur | Modus | Text | Regie | Fenster | Silben | Silben/s |
|---|---|---|---|---|---|---|---|---|---|---|
| B06-001 | 056 | 00:04:41:22 | 00:04:43:22 | Fenja | Off | Daneben! | triumphierend, frech · laut (gerufen) · kurz; Einsatz rückt um etwa 0,4 s nach hinten (Arm vor dem Mund), neuer TC folgt vom Studio | 2.00 s | 3 | 1.5 |
| B06-002 | 057 | 00:04:45:17 | 00:04:48:02 | Pip | Bild | Ist es vorbei? | ängstlich, gedämpft unter dem Rucksack · leise, gedämpft (unter Decke o. Ä. aufnehmen oder in der Mischung dämpfen) · zögernd | 2.38 s | 4 | 1.7 |
| B06-003 | 058 | 00:04:50:05 | 00:04:53:10 | Brökk | Bild | Spritzer zählen nicht. Nur Treffer. | trocken, stur · mittel · bedächtig, Punkt hinter jedem Satz | 3.21 s | 8 | 2.5 |
| B06-004 | 059 | 00:04:55:00 | 00:04:58:02 | Max | Gedanke | Toni. Natürlich läuft er allein los. | Sorge hinter Spott · leise, nah · ruhig, „Natürlich“ seufzend | 3.08 s | 10 | 3.2 |
| B06-005 | 060 | 00:05:02:00 | 00:05:04:12 | Fenja | Bild | Rechts! Der Goblin! | Warnruf, dringend · laut (gerufen) · schnell | 2.50 s | 4 | 1.6 |
| B06-006 | 062 | 00:05:16:14 | 00:05:18:02 | Toni | Bild | Waaah! | Schreck beim Treffer und Sturz · laut · kurz, abfallend | 1.50 s | 1 | 0.7 |
| B06-007 | 063 | 00:05:21:12 | 00:05:24:07 | Toni | Bild | Ich bin getroffen … | weinerlich, kleinlaut, tut dramatisch · leise · langsam, verklingend | 2.79 s | 5 | 1.8 |
| B06-008 | 064 | 00:05:26:12 | 00:05:28:17 | Pip | Bild | Er weint ja. | erschrocken-mitfühlend, flüsternd · leise · zögernd | 2.21 s | 3 | 1.4 |
| B06-009 | 065 | 00:05:31:02 | 00:05:33:22 | Brökk | Bild | Die Tränke sind für die Wacht. Regel. | streng, endgültig, unsicher darunter · mittel · bedächtig, „Regel.“ als Schlusspunkt | 2.83 s | 9 | 3.2 |
| B06-010 | 067 | 00:05:41:12 | 00:05:43:07 | Grimm | Off | Ich hab dich. | sanft, beschützend · leise · langsam; wird als Off ans Ende von 066 gelegt, 067 bleibt stumm, neuer TC folgt vom Studio | 1.79 s | 3 | 1.7 |
| B06-011 | 068 | 00:05:45:02 | 00:05:48:22 | Max | Gedanke | Drei Fallen hat er gebaut. Ich hab nicht mal hingesehen. | Schuldgefühl, ehrlich · leise, nah · langsam, mit Pause zwischen den Sätzen | 3.83 s | 15 | 3.9 |

### Block 07

| ID | Einst. | Ein | Aus | Figur | Modus | Text | Regie | Fenster | Silben | Silben/s |
|---|---|---|---|---|---|---|---|---|---|---|
| B07-001 | 069 | 00:05:50:22 | 00:05:53:17 | Max | Bild | Na los, Kleiner! Wirf! | Herausforderung, Arme offen, halb Spott, halb Hoffnung · laut (gerufen über die Wiese) · kräftig | 2.79 s | 5 | 1.8 |
| B07-002 | 070 | 00:05:55:02 | 00:05:57:17 | Max | Gedanke | Wirf schon. Zeig’s mir. | drängend, bittend, fast flüsternd · leise, nah · ruhig | 2.62 s | 4 | 1.5 |
| B07-003 | 072 | 00:06:03:02 | 00:06:06:22 | Cali | Gedanke | Letzten Sommer hat er mir das Werfen beigebracht. | Erinnerung, weich, verwaschen wie das Bild · leise, nah · langsam | 3.83 s | 13 | 3.4 |
| B07-004 | 074 | 00:06:13:12 | 00:06:15:07 | Max | Gedanke | Dann eben nicht. | enttäuscht, überspielt mit Grinsen · leise, nah · kurz; im Bild grinst Max mit geschlossenem Mund, Synchro-Prüffall (siehe Hinweise) | 1.79 s | 4 | 2.2 |
| B07-005 | 076 | 00:06:22:18 | 00:06:25:14 | Max | Off | Das war erst der Anfang! | großspurig, Abschiedsruf über die Schulter · laut (gerufen) · kräftig; Einsatz rückt auf etwa 386,3 s (Max aus dem Bild), Off über den Schnitt in 077, neuer TC folgt vom Studio | 2.83 s | 6 | 2.1 |
| B07-006 | 077 | 00:06:28:18 | 00:06:32:09 | Max | Gedanke | Er ist noch nicht so weit. Aber bald. | ruhige Zuversicht, Bruderstolz · leise, nah · langsam, „Aber bald.“ mit kleinem Lächeln | 3.62 s | 9 | 2.5 |
| B07-007 | 078 | 00:06:33:18 | 00:06:37:14 | Fenja | Bild | Du hattest ihn. Warum hast du nicht geworfen? | leise, ernst, keine Anklage · leise · ruhig | 3.83 s | 12 | 3.1 |
| B07-008 | 079 | 00:06:39:18 | 00:06:42:09 | Cali | Bild | … Der Wind war falsch. | Ausrede, kaum hörbar unsicher, nach kurzer Pause · leise · langsam, Atem vor „Der“ | 2.62 s | 4 | 1.5 |

### Block 08

| ID | Einst. | Ein | Aus | Figur | Modus | Text | Regie | Fenster | Silben | Silben/s |
|---|---|---|---|---|---|---|---|---|---|---|
| B08-001 | 082 | 00:06:52:18 | 00:06:56:09 | Toni | Bild | Meine Fallen hab ich nicht mal benutzt. | enttäuscht, kleinlaut · leise · langsam | 3.62 s | 10 | 2.8 |
| B08-002 | 083 | 00:06:57:18 | 00:06:59:18 | Max | Bild | Die brauchen wir noch. | beiläufig-trocken, verschweigt das Lob · mittel · knapp; Max von hinten, halb gedreht | 2.00 s | 5 | 2.5 |
| B08-003 | 083 | 00:07:00:04 | 00:07:02:18 | Max | Gedanke | Sag’s ihm einfach. Gut gemacht. | ärgert sich über sich selbst, weich · leise, nah · ruhig, „Gut gemacht.“ fast zärtlich | 2.58 s | 7 | 2.7 |
| B08-004 | 084 | 00:07:03:18 | 00:07:07:14 | Cali | Gedanke | Wir halten den Baum. Heute gehört er uns. | ruhiger Stolz, Abschluss der Folge · leise bis mittel, nah · langsam, getragen | 3.83 s | 11 | 2.9 |

## Wildtracks (ohne Zeilen-ID, je Figur)

Nicht im Untertitel, aber im Bild hörbar: Ausholen und Wurf (Max, Cali), Hechtsprung und Aufprall (Cali), Absprung und Landung (Fenja), Hecheln und Ducken (Pip), Kessel heben und absetzen (Brökk), Kichern (Toni, Einst. 014) und Schniefen (Toni, nach 063), Stoß gegen den Schild und Heben (Grimm), Flüstern ohne Worte (Max zu Selin, Einst. 025, nur Wind hörbar), leiser Atem (Selin). Die genaue Liste gehört in die technischen Vorgaben (Teil 7).
