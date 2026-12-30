# Beerenkrieg – Folge 1: Rollenprofile / Casting-Briefs

Teil 2 des Sprecherpakets (Auftrag `animation/folge-01/sprecher/AUFTRAG-sprecherpaket.md`, Koordination 30.12.2026). Erstellt von der Asset-Werkstatt.

## Prämisse der Serie (wichtig für alle Rollen)
Alle Figuren sind **echte Kinder aus der Nachbarschaft**, die an Max' Geburtstag „Beerenkrieg“ spielen. Ork, Elf, Zwerg, Fuchsmädchen, Kobold, Bär und Dunkelelfe sind ihre **Spielrollen**, und die Fantasiewelt ist ihre Vorstellung. Die Serie übertreibt das Schlachtfeld und schneidet immer wieder kurz in die Realität: Cali trägt dort eine viel zu große Kappe, die Mutter erscheint als Silhouette, und das Ende von Folge 3 spielt in der Realität.

**Max und Cali sind leibliche Brüder.** Max (12) ist der Ältere, Cali (10) der kleine Bruder. „Meine Armee. Und mein kleiner Bruder war der Beste darin“ ist wörtlich gemeint.

**Regie für alle Rollen:** Gesprochen werden Kinder, die Krieger spielen. Es sind die Stimmen der echten Kinder im Alter laut Profil, mit dem Ernst und Pathos, den Kinder im Spiel haben. **Keine Monster- oder Fantasiestimmen:** Max klingt nicht wie ein Ork, Grimm nicht wie ein Bär und Brökk nicht wie ein alter Zwerg. Wo eine Stimme tief ist, ist sie *für ein Kind* tief, weil das Kind sich gern verstellt.

**Grundlage:** Aussehen aus den Model Sheets (`animation/folge-01/referenzen/figuren/`), Wesen und Handeln aus Drehbuch Rev. 17 / `PRODUKTIONSPLAN.md`.

**Zeilen und Länge:** Nach dem Dialogbuch F01 v12 (`animation/folge-01/sprecher/F01_dialogbuch_v12.csv` und `DIALOGBUCH-F01.md`, Branch `claude/beerenkrieg-elevenlabs`, Commit 4711472). Dort stehen alle 66 Zeilen mit Zeilen-ID, Timecode, Modus und Regie. Die Länge ist die Summe der Spalte `sprechlaenge_s`.

**Für alle Rollen:**
- **Synchro-Regel:** Die Münder sind in der Bildvorlage noch geschlossen. In der Endfassung werden sie nach den Aufnahmen animiert. Bild-Zeilen eng am Untertitel (±0,2 s) und deutlich artikuliert; Off, Gedanke und Erzähler frei.
- **Off-Gedanken** (z. B. bei Max) leiser und näher am Mikrofon sprechen, nicht gespielt laut.
- **Alter:** Alle Figuren sind Kinder zwischen 7 und 12, auch in der Spielrolle. Besetzung mit Kindern oder mit erwachsenen Sprecherinnen und Sprechern, die glaubwürdig jung klingen (im Anime üblich). Die Figuren sind Kinder, keine Karikaturen.
- **Ton der Serie:** abenteuerlich und warmherzig, mit leisen, ernsten Momenten (Max und Cali), kein Klamauk.

## Übersicht

| Figur | Seite | Alter | Zeilen | davon Off/Gedanke/Erzähler | Silben | Sprechlänge |
|---|---|---|---|---|---|---|
| Max | Donnersippe | 12 | 24 | 16 (11 Gedanke, 3 Off, 2 Erzähler) | 186 | 41,2 s |
| Cali | Wacht vom Hain | 10 | 16 | 8 (3 Erzähler, 3 Gedanke, 2 Off) | 110 | 24,2 s |
| Fenja | Wacht vom Hain | 10 | 8 | 1 (Off, B06-001 verdeckt) | 53 | 12,0 s |
| Pip | Wacht vom Hain | 7 | 6 | 0 | 36 | 8,1 s |
| Brökk | Wacht vom Hain | 9 | 5 | 1 (Off, B04-001) | 36 | 8,0 s |
| Toni | Donnersippe | 8 | 4 | 0 | 22 | 4,8 s |
| Grimm | Donnersippe | 10 | 2 | 1 (Off, B06-010) | 4 | 0,9 s |
| Selin | Donnersippe | 11 | 1 | 0 | 10 | 2,2 s |

