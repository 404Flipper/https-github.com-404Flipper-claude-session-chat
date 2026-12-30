# Prüfliste Abnahme Sprecherpaket Folge 1 (Teil 8, Kontrolle)

Grundlage: Gesamtfassung v12 (Studio 5b67c0f), 10 516 Bilder = 438,17 s. Auftrag: `animation/folge-01/sprecher/AUFTRAG-sprecherpaket.md` (3ad3b48).

## Referenz der Kontrolle
`referenz-untertitel-v12.csv`: 66 Zeilen, aus den Block-`zeiten.json` der in v12 verbauten Fassungen gerechnet (Prolog 27,0 s, dann B01 v5 … B08 v5 aneinander; die Summe ergibt genau 438,17 s). Figur und Off stammen aus der Einstellungsliste v2.
- Verteilung: Max 22, Cali 13, Fenja 8, Pip 6, Brökk 5, Toni 4, Grimm 2, Selin 1, Prolog-Off 5.
- 23 Zeilen sind als Off oder gedämpft markiert, dazu die 5 Prolog-Zeilen.
- **Offene Frage ans Dialogbuch:** Wer spricht den Prolog? Die Liste sagt nur „Off-UT“. Zeile 5 („Meine Armee. Und mein kleiner Bruder …“) passt zu Cali.

## Prüfpunkte
| Nr | Teil | Prüfung | Methode | Grenze |
|---|---|---|---|---|
| D1 | Dialogbuch | Jede der 66 Referenzzeilen ist enthalten, Text wortgleich (Satzzeichen, „’“, „…“) | Abgleich CSV gegen CSV | 66/66, 0 Abweichungen |
| D2 | Dialogbuch | Timecode Ein/Aus je Zeile | gegen Referenz und gegen den eingebrannten Untertitel in v12 (Stichprobe je Block) | ±2 Bilder (±0,083 s) |
| D3 | Dialogbuch | Zeilen-ID eindeutig, Schema `Bnn-nnn` bzw. `P-nnn` | Skript | keine Doppel |
| D4 | Dialogbuch | Figur je Zeile | gegen Einstellungsliste | 66/66 |
| D5 | Dialogbuch | on/off/Gedanke je Zeile; **Synchro-Regel**: Steht eine Figur im Bild und spricht „on“, muss ihr Mund sichtbar und bewegt sein, sonst Off; Off-Zeilen haben im Bild geschlossenen oder verdeckten Mund | Abgleich mit der Mundliste des Studios (Teil 5) und Stichbildern aus v12 | 0 Widersprüche |
| D6 | Dialogbuch | Länge (s) passt zum Fenster Ein–Aus; Silben je Sekunde ≤ 6 (sprechbar) | Rechnung | Warnung über 6 |
| G1 | Glossar | Alle Namen und Eigenbegriffe aus Dialogbuch und Einstellungsliste enthalten (mindestens Max, Cali, Toni, Grimm, Selin, Fenja, Pip, Brökk, Wacht, Donnersippe, Alte Eberesche/Alter Baum, Donnerfelsen, Niemandsland) | Wortliste aus allen Zeilen gegen Glossar | 100 % |
| G2 | Glossar | Lautschrift, einfache Umschrift, Betonung je Eintrag; **Brökk** mit ö | Sichtprüfung | vollständig |
| R1 | Rollenprofile | Je sprechender Figur ein Profil, Zahl der Zeilen und Gesamtlänge stimmen mit dem Dialogbuch | Zählung | exakt |
| R2 | Rollenprofile | Alter, Wesen und Erscheinung passen zum Model Sheet und zu den Serienentscheidungen (Cali graue Augen, Grimm ohne Kapuze und stämmig, Toni rundes Gesicht, Cali wirft einzelne Beeren usw.) | gegen `referenzen/figuren/*` und SERIENREGELN | 0 Widersprüche |
| R3 | Rollenprofile | Vorsprechzeilen stammen wörtlich aus dem Dialogbuch | Abgleich | wortgleich |
| B1 | Bildvorlage | v12-Bild bitgleich bzw. bildgenau, Timecode eingebrannt, Zeilen-ID und Untertitel, **keine Probestimmen** | MD5/PSNR, Tonspur prüfen | 10 516 Bilder |
| B2 | Mundliste | Jede Einstellung mit sichtbarem, bewegtem Mund gelistet | Abgleich mit Synchro-Regel und v12 | vollständig |
| M1 | M&E | Stems gleich lang wie die Bildvorlage (438,17 s), sprachfrei, Summe der Stems ≈ v12-Ton ohne Sprache | Länge, Korrelation | ±1 Bild |
| M2 | M&E | Pegelvorgabe; True Peak der Stems | ebur128 | ≤ −1 dBTP |
| T1 | Technik | 48 kHz/24 bit, mono, Dateinamensschema `F01_<Figur>_<ZeilenID>_T<Take>.wav` | Sichtprüfung | vollständig |
| K1 | Takelisten | Jede Dialogbuchzeile genau einmal in genau einer Sprecher-Takeliste | Abgleich | 66/66 |
| X1 | Datenschutz | Keine persönlichen Daten von Sir oder Sprechern im Repo | Durchsicht | 0 Treffer |

## Ablauf
Jede Abteilung meldet Commit und Pfad an die Koordination. Ich prüfe jeden Teil sofort nach Eingang. Der Bericht geht nach `kontrolle/sprecherpaket/abnahme-<teil>.md`, das Urteil an die Koordination und die zuständige Abteilung.
