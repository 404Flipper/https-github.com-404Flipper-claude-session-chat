# Prüfbericht Stapel 3 und Clip 028 (Commit d02c7c4)

27.12.2026. Sir hat das Gemini-Guthaben freigegeben; die 10-€-Grenze entfällt (Mitteilung der Koordination).

## Clip 028 Fenja (`clips/e028_zweier.mp4`, 5,0 s): NICHT FREIGEGEBEN, nur wegen der Hose

Ablauf stark (`bilder/clip028-ablauf.jpg`):
- Lauern, Blinzeln, Ducken, Sprung aus dem Farn mit fliegenden Wedeln, Bogen, Landung mit Hand auf dem Stein, Aufrichten, Hand vor dem Mund.
- Zöpfe, Schwanz mit weißer Spitze, Weste und Hemd sind richtig. Der Mund bleibt verdeckt, kein Morphing, keine gleitenden Füße.
- Die Kamera schwenkt mit, obwohl „camera locked“ verlangt war. Das trägt hier und ist keine Auflage.

**Mangel:** Die **Hose ist olivgrün** statt braun #825846 (Sheet). Im Schlüsselbild war sie vom Farn verdeckt, das Modell hat sie erfunden. Nachfärben geht nicht sauber, weil Gras und Farn denselben Ton haben.

**Neu erzeugen:**
- Mit Start- und Endbild. Das Endbild zeigt Fenja stehend auf dem Stein, ganz im Sheet-Kostüm, und wird vorher von mir abgenommen.
- Im Prompt „brown trousers #825846 (never green)“ und „berry pouch on her hip“.

## Schlüsselbilder (Übersicht `bilder/stapel3-uebersicht-0..2.jpg`, Zählung `bilder/stapel3-zaehlung.jpg`)

Beeren-ΔE gegen #E8682A, helle Hälfte:

| Nr | Inhalt | Beeren | Urteil |
|---|---|---|---|
| 027 | Max auf der Felskante | #D47F3C, ΔE 20,3 | **zurück**: nur **4 Büschel** statt 6; Orange per ROI korrigieren |
| 034 | Brökk mit Kessel, Pip | ΔE 4,7 | **FREIGEGEBEN** |
| 035 | Die Vier ziehen nach links | ΔE 9,2 | **frei mit Auflage**: Orange per ROI. Max ist im Profil statt schräg von hinten, das ist vertretbar. Sichtbar sind 2 Büschel plus Beutel; das ist im Profil plausibel. Im Clip prüfe ich die Zahl, sobald sich der Körper dreht. |
| 036 | Fenja, Ansprung im hohen Gras | ΔE 3,7 | **FREIGEGEBEN** (Zöpfe, Schwanz, Sommersprossen, Hemd, Weste, Beutel stimmen) |
| 037 | Pip rennt | Tränke #FF6113, ΔE 15,9 | **frei mit Auflage**: Tränke in der Rucksacktasche auf #E8682A |
| 038 | Die Wacht kommt von links | ΔE 6,7 | **frei mit Auflage**: Calis Beutel zeigt etwa **5 Beeren**, Soll 7, per Edit nur am Beutel ergänzen; Orange leicht nachziehen |
| 043 | Die Vier, Totale | **#ED422C, ΔE 19,0 (rot)** | **frei mit Auflage**: Die Maske hat die Büschel ins Rot geschoben. Per ROI auf #E8682A ziehen. Max zeigt etwa 5 Büschel; in der Totale per Edit auf 6. |
| 044 | Die Drei am Graben | ΔE 5,9 | **zurück**: Alle gehen **nach rechts**, Soll ist nach links (Anschluss an 035 und 044a). Am Gürtel nur 4 Büschel statt 6. Spiegeln würde Max' Kriegsbemalung und Grimms Schildarm vertauschen; daher neu erzeugen. |
| 044a | Bach mit Trittsteinen | ΔE 6,3 | **frei mit Auflage**: Max hat **4 Büschel am Gürtel** + 1 in der Hand, Soll 6 am Gürtel; per Edit ergänzen |
| 044b | Toni auf dem Stein | ΔE 11,0 | **zurück**: Die Farbwelt (alles orange, Wasser orange) passt nicht zu 044a, obwohl es derselbe Ort ist. Dazu kommen eine erfundene **Trankflasche und lose Beeren** auf dem Stein. Bitte mit 044a als Kulissenvorlage neu erzeugen. |
| 048 | Cali, Zeitlupenwurf | ΔE 3,5 | **zurück**: Die Kapuze ist **oben**, wie verlangt; die Sorge war unbegründet. Augen grau, Wange glatt, das ist richtig. Aber Cali steht nicht, sondern ist schon im Ausfallschritt. Und **der Baum ist nicht die Alte Eberesche**: zwei Laubbäume ohne Beeren, die Kulisse `vogelbeerbaum-nah` wurde nicht übernommen. |
| 050a | Grimm hinter dem Schild | ΔE 6,5 | **frei mit Auflage**: **Trankflaschen und Beerenhaufen am Boden** sind erfunden. Bitte entfernen, es sei denn, das Drehbuch sieht sie vor (dann bitte Hinweis an mich). |