Dazu kommen **Wildtracks** (Atmer, Anstrengung, Lachen, Schreie) je Figur, siehe unten. Grimm und Selin lassen sich gut mit einer anderen Rolle doppeln, wenn die Stimmen deutlich verschieden sind.

---

## Max — Anführer der Donnersippe
- **Sheet:** `referenzen/figuren/max.png`. Spielrolle: junger Ork, 12, Hauer, orange Kriegsbemalung, Haartolle, Weste, Beerenbüschel am Gürtel.
- **Bruder:** Max ist Calis leiblicher großer Bruder. Er ist zur Donnersippe gewechselt, und Cali nimmt ihm das übel. Unter der Rivalität liegt Geschwisternähe.
- **Wesen:** Der Älteste, selbstbewusster Anführer, laut und frech nach außen, innen nachdenklich und verletzlich. Er hat die Wacht verlassen und steht jetzt gegen Cali, den er einmal selbst ausgebildet hat. Er will, dass Cali stark wird, und kann es ihm nicht sagen.
- **Stimmfarbe:** Ein echter Zwölfjähriger kurz vor dem Stimmbruch, kernig, etwas rau, mit hörbarem Grinsen. Kein Ork-Knurren. Die Off-Gedanken sind weicher, leiser und älter wirkend.
- **Tempo/Sprechweise:** Im Bild zügig, kommandierend, provozierend („Na los, Kleiner!“). In den Off-Gedanken langsam, mit Pausen, ehrlich.
- **Eigenheiten:** Nennt Cali „Kleiner“. Kurze Grunz-Antworten („Mhm.“). Zwei Ebenen: was er sagt und was er denkt. Die meisten Zeilen sind Off.
- **Prolog (Off-Erzähler, P2 und P5):** „Wer ihn hält, hat Munition.“ · „Meine Armee. Und mein kleiner Bruder war der Beste darin.“ Im Prolog erzählen beide Brüder aus dem Off (Drehbuch, `AUFTRAG-studio.md`). Ruhiger und rückblickend als in der Handlung, kein Kommandoton. In P5 klingt Stolz durch, mit einem Rest Wehmut.
- **Vorsprechtext:**
  1. „Donnersippe! Zum Baum!“ *(Schlachtruf, voll, mitreißend)*
  2. „Na los, Kleiner! Wirf!“ *(Herausforderung, Arme offen, halb Spott, halb Hoffnung)*
  3. *(Off, leise)* „Drei Fallen hat er gebaut. Ich hab nicht mal hingesehen.“
- **Wildtracks:** Ausholen und Wurf (Anstrengung), kurzes Lachen, Grinsen-Atmer.
- **Probestimme:** Keine verwertbare Probestimme – Besetzung nach Stimmfarbe oben.

## Cali — Anführer der Wacht vom Hain
- **Sheet:** `referenzen/figuren/cali.png`. Spielrolle: Elfenjunge, 10, graue Kapuzenrobe über einer Kappe, dunkelblaue Tunika, Beerenbeutel. Graue Augen. Wirft einzelne Beeren mit der Hand.
- **Bruder:** Cali ist der leibliche kleine Bruder von Max. Max ist zur Donnersippe gewechselt, und Cali nimmt ihm das übel. Unter der Rivalität liegt Geschwisternähe.
- **Wesen:** Ernst, kontrolliert, verantwortungsbewusst; führt seine Gruppe ruhig. Unter der Ruhe sitzt Max' Weggang: Wut, Stolz und Zuneigung zugleich. Im entscheidenden Moment wirft er nicht und gibt es nicht zu.
- **Stimmfarbe:** Ein echter Zehnjähriger, klar, hell, für sein Alter eher ruhig-tief, wenig Vibrato. Keine Elfen-Ätherik.
- **Tempo/Sprechweise:** Knapp, entschieden, kurze Sätze. Keine großen Ausbrüche; Gefühl liegt im Unterton. In der Rückblende (Off) weicher, erinnernd.
- **Eigenheiten:** Spricht fast nie mehr als zwei Sätze. Die letzte Zeile mit Zögern davor.
- **Prolog (Off-Erzähler, P1, P3 und P4):** „Das ist der Alte Baum.“ · „Wer ihn verliert, hat nichts.“ · „Früher gab es nur eine Armee.“ Cali eröffnet die Folge. Im Prolog erzählen beide Brüder aus dem Off (Drehbuch, `AUFTRAG-studio.md`). Ruhiger und rückblickend als in der Handlung, sachlich mit leiser Bitterkeit bei „Früher“.
- **Vorsprechtext:**
  1. „Max kommt immer.“ *(ruhige Gewissheit, kein Lob)*
  2. „Gerade gegen Max.“ *(trotzig, fest)*
  3. „… Der Wind war falsch.“ *(Ausrede, kaum hörbar unsicher, nach kurzer Pause)*
