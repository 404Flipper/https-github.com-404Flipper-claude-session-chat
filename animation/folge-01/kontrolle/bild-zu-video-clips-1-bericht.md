# Prüfbericht Bild-zu-Video, Clips 074 und 075a (Commit 53e72b3)

27.12.2026. Budget laut Koordination: 9,59 € von 10 € verbraucht.

## 075a Cali, Druckwelle (`clips/e075a_zweier.mp4`, 3,0 s, 72 Bilder): NICHT FREIGEGEBEN als Ganzes, aber 0–1,25 s verwendbar

Der Ablauf passt zum Drehbuch: abgehoben, Flug, Aufprall, Abrollen, auf ein Knie. Bewegung und Zweier-Struktur sind sauber. Ein Schnitt ist nicht vorhanden; der „Schnitt“ des Gemini-Prüfers ist der Blitz bei etwa 0,3 s. Die zusätzliche Explosion mit Rauch links passt zur Druckwelle aus 75 (Feuerball läuft durch). **Für 75 muss dann dieselbe Explosion gelten.**

Mängel (Belege `bilder/clip075a-gesicht.jpg`, `bilder/clip075a-zweite-beere.jpg`):

| Mangel | ab | Regel |
|---|---|---|
| **Augen braun statt grau**, im ganzen Clip | 0 s | Sirs Entscheidung (graue Augen) |
| **Zweite Beere** in der unteren Hand | 1,33 s (Bild 32) | Zählung 5 im Beutel + 1 in der Hand |
| **Kappe verschwindet** unter der Kapuze | 2,0 s (Bild 48) | Sheet, Kostümtreue |
| **Mund öffnet sich** („breathing hard“) | ca. 2,8 s | Synchro-Regel |
| Kragenlasche mit zwei Knöpfen dazuerfunden | 1,2 s | Sheet (klein, im Bewegungsteil vertretbar) |

**Rettung ohne neue Kosten:**
- Bilder 0–29 verwenden (0–1,25 s: Flug, Aufprall, Abrollen, auf dem Knie angekommen; Kappe da, eine Beere, Mund zu).
- Danach Bild 29 höchstens **1,5 s** halten (Standbild-Grenze).
- Ergibt **2,75 s**. Einstellung 75a dafür um 0,25 s kürzen; das macht das Studio im Schnitt.
- Augen in Bild 0–29 lokal auf das Grau aus dem Sheet (cali.png) einfärben, nur Iris, mit weicher Maske.
- Der Rauch steht in der Halte ebenfalls still. Das ist bei 1,5 s vertretbar.

## 074 Max, Wurf (`clips/e074_roh_v1_FEHLER_nachgreifen.mp4`, 5 s): Teil 0–2,75 s verwendbar

Bis Bild 66 (2,75 s):
- Ausholen über den Kopf, Beinheben, Wurf nach links, Nachschwung.
- Wurfarm durchgehend der rechte. Das Seil wechselt beim Eindrehen des Körpers mit nach vorn; das ist eine Körperdrehung, kein Seitenwechsel.
- Am Gürtel hängen 4 Büschel, nach dem Wurf ist die Hand leer. Mund geschlossen, Hauer sichtbar. Kein Morphing.

Ab etwa 2,9 s greift er ein neues Büschel. Das ist nicht verwendbar.

Bewertung der Vorschläge:
- **Hin-und-her-Schleife:** abgelehnt. Eine rückwärts laufende Erholungsbewegung liest sich als Zucken, und die Grenze „kein Gleiten/Morphing“ wäre verletzt.
- **Büschel wegretuschieren:** abgelehnt. Der Griff zum Gürtel bliebe als sinnlose Armbewegung, und das über 50 Bilder.
- **Empfehlung ohne Kosten:** Bilder 0–66 verwenden, danach Bild 66 höchstens 1,25 s halten. Ergibt **4,0 s**. Einstellung 74 von 5 auf 4 s kürzen; der Untertitel „Dann eben nicht.“ hat damit noch genug Lesezeit.
- **Mit Budget (Sirs Entscheidung):** eine neue Erzeugung mit Start- **und Endbild**, Endbild = Bild 66. Dann kann das Modell nicht nachgreifen.

## Zusammenfassung

Beide Einstellungen lassen sich ohne weitere Kosten retten. Dafür werden sie gekürzt, 074 um 1,0 s und 75a um 0,25 s, und bei 75a werden die Augen lokal eingefärbt. Ob gekürzt wird oder nachgekauft, entscheidet Sir.

---

## Nachprüfung der Rettungsfassungen (Commit 6f93988), 27.12.2026

### 074, `e074_zweier_4s.mp4`: FREIGEGEBEN (vorbehaltlich Sirs Entscheidung über die Kürzung)
- 97 Bilder, also 4,04 s. **Ein Bild zu viel:** bitte auf 96 Bilder (4,00 s) kürzen, das letzte Haltebild fällt weg.
- Die längste Halte ist 31 Bilder lang (1,29 s): das Zweier-Paar von Bild 66 plus die Halte. Grenze 1,5 s eingehalten.
- Größter Sprung 7,4, kein Nachgreifen mehr.

### 075a, `e075a_zweier_2_75s.mp4`: FREIGEGEBEN mit zwei Auflagen
1. **Halte zu lang:**
   - Bild 29 steht mit seinem Zweier-Partner 28 insgesamt **38 Bilder = 1,58 s** (Grenze 1,5 s).
   - Bitte die angehängte Halte um 2 Bilder kürzen. Dann steht das Bild 36 Bilder lang, gesamt 64 Bilder = 2,67 s.
   - Einstellung 75a wird damit um 0,33 s kürzer.
2. **Augenfarbe:** Weg (a) ist richtig, aber **nur die Iris übernehmen.**
   - Bild 29 per Gemini-Edit auf „grey iris as on the model sheet“ ändern lassen (ca. 0,14 €).
   - Aus dem Ergebnis **nur den Augenbereich** mit weicher Maske in das Original-Bild 29 einsetzen (und in 28, das identisch ist). Den Rest des Edits verwerfen.
   - So gibt es keinen Sprung bei 27→28 außer der Irisfarbe selbst.
   - Die braunen Augen in Bild 24–27 sind 4 Bilder (0,17 s) lang und in Bewegung. Das ist vertretbar.

---

## Nachprüfung 2 (Commit 82856fb), 27.12.2026

| Clip | Ergebnis |
|---|---|
| 074 `e074_zweier_4s.mp4` | 96 Bilder = 4,00 s, längste Halte 1,25 s. **FREIGEGEBEN.** |
| 075a `e075a_zweier_2_67s.mp4` | 64 Bilder = 2,67 s, längste Halte genau 1,5 s. Bild 0–27 unverändert (mittlere Abweichung 0,4). Der Sprung 27→28 (17,2) war schon im Original und ist ein normaler Zweier-Wechsel. **FREIGEGEBEN.** |

Iris in 075a:
- Im Video gemessen RGB (100,100,98) bzw. (93,93,90): neutrales Grau.
- Neben der warmen Haut wirkt das in der Vergrößerung leicht bläulich. In Originalgröße ist die Iris etwa 20 px groß und liest sich grau, wie im Sheet.
- Die von Hand gesetzten Ellipsen sind in 1080p nicht als Kante zu sehen.
- Dass die Koordination den Gemini-Edit verworfen hat, statt ihn mit Formsprung einzusetzen, war richtig.

Beide Clips können eingebaut werden, sobald Sir über die Kürzungen in Block 07 entschieden hat (74 um 1,0 s, 75a um 0,33 s).
