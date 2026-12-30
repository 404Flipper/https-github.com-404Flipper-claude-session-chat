# Abnahme Sprecherpaket F01 – Teil 4 (Takelisten), Prüfung Teil 6 (M&E) und Teil 7 (Technik)

Stand: Sammelbranch claude/charming-darwin-3h2ryu d483c83; Stems Musik c0cd3f6. Dialogbuch im Paket = ElevenLabs 4711472 (bytegleich).

## Teil 4 – Takelisten (Koordination): **abgenommen**
Programmatisch gegen das Dialogbuch geprüft:
- 66/66 Zeilen genau einmal, keine fremde Zeile, jede in der Liste ihrer Figur (BROEKK ohne Umlaut).
- TC Ein/Aus, Fenster, Modus und Text je Zeile identisch mit dem Dialogbuch; keine negative Reserve.
- Take-Regel eingehalten: 3 Takes bei Reserve ≥ 0,5 s, 4 bei < 0,5 s (je eine Zeile bei Max und Pip).
- Keine personenbezogenen Daten.

Abstimmung mit Teil 7 nötig (kein Fehler in Teil 4 selbst):
1. Wildtrack-Arten: Takelisten nennen „Atmer, Anstrengung, Lacher, Treffer-Reaktion“, Teil 7 nennt ANSTRENGUNG, LACHEN, SCHREI, ATMEN, KAMPF, UEBERRASCHUNG, SCHMERZ. Bitte eine Liste und die Dateinamen-Kürzel aus Teil 7 in die Takelisten übernehmen.
2. Teil 7 verlangt „angekreuzte Takeliste als CSV“, geliefert werden Markdown-Listen. Entweder CSV mitliefern oder Teil 7 auf Markdown ändern.
3. Raumton (Teil 7, Abschnitt 2) in den Takelisten als letzte Position je Sitzung aufführen.

## Teil 6 – M&E (Musik): **technisch in Ordnung**, mit Vorbehalt Sir-Entscheidungen
Eigene Messung der fünf FLAC-Stems (c0cd3f6):
- Alle 48 kHz / 24 bit / Stereo, 438,167 s = 10 516 Bilder.
- LUFS / TP: gesamt −16,1 / −2,4 · musik −17,0 / −1,7 · atmo −18,8 / −5,4 · effekte −15,5 / −2,1 · rest −31,7 / −9,1 – deckt sich mit me-messung.json.
- Musik + Atmo + Effekte + Rest = Gesamt, größte Abweichung 3,6·10⁻⁷.
- Gegen den Ton von v12: Versatz 0 Samples, Restdifferenz −16,8 dB (AAC-Codierung von v12).
- Stimmenfreiheit Prolog: Gesamt gegen R12-Vorschau ohne Stimmen im Sprachband je 0,5 s höchstens +0,3 dB – keine Platzhalterstimme in der M&E.
- F01_ME_einstellungen.csv: 95 Einstellungen, lückenlos bis 438,167 s.

Vorbehalt: Die M&E ist der **bisherige Ton von v12 mit Prolog R12**. Offen bei Sir: Prolog R13/R14 und ElevenLabs-Ton (v5) gegen bisherigen Ton. Nach Sirs Wahl müssen die Stems neu gerechnet und erneut geprüft werden.

## Teil 7 – Technische Vorgaben (Entwurf Musik): **zurück zur Überarbeitung**
Format, Dateinamen, Pegel, Raum und Datenschutz sind gut. Zwei Stellen widersprechen der Serienregel bzw. dem Dialogbuch:
1. Abschnitt 4: „Bildstimmen (Mund sichtbar)“ und „steht im Dialogbuch (on/off)“ – in der Serie ist nie ein Mund sichtbar. Ersetzen durch: „Bildzeilen (Figur im Bild, Mund verdeckt/Profil/abgewandt) natürlich ≈ 25 cm; Modus laut Dialogbuch (Bild / Off / Gedanke / Erzähler)“.
2. Abschnitt 5: „Lippensynchrone Zeilen (Mund sichtbar …)“ streichen. Ersetzen durch: „Keine Lippensynchronität. Alle Zeilen liegen im Timing-Fenster des Dialogbuchs; Bildzeilen möglichst ±0,2 s am Fenster.“
3. Abschnitt 5: „nicht über einen Schnitt hinaus“ – Ausnahme ergänzen: Zeilen, die das Dialogbuch ausdrücklich über einen Schnitt führt (B07-005, 076→077).
4. Wildtrack-Arten und Lieferformat der Takeliste mit Teil 4 abgleichen (siehe oben).

## Nachtrag: Teil 7 in d3ffacb (Musik + Studio gemeinsam)
- Punkt 1–3 erledigt: „keine lippensynchronen Zeilen“ (Z. 38), alle Zeilen nach Timing, Schnitt-Ausnahme mit B07-005 (Z. 42), Timecodes auf Studio 35924fd.
- Punkt 4 offen, jetzt bei der Koordination (Teil 4): Takelisten auf die Wildtrack-Arten und das Namensschema aus Teil 7 umstellen
  (`F01_<FIGUR>_WILD_<ART>_T<Take>.wav`, Unterstrich statt Bindestrich; Arten ANSTRENGUNG, TREFFER, LACHEN, SCHRECKEN, WEINEN (Toni), ATMEN, SCHREI),
  Raumton `F01_RAUMTON_S<Nr>_T01.wav` aufnehmen und die Takeliste zusätzlich als CSV erzeugen.
- Teil 7 damit **abgenommen**, vorbehaltlich der Studio-Bestätigung zu Abschnitt 7.