- **Wildtracks:** Hechtsprung und Aufprall, Atmer nach dem Abrollen, angespanntes Ausatmen vor dem Wurf.
- **Probestimme:** Keine verwertbare Probestimme – Besetzung nach Stimmfarbe oben.

## Fenja — Späherin der Wacht
- **Sheet:** `referenzen/figuren/fenja.jpg`. Spielrolle: Fuchsmädchen, 10, Fuchsohren und -schwanz, rote Zöpfe, Sommersprossen, hellgrünes Hemd, braune Weste.
- **Wesen:** Flink, frech, furchtlos, ein bisschen angeberisch, aber eine echte Freundin. Sie sagt, was alle denken.
- **Stimmfarbe:** Hell, wach, mit Biss; ein Lächeln in der Stimme.
- **Tempo/Sprechweise:** Schnell, spritzig, Meldungen wie eine Wachposten-Durchsage („Sie kommen!“). Am Ende ernst und direkt zu Cali.
- **Eigenheiten:** Rufe aus Bewegung (Sprung, Lauf), selbstsicherer Spott.
- **Vorsprechtext:**
  1. „Sie kommen!“ *(Ruf im Sprung, atemlos)*
  2. „Mich trifft sowieso keiner.“ *(grinsend, lässig)*
  3. „Du hattest ihn. Warum hast du nicht geworfen?“ *(leise, ernst, keine Anklage)*
- **Wildtracks:** Absprung, Landung, kurzes Lachen.
- **Probestimme:** Keine verwertbare Probestimme – Besetzung nach Stimmfarbe oben.

## Pip — Sanitäter der Wacht
- **Sheet:** `referenzen/figuren/pip.jpg`. Spielrolle: Sanitäter. Der Kleinste, 7, Locken, barfuß, grünes Hemd, großer Lederrucksack mit Fläschchen, oranger Heiltrank.
- **Wesen:** Lieb, eifrig, schnell aufgeregt und ängstlich, mitfühlend. Er vermisst den alten Max, der ihm die Tränke getragen hat.
- **Stimmfarbe:** Hoch, hell, kindlich, weich.
- **Tempo/Sprechweise:** Eifrig-schnell, wenn er stolz ist. Leise und zögernd, wenn es um Max geht. Atemlos beim Rennen. Eine Zeile gedämpft unter dem Rucksack („Ist es vorbei?“).
- **Eigenheiten:** Fragt viel. Kleine Seufzer.
- **Vorsprechtext:**
  1. „Heiltränke sind auch fertig!“ *(stolz, strahlend)*
  2. „Früher hat er mir die Tränke getragen.“ *(leise, traurig)*
  3. „Wartet auf mich!“ *(rufend, außer Atem, im Lauf)*
- **Wildtracks:** Hecheln beim Rennen, Ducken und Aufprall, gedämpftes Wimmern, Klirren-Reaktion.
- **Probestimme:** Keine verwertbare Probestimme – Besetzung nach Stimmfarbe oben.

## Brökk — Versorger der Wacht
- **Sheet:** `referenzen/figuren/broekk.jpg`. Spielrolle: stämmiger Zwergenjunge, 9, roter Bart, senfgelbes Hemd, Lederschürze, schwarzer Kessel mit 42 Beeren.
- **Wesen:** Bedächtig, ordentlich, Regelmensch, wortkarg, trockener Humor ohne es zu merken. Verlässlich, aber stur.
- **Stimmfarbe:** Ein Neunjähriger, für ein Kind tief und brummig, rund. Er verstellt sich gern. Kein alter Zwerg.
- **Tempo/Sprechweise:** Langsam, Punkt hinter jedem Satz. Zahlen und Regeln wie Tatsachen.
- **Eigenheiten:** Kurze Feststellungen ohne Gefühlsfarbe.
- **Vorsprechtext:**
  1. „Zweiundvierzig Schuss. Alle reif.“ *(zufrieden, nüchtern)*
  2. „Spritzer zählen nicht. Nur Treffer.“ *(trocken, stur)*
  3. „Die Tränke sind für die Wacht. Regel.“ *(streng, endgültig)*
