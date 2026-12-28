# Beerenkrieg F01 – Prolog · Runde 11: KI-Fassung mit den Hinweisen der Kontrolle

Runde 10 ist technisch freigegeben (`kontrolle/v7-musik-8-bericht.md`, Abschnitt Runde 10). Runde 11 setzt die zwei Hinweise um:
- **Donner 1 +3 dB:** Effekt gegen Musik +8,2 dB (R10 +5,3). Spitze gegen 1 s davor 5,9 dB (R10 4,7 → 125 %).
- **Master leiser:** −0,5 dB statt der geforderten −0,3 dB, weil der lautere Donner 1 die Spitzen wieder angehoben hat.
  MP4 **−16,4 LUFS, LRA 2,9, TP −1,6 dBTP**; nach AAC 128k −1,5 dBTP (aus dem MP4 und aus der WAV gemessen).
- Alles andere unverändert: Stimme gegen Musik im Sprachband c1 18,4 · m2 10,7 · c3 10,5 · c4 10,5 · m5 10,8 dB; Donner 2 4,2 dB über der Trommel.
- Datei jetzt `beerenkrieg-f01-prolog-v7-musik-11.mp4` (Ordner v7-musik-10 umbenannt). Probe mit Stimmen: −15,7 LUFS, TP −1,4.

---

## Runde 10

**Auftrag des Nutzers (28.12.):** Die Musik soll deutlich wirkungsvoller werden, in Richtung großer Fantasy-Anime-Scores und
Zimmer-Handwerk, auf jede Situation abgestimmt, gemacht mit dem bereitgestellten KI-Werkzeug. Die Soundeffekte gehen in dieselbe Richtung.
Bedingung: Die Musik darf sich nicht mit dem Bild beißen und darf die späteren menschlichen Sprecher nicht zudecken; keines von beiden zu laut.
**Grundlage:** Runde 9 (Bild v7, ohne Satzlücken). **Datei damals:** `beerenkrieg-f01-prolog-v7-musik-10.mp4`, Videostrom MD5-gleich mit v7, ohne Stimmen.
**Probe mit Stimmen:** `pruef-mit-platzhalterstimme.mp4` (Platzhalter aus `assets/vo` in Sprecherlautstärke).
**Zurück zur alten Fassung:** `KI=0 node song.js` (Synth-Musik und Synth-Effekte von Runde 9).

## Was gemacht wurde
- **Musik:** ElevenLabs Music mit einem Abschnittsplan, dessen Grenzen die Schnitte aus `score.js` sind (`assets/ki/musik-prolog-plan.json`).
  Abschnitte: Alter Baum 0–6 s (Holzflöte, Harfe, Liegeton) · Beeren 6–11 s (Streicher, Celesta) · Niemandsland 11–17 s (Spiccato-Ostinato, Taiko-Herzschlag, Crescendo) ·
  Hain der Wacht 17–21,75 s (helle Flöte, Harfe, leiser als das Finale) · Donnersippe 21,75–25,95 s (Blech-Braam, Taiko-Puls, wachsend) · Höhepunkt ab 25,95 s.
  Kein Künstler- oder Titelname im Plan, nur Handwerk. Vier Fassungen erzeugt. Die ersten zwei klangen ab 23 s aus und waren beim zweiten Donner fast stumm,
  deshalb verworfen. Von den beiden neuen hatte Fassung d einen lauten Schlag bei 24,75 s mitten in Max' Satz und fiel ebenfalls weg. Genommen ist Fassung c:
  Ihre stärksten Schläge lagen bei 6,04 s und 26,04 s. Um 70 ms vorgezogen, liegen sie auf dem Schnitt und auf Donner 2.
- **Soundeffekte:** ElevenLabs Sound Effects (Prompts in `assets/ki/sfx-prompts.tsv`): Kriegstrommel mit magischem Aufflammen, drei Kristall-Glitzer,
  Banner im Sturm, wehender Umhang, fernes Grollen, naher Donnerschlag. Je zwei Fassungen erzeugt; genommen ist jeweils die mit dem schärfsten Anschlag.
  Für Banner und Umhang wechseln die beiden Fassungen ab. Jeder Effekt ist um seinen gemessenen Anschlag bzw. sein Maximum versetzt und sitzt so auf dem
  Ereignis aus `score.js`. Wind von links, Grillen und Blätter bleiben die freigegebenen Synth-Klänge.