Zur R14-Prüffassung: Die Musik erklärt die ≈ −10 dB Differenz mit der gemeinsamen Normierung der Probe auf −16 LUFS (Bett −2,7 dB). Rechnerisch ergibt ein Faktor 0,733 eine Restdifferenz von 20·log10(0,267) = −11,5 dB – passt zu meiner Messung. Erledigt.

## Nachtrag 2: Teil 4 auf 7f70e06, Teil 7 auf 83c593e
- **Teil 4 (7f70e06): endabgenommen.** CSV je Figur: 66/66 Zeilen, TC/Modus/Text = Dialogbuch 4711472. Wildtracks im Schema `F01_<FIGUR>_WILD_<ART>_T<Take>.wav`, sieben Arten, WEINEN nur Toni; SCHRECKEN/SCHREI bei allen Figuren (Obermenge von „nach Rolle“, unschädlich). Raumton als letzte Position.
- **Teil 7 (83c593e): abgenommen bis auf eine Zeile.** Modi und Abstände laut Dialogbuch, keine Lippensynchronität, Schnitt-Ausnahme, Wildtrack-Arten – alles gut.
  Widerspruch: 83c593e verlangt die Takeliste „im Format von Teil 4 (Markdown)“, Teil 4 liefert inzwischen CSV je Figur als Lieferformat (Markdown nur zum Lesen).
  Entscheidung Kontrolle: **CSV ist Lieferformat** (maschinenlesbar, Spalte `gewaehlt`). Musik ändert Abschnitt 7 entsprechend; danach Sammelbranch von d3ffacb auf den neuen Stand heben.

## Nachtrag 3: Teil 7 auf 7312f33 – **abgenommen**
Diff 83c593e → 7312f33: nur die Lieferzeile (Abschnitt 8) geändert, jetzt CSV `F01_takeliste_<FIGUR>.csv` mit Spalte `gewaehlt` (= Spalte in 7f70e06), Markdown nur Lesefassung. Studio hat Abschnitt 7 (Pegelziele) bestätigt.
Sammelbranch bitte auf Musik 7312f33 heben.

## Nachtrag 4: Teil 7 auf 3cedef1 – **abgenommen**
Abschnitt 6 nach Sirs Mund-Entscheidung (991e2bd): Münder in der Bildvorlage zu, in der Endfassung animiert; Bild-Zeilen ±0,2 s und deutlich artikuliert, besonders die Bild-Zeilen der Kategorie P; Off, Gedanke und Erzähler frei und ohne Mundanimation. Widerspruchsfrei.

## Festlegung Modus B02-009 „Früher.“ (019)
Teil 1 führt Off, Teil 5 (Studio 00e992d) Gedanke. Es gilt **Off**: PRODUKTIONSPLAN Einst. 19 „UT Cali (Off): ‚Früher.‘“; Cali ist in der Szene (018 im Bild) und antwortet Pip hörbar. Das Studio stellt Teil 5 auf Off. Für die Mundanimation ohne Folgen (keine Mundbewegung in beiden Fällen); für die Sprecheraufnahme: Abstand 25 cm, nicht 15 cm.

## Nachtrag 5: Teil 6 neu gerechnet (Musik 1f528e0) – Prolog R14 ok, Blöcke noch alter Ton
- 5 Stems, 438,167 s, Summe = gesamt (3,6·10⁻⁷), gesamt −16,0 LUFS / −2,4 dBTP – bestätigt.
- Prolog 0–27 s gegen freigegebene R14-Vorschau (AAC): Versatz 0 Samples, Pegel +0,07 dB, Korrelation 0,980, Rest −14 dB – im Rahmen der AAC-Codierung der Vorschau.
- **Offen:** Ab 27 s sind die Stems laut Musik samplegleich mit dem alten Stand, also bisheriger Block-Ton. Sir hat für die Blöcke den **ElevenLabs-Ton (Fassung 5)** entschieden; Stems dafür liegen bei ElevenLabs b5384fe (vor dem Limiter, neu begrenzen). Teil 6 erst danach abnehmbar.

## Nachtrag 6: Teil 6 (Musik be4a5f8) – R14 + ElevenLabs F5 – **abgenommen**
- 5 Stems 48 kHz/24 bit/Stereo, 21 032 000 Samples = 438,167 s = 10 516 Bilder; Summe = gesamt (3,6·10⁻⁷).
- LUFS/TP: gesamt −16,2/−2,4 · musik −18,5/−2,5 · atmo −20,9/−3,7 · effekte −17,6/−3,0 · rest −31,7/−10,9 – bestätigt.
- Gegen Ton v13 720p (Studio 47e2e5f): Versatz 0, −0,11 dB, Korrelation 0,995, Rest −19,8 dB (AAC). Gegen Bildvorlage: Versatz 0, Korrelation 0,988.
- Hinweis Größe: gesamt 97,1 MiB, atmo 95,6 MiB – knapp unter 100 MiB je Datei; bei künftigen Änderungen ggf. teilen.
- Studio tauscht die M&E-Summe 1:1 in die Bildvorlage; diesen Commit prüfe ich auf Bitgleichheit nach.

**Damit Sprecherpaket Teil 8: alle Teile 1–7 abgenommen.** Benennung v13 (Tonstand R14 + EL5 in der GESAMT-NOTIZ) ist für die Kontrolle in Ordnung.

## Nachtrag 7: Teil 6 auf Musik 3e8f4b3 – **abgenommen**
Gegen be4a5f8: Prolog samplegleich (Abweichung 0), Blöcke exakt um 48 Samples (1 ms) früher (Abweichung 0 bei Verschiebung 48), Länge 21 032 000 Samples, −16,2 LUFS / −2,4 dBTP. Die 1 ms gleicht die Begrenzer-Vorausschau aus und ist für Sprecher und Bild unerheblich (< 1/40 Bild). Bildvorlage-Tausch auf 3e8f4b3 prüfe ich nach Meldung des Studios.