- **Wildtracks:** Anstrengung beim Kessel-Heben und -Absetzen, Brummen.
- **Probestimme:** Keine verwertbare Probestimme – Besetzung nach Stimmfarbe oben.

## Toni — Fallensteller der Donnersippe
- **Sheet:** `referenzen/figuren/toni.jpg`. Spielrolle: grünhäutiger Kobold, 8, große Ohren, Messingbrille auf der Stirn (ab Einstellung 62 verschmiert), Seil, geflickte Kleidung, breites Grinsen.
- **Wesen:** Begeistert, quirlig, will Max beeindrucken, kichert viel. Wird getroffen und ist am Boden zerstört. Am Ende enttäuscht, dass seine Fallen niemand gesehen hat.
- **Stimmfarbe:** Ein Achtjähriger, hell, etwas kratzig, schelmisch. Keine Kobold-Fistelstimme.
- **Tempo/Sprechweise:** Schnell, sprudelnd, Wiederholungen aus Begeisterung („Drei Stück!“). Nach dem Treffer weinerlich, kleinlaut.
- **Eigenheiten:** Nennt Max „Chef“. Kichern (Einstellung 14) als eigener Wildtrack.
- **Vorsprechtext:**
  1. „Drei Fallen, Chef! Drei Stück!“ *(begeistert, kaum zu bremsen)*
  2. „Waaah!“ *(Treffer und Sturz)*
  3. „Meine Fallen hab ich nicht mal benutzt.“ *(kleinlaut, enttäuscht)*
- **Wildtracks:** Kichern, Rennen geduckt, Aufprall, Schniefen und Weinen (Mund verdeckt).
- **Probestimme:** Keine verwertbare Probestimme – Besetzung nach Stimmfarbe oben.

## Grimm — Schildträger der Donnersippe
- **Sheet:** `referenzen/figuren/grimm.png`, `grimm-seite.jpg`. Spielrolle: Bärenkrieger. Der Größte, 10, zottelige Mähne mit runden Bärenohren, Bärenfell an Armen und Körper, Krallen, großer runder Holzschild.
- **Wesen:** Gutmütig, schweigsam, beschützend. Sagt wenig, meint alles.
- **Stimmfarbe:** Ein Zehnjähriger, für ein Kind tief, warm und ruhig, ein sanfter Riese. Er verstellt sich gern. Kein Bärenbrummen.
- **Tempo/Sprechweise:** Langsam, leise, wenige Silben.
- **Vorsprechtext:**
  1. „Hm.“ *(Zustimmung, brummig-freundlich)*
  2. „Ich hab dich.“ *(sanft, als er Toni aufhebt)*
- **Wildtracks:** Stoß gegen den Schild (Abfangen), Rutschen, Heben, Stapfen durchs Wasser.
- **Probestimme:** Keine verwertbare Probestimme – Besetzung nach Stimmfarbe oben.

## Selin — Späherin der Donnersippe
- **Sheet:** `referenzen/figuren/selin.jpg`. Spielrolle: Dunkelelfe, 11, lila Haut, weiße Haare, orange Augen, schwarzer Kapuzenpulli mit Schal bis zur Nase.
- **Wesen:** Leise, geheimnisvoll, beobachtend, kühl-amüsiert. Am Ende sitzt sie unentdeckt in der Krone.
- **Stimmfarbe:** Eine Elfjährige, leise, kühl, samtig. Der Schal (Spiel-Requisit) dämpft die Stimme leicht, und das bleibt so.
- **Tempo/Sprechweise:** Ruhig, knapp, ein kleines wissendes Lächeln.
- **Vorsprechtext:** „Cali kommt bestimmt zuerst. Wie immer.“
- **Wildtracks:** leiser Atem, kurzes Nicken-Hm.
- **Probestimme:** Keine verwertbare Probestimme – Besetzung nach Stimmfarbe oben.

---

*Probestimmen: Die Platzhalter der ElevenLabs-Abteilung sind erwachsene, hochgepitchte TTS-Stimmen und für das Casting nicht maßgeblich. Dem Paket liegt keine Platzhalter-Audiodatei bei.*
