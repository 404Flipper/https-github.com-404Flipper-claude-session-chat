# Zeichenaufträge Folge 1 (Qualitätsstandard v2)

Je Einstellung eine Datei `eNNN.json` im Format des Koordinators (Pilot 053 liegt beim Koordinator).
Erzeugt mit `animation/werkzeuge/asset_werkstatt/zeichenauftraege.py`, das bei jedem Lauf prüft:
Summe `halten` = Dauer × 24, keine Figurzeichnung länger als 36 Bilder (Atmen/Blinzeln im Wechsel).

- Jede Zeichnung hat eine eigene `id`. Wiederverwendung (Vorgabe Sir/Koordinator):
  - `{"id":"05","wie":"00"}` – Zeichnung 00 derselben Folge wiederholen (Atem-/Blinzelwechsel, Zyklen).
  - `{"id":"00","pose":…,"bib":"max_rueck_stehend_6bueschel"}` – Zeichnung der gemeinsamen Bibliothek; gleicher bib-Name in mehreren Einstellungen = dieselbe Zeichnung. Kontinuität steckt im Namen (Büschel-/Beerenzahl, Brille, Schürze), damit nie eine falsche Zahl wiederverwendet wird. Gehzyklen: `<figur>_gehen_<richtung>…_<phase 0–7>`.
  - `{"id":"03","von":"00","transform":"drehen:45|skalieren:1.20"}` – nur gedreht/skaliert/gespiegelt. Erweiterung: `verschieben:dx,dy` in Prozent der Bildbreite/-höhe für fliegende Objekte (49, 61a, 33).
- Effektebenen dürfen in ruhenden Phasen („no effect“) länger stehen.
- Kontinuität steht in `fest`: Cali 7 → 6 (ab 48) → 5 (ab 61) Beeren im Beutel; Max 6 → 5 (ab 53) → 4 (ab 74) Büschel am Gürtel; Tonis Brille ab 62 verschmiert; Brökks Schürze ab 55 mit Spritzern. Büschel ohne sichtbare Zündschnur.
- Sprechende Figuren tragen in `fest` die Synchro-Vorgabe (Mund geschlossen und unverändert bzw. verdeckt).
- Blickrichtung: Die Wacht (Cali & Co.) blickt und wirft nach rechts, die Donnersippe kommt von rechts und zieht nach links; in 76/77 zieht sie nach rechts ab.
- Kernfarben mit Hexwert stehen in jedem `fest` (aus den Model Sheets gemessen; Beeren und Pips Trank #E8682A nach Vorgabe), gegen Farbdrift.
- Max: Rückansicht nur, wo das Drehbuch sie vorschreibt (15, 22, 25, 53, 68, 83); in 27, 70, 74 Dreiviertel von vorn, Mund durch Arm/Schulter verdeckt oder geschlossen und unverändert.
- Rückblenden 4, 5, 72: Kampf-Kontinuität (Zahlen, Spritzer) gilt dort nicht; 72 mit Haarzerzausen, 4/5 mit Wind und Kopfdrehung zueinander.
