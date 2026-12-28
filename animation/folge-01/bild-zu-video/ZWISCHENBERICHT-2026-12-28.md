# Zwischenbericht Bild-zu-Video, Folge 1 (Koordination, 28.12.2026, 05:30 UTC)

## Gemini-Guthaben ist aufgebraucht
- Seit 05:29 UTC antwortet die Gemini-API mit „402: Your prepayment credits are depleted“.
- Sirs Auftrag, das restliche Guthaben bis zum Aufstehen für möglichst viel Fortschritt zu nutzen, ist damit erfüllt.
- Laut meinem Kassenbuch (KASSENBUCH.txt) sind es insgesamt etwa **121 €**. Maßgeblich ist der Betrag in AI Studio.
- Ohne neues Guthaben gibt es keine Erzeugungen und keine Gemini-Prüfungen mehr. Lokale Nacharbeit (Retusche, Umtakten, Zusammensetzen) geht weiter.

## Fertig und von der Kontrolle freigegeben (Dreier mit Halten, Ordner `dreier/`)
| Nr | Datei | Hinweis |
|---|---|---|
| 028 | e028_dreier.mp4 | mit Start- und Endbild |
| 036 | e036_dreier.mp4 | |
| 037 | e037_dreier.mp4 | |
| 044b | e044b_dreier.mp4 | |
| 050a | e050a_dreier.mp4 | kleine orange Beere, Grimm ohne Kapuze |
| 053 | e053_dreier.mp4 | |
| 056 | e056_dreier.mp4 | |
| 059 | e059_dreier.mp4 | |
| 059a | e059a_dreier.mp4 | Hintergrund mit Bewegungsunschärfe |
| 067 | e067_dreier.mp4 | Grimm nach Konzept |
| 074 | e074_dreier.mp4 | |
| 075a | e075a_dreier.mp4 | |
| 076 | e076_dreier.mp4 | Rückzug nach rechts, neues Schlüsselbild v3 |
| 034 | e034_dreier_ebenen.mp4 | Figuren gehen selbst über Grün, Fußhaftung gemessen |
| 061 | e061_dreier.mp4 | eine Beere, rechter Arm; Faust nachgezeichnet |
| 075 | e075_dreier.mp4 | Mund lokal geschlossen |

**Nachtrag 06:10 UTC:** 034 ist FREIGEGEBEN. Die Schlüsselbilder 027, 038 und 048 sind lokal auf die geforderte Büschel- bzw. Beerenzahl gebracht (cd07303). 044a ist offen, weil von hinten kein Platz für sechs Büschel ist; die Entscheidung liegt bei der Kontrolle. 030, 052 und 080 lassen sich nicht schneiden, weil ihre Quellclips 018, 051 und 065 nie animiert wurden.



## Offen und ohne Guthaben nicht machbar
- **035, 044:** Mehrfiguren-Gehszenen nach dem 034-Verfahren. Kulissen sind schon geleert (`ebenen/`). Gemini-Freistellung und Gänge fehlen noch.
- **062:** Toni läuft nach links, Treffer, Sturz. Zwei Fehlversuche, zurückgestellt. Geplant ist das 034-Verfahren.
- **077:** hohe Totale vom Rückzug. Noch nicht erzeugt.
- **027, 038, 044a:** Schlüsselbilder nach der Zählregel freigegeben (044a von hinten: 4 Büschel am Gürtel und 1 in der Hand sichtbar, 2 verdeckt). **048:** Neufassung auf dem richtigen Grundbild liegt bei der Kontrolle. Das Animieren aller vier braucht Guthaben.
- **043:** Schlüsselbild frei, noch nicht animiert.
- **030, 052, 080:** Ihre Quellclips 018, 051 und 065 fehlen. Die Werkstatt hat umgeplant: Jedes Paar (018/030, 051/052, 065/080) wird ein einziger Clip, also drei Erzeugungen statt sechs, sobald Guthaben da ist.

## Neue Werkzeuge (in diesem Ordner)
| Werkzeug | Zweck |
|---|---|
| `logik.py` | Gemini-Logikprüfung (Sirs Anordnung) |
| `pruefung.py` | 5-Punkte-Bewertung der Werkstatt |
| `gesicht.py` | Gesicht und Mund je Zeichnung finden |
| `ebenen/setzen3.py` | Figuren über die Kulisse setzen |
| `ebenen/fuss.py` | Fußmessung |

## Bekannte Schwächen, offen gesagt
- **Die 5-Punkte-Bewertung ist streng und streut.** Auch die freigegebenen 036 und 037 bekommen bei Bodenhaftung und menschlichem Gefühl nur 3, also REDO. Derselbe Clip schwankt zwischen den Läufen um ±1. Ich nutze sie deshalb als Hinweis, abnehmen tut die Kontrolle. Die Schwelle sollte Sir festlegen.
- **Gemini kann kein Laufbandgehen.** Bei Brökk rutschte der Standfuß nach vorn. Ebenen über die Kulisse zu schieben ergibt deshalb Fußgleiten. Abhilfe: Die Figuren gehen selbst durchs Bild.
- **Geminis Bildbearbeitung stellt Figuren nicht verlässlich frei.** Bei 035 gelang es nur für 1 von 4 Figuren.
- **Mein Fehler bei der Richtungsmessung:** Das Vorzeichen war vertauscht und ist behoben. Die betroffene Fassung 062 v4 habe ich zurückgezogen.

## Sir hat entschieden
- 90er-Filter in milder Stärke (`stil-90er/neunziger_mild.py`); das Studio wendet ihn in v12 auf alle Clips an.
- Dreier mit Halten.
- Büschelzahl: in Nah- und Halbnahaufnahmen exakt, in Totalen konstant.