- **Platz für die Sprecher ohne Satzlücken:** feste Absenkung NUR im Sprachband (Glocken-EQ 600 Hz und 2 kHz) je Musikabschnitt: 0 / −3 / −4 / −16 / −17 dB,
  auf Donner 2 wieder 0. Bass, Taiko und Höhen bleiben voll. Die Werte hängen an den Musikabschnitten, nicht an den Sätzen.
- Der feste Ausgleich je Abschnitt ist für die KI-Fassung auf ±3 dB begrenzt, damit der Aufbau der Musik erhalten bleibt. Den Hall der alten Synth-Musik bekommt die KI-Musik nicht.

## Messung (gemessen, nicht gehört)
| | Runde 9 | Runde 10 |
|---|---|---|
| MP4 integriert | −16,0 LUFS | **−15,9 LUFS** |
| True Peak MP4 | −1,4 dBTP | **−1,0 dBTP** (an der Grenze) |
| LRA / Kurzzeit-Spanne 3–26 s | 4,5 / 5,5 LU | **2,8 / 4,3 LU** |
| Donner 2 über Trommel | 5,1 dB | **4,2 dB** |
| Probe mit Stimmen | – | −15,7 LUFS, LRA 6,1, TP −1,4 |

- **Stimme gegen Musik im Sprachband 300–3400 Hz** (`stimme-gegen-musik.txt`): c1 18,4 · m2 10,7 · c3 10,5 · c4 10,5 · m5 10,8 dB (Ziel ≥ 10). Vor der Sprachband-Absenkung lagen c4 bei 3,7 und m5 bei −0,6 dB.
- **Effekte auf dem Bild:** Trommel −30 ms, Glitzern 1–3 ±0 ms, Donner 2 −10 ms. Banner und Umhang haben ihr Maximum auf dem Böen-Maximum (Umhang 1 +150 ms). Donner 1 beginnt auf dem Ereignis und schwillt bis 22,5 s an.
- **Musik an den Bildereignissen:** stärkster Anstieg vor den Schnitten 6 / 11 / 17 / 22 s bei −30 / −35 / −30 / −40 ms (innerhalb ±1 Bild), auf Donner 2 +15 ms (Anstieg 10,6 dB).
- **Effekt gegen Musik im Fenster:** Trommel +9,8 · Glitzern +3,9 / +2,1 / +0,5 · Banner +0,9 / +2,5 / +1,4 · Umhang +1,4 / +4,0 · Donner 1 +5,3 · Donner 2 −1,6 dB (der Orchesterschlag gehört zum Treffer).
- Je Einstellung: E1 −17,2 · E2 −15,9 · E3 −15,3 · E4 −15,8 · E5 −16,6 LUFS.

## Offen / ehrlich
- **Leitmotive:** Die KI-Musik spielt NICHT unsere Leitmotive aus `LEITMOTIVE.md` (Alter Baum, Wacht, Donnersippe). Sie folgt Tonart, Stimmung und Instrumentierung, aber eigenen Melodien. Für die Serie müssten die Themen entweder in den Plan (Melodie-Beschreibung) oder als eigene Stimme darübergelegt werden.
- Ob es nach großer Anime-Musik klingt, kann ich nicht hören. Bitte anhören, am besten `pruef-mit-platzhalterstimme.mp4` und die Hauptspur nacheinander.
- In der Kontroll-Methode „gegen 1 s davor“ liegt Glitzern 2 bei 58 % von Runde 9, weil das lautere Glitzern 1 in diese Sekunde fällt. Gegen die Musik liegt Glitzern 2 bei +2,1 dB.
- Lizenz: Musik und Effekte sind mit dem ElevenLabs-Konto des Nutzers erzeugt; die Nutzungsbedingungen des Kontos gelten.
