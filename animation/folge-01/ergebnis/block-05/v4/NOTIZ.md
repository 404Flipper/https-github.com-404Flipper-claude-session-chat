# Block 05 v4 – Kontinuität: Büschel ohne Zündschnur

Anlass: von Sir bemerkt, über die Koordination. Die Beerenbüschel haben laut Sheet **keine Zündschnur**. Das Drehbuch (Rev. 17) schreibt in 53 nur „SFX: Zündschnur“, also ein Geräusch. Der sichtbare Glimmpunkt aus v2/v3 war ein Planungsfehler.

Änderungen:
- **53:** Der Glimmpunkt (`assets/figurteile/glimmen.png`, additiv, flackernd, 1,25–3,04 s) ist entfernt. Sonst ist das Bild unverändert: Pose, Wurf, Speedlines.
- **53, Ton:** Neues Geräusch `zuendschnur` (knisterndes Zischen) im Ausholen-Hold, 1,25–3,05 s der Einstellung, Stärke 0,7. Bisher lag hier kein Zündschnur-Geräusch, nur der Herzschlag. Der bleibt.
- Der Blockton folgt dem aktuellen, von Sir bestätigten Tonstandard (wie Gesamtfassung v5): keine Satzabsenkung, 10-dB-Lautheitsfenster mit Noise-Gate, lebhaftere Musik, leiser Wind. Deshalb zeigt `ton_pruefung.json` eine Absenkung von etwa 0 dB. Das ist gewollt.
- Ton: −16,2 LUFS, True Peak −2,7 dBTP.

Alle übrigen Einstellungen sind bildgleich zu v3. Sie sind neu gerendert, weil sich die Werkstatt geändert hat (Option `folge`); die Ausgabe ist für normale Figuren identisch.