Kriegsbemalung, Fenjas Haar und Felshang sind nicht erfasst worden. Die Helligkeitsschwelle der Maske funktioniert also; bei 043 ist nur das Ziel falsch.

## Muster
- **Büschelzahl bei Max:** In allen fünf Bildern mit Max (027, 035, 043, 044, 044a) liegt die Zahl unter 6. Gemini hält 6 nicht verlässlich.
  - Vorschlag: nach der Erzeugung immer per Edit nur am Gürtel ergänzen. Das ist billiger als neu zu würfeln.
- **Erfundene Requisiten** (044b, 050a): Den Satz „no props that are not in the prompt (no bottles, no loose berries)“ bitte in den Generator aufnehmen.

---

## Zählregel lokal umgesetzt (cd07303), 28.12.2026

| Nr | Befund | Urteil |
|---|---|---|
| 027 v2 | 6 Büschel am Gürtel: außen links hinter dem Handgelenk, 2 links, 2 rechts der Schnalle, außen rechts hinter dem Armband. Die Kopien fügen sich in Licht und Kontur ein. | **FREIGEGEBEN** |
| 038 v2 | Calis Beutel zeigt 7 Beeren. Brökk trägt den Kessel schon **vor dem Bauch**, passend zu 034 neu. | **FREIGEGEBEN** |
| 048 v2 | **Falsches Grundbild.** Freigegeben war die Fassung aus 6c72655 mit Cali stehend im Profil unter der Alten Eberesche mit Beeren in der Krone. Diese Datei zeigt Cali im **Ausfallschritt** vor einem Baum **ohne Beeren**, wie im verworfenen Stapel 3. Dazu bilden die 6 Beeren einen Ring um ein **schwarzes Loch**, das als Fehler liest (`bilder/kb038-048-beutel.png`). | **zurück**: die mittlere Beere aus dem richtigen Grundbild entfernen und die Lücke mit einer verschobenen Nachbarbeere schließen statt mit Beutelinnerem |
| 044a | Max von hinten: 4 Büschel am Gürtel sichtbar, 1 in der Hand. | **Entscheidung der Kontrolle:** freigegeben. Die Gürtelbüschel hängen laut Sheet vorn und seitlich; von hinten sind 4 sichtbar, 2 vorne verdeckt. Bedingung: In 044 und 045, den Ansichten von vorn oder seitlich, müssen es 6 sein. |

**048 v2 neu (52a1f64):** Jetzt auf dem richtigen Grundbild: Cali steht im Profil unter der Alten Eberesche, Beeren in der Krone, Kapuze über der Kappe, eine Beere in der hinteren Hand. Das Loch ist weg, es sind 6 Beeren. **Frei mit Auflage:** Die beiden ergänzten Beeren sitzen wie zwei Ohren auf den Ecken des Haufens. Sie sind flacher und blasser, ohne Schattierung, und haben eine bläuliche Kontur (`bilder/kb048-v2-beutel.jpg`). Bitte:
- Kontur in #2A1E28;
- Ton und Lichtverlauf von einer vorhandenen Beere kopieren statt einer flachen Scheibe;
- beide etwas tiefer in den Haufen setzen, teils verdeckt, nicht auf die Kante.

**048 v2, Nachbesserung:** Die ergänzten Beeren sitzen jetzt im Haufen, in Ton, Glanz und Kontur wie die vorhandenen. **FREIGEGEBEN.** Damit sind 027, 038, 044a und 048 als Schlüsselbilder frei; animiert wird nach dem Aufladen.
