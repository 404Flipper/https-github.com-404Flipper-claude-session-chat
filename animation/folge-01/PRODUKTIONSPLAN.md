# Beerenkrieg Folge 1 – Produktionsplan „alles ohne API-Schlüssel“

Stand 22.12.2026, angeordnet von Phil. Zeitrahmen: etwa 9 Stunden ab Abschluss von Prolog v8 (Konturen).
Quelle: Drehbuch „Beerenkrieg – Folge 1: Der Alte Baum (Neufassung)“, Rev. 17. Die Einstellungsliste unten ist daraus übernommen.

## Ziel

Folge 1 soll vollständig als Werkstatt-Fassung vorliegen: alle 95 Einstellungen, 24 fps, 1920×1080, ohne Sprechausgabe, mit Untertiteln, Atmo, SFX und Musik. Wo ein Satz fällt, wird die Musik abgesenkt (wie im Prolog v6). Jede Einstellung wird von der Kontrolle geprüft und korrigiert.

Einstellungen, die später mit Gemini eine neu gezeichnete Pose bekommen sollen, bleiben in der Werkstatt-Fassung eine saubere Notlösung. Sie werden in `ergebnis/GEMINI-NACHARBEIT.md` gesammelt, mit Nummer und gewünschter Pose.

## Regeln (gelten für alle Blöcke)

- Serienregeln aus `animation/SERIENREGELN-entscheidungen.md`: Das Aussehen richtet sich nach dem Sheet, das Handeln nach der Regel.
- Synchro-Regel: Niemand spricht mit sichtbarem Mund. Sprecher erscheinen von hinten, im Profil oder verdeckt. Max spricht nur von hinten, hinter dem Schild oder klein im Hintergrund.
  **Nachtrag (Entscheidung Sir, 30.12.2026):** In der Endfassung bewegen sich die Münder der Figuren, die im Bild sprechen; die Mundbewegung wird dann nach den echten Sprachaufnahmen angelegt. Das gilt auch für Max (Entscheidung Sir, 30.12.2026). Bis dahin bleiben alle Münder geschlossen, und die Max-Regel gilt weiter; es wird nichts neu erzeugt.
- Konturregeln aus der Prüfung v6-konturen: Alpha 2–4 px einziehen, Farbwerte transparenter Pixel ausfüllen, kein Lichtsaum an Kontaktflächen, Kanten ≤ 2 px mit Tuschelinie, keine flachen Oval-Partikel.
- Bewegung in Einsen und Zweien wie im Prolog (Figuren 12 Bilder/s, Kamera 24 Bilder/s). Keine Figur durchquert in weniger als 0,5 s das halbe Bild ohne Speedlines.
- Lichtstufe: Folge 1 spielt am späten Nachmittag. Der Prolog ist golden, ab Teil B ist das Licht warm-neutral, ab Teil E wird es goldener und Richtung Abend.
- Wiederverwendung: Gleiche Hintergründe (HG) und Posen werden einmal als Ebenen gebaut und danach wiederverwendet. Bitte lege dafür eine Asset-Bibliothek unter `animation/folge-01/assets/` an.

## Hintergründe – Quelle ohne Schlüssel

| HG | Ort | Quelle |
|---|---|---|
| HG1/HG2 | Hain (Farne, Stein, Lichtung) | Werkstatt-Malerei aus Prolog v6 (3 Tiefenebenen) |
| HG3/HG5 | Alter Baum, Totale/Stamm | vogelbeerbaum-nah plus Totale aus dem Prolog |
| HG4/HG6 | Alter Baum, Krone/Wurzeln nah | vogelbeerbaum-nah, Ausschnitte |
| HG7/HG8/HG9 | Niemandsland: hohe Totale, Graben, hohes Gras und Hang | wiese-mauer-baum, Ausschnitte und Ebenen |
| HG10/HG15 | Donnerfelsen, Fuß mit Gestrüpp | Donnerfelsen-Ebenen aus dem Prolog |
| HG11 | Siedlungsweg hinter der Hecke | siedlung-hecke |
| HG12 | Abstrakter Speed- und Fokus-Hintergrund | prozedural (Speedlines, Farbverlauf) |
| HG16 | Staubboden mit Stockzeichnung, Aufsicht | gemalt (Werkstatt) |
| HG22 | Graben als reißender Strom mit Trittsteinen | Graben aus wiese-mauer-baum plus gemaltes Wasser und Gischt |
| HG23 | Hang als Geröllhalde | Hang aus wiese-mauer-baum, übermalt |
| HG24 | Donnerfelsen im Sturm | HG10 plus Sturm-Grading und Blitz-Effekt |

## Blöcke

Arbeite die Blöcke nacheinander ab. Jeder Block wird einzeln geliefert: Video, Keyframes und NOTIZ.md liegen unter `ergebnis/block-NN/vN/`. Die Kontrolle prüft einen Block, während das Studio schon am nächsten arbeitet. Korrekturen fließen als neue Version des jeweiligen Blocks ein. Am Ende werden alle Blöcke zu `ergebnis/folge-01-gesamt/` zusammengeschnitten.

### Block 01 – Teil A Rest (6–10), ca. 23 s
- 6 · 5 s · Hain HG2 · CA6 · S + Zoom — Calis Hand mit einer Beere. UT Cali: „Dann ist er gegangen. Einfach so.“ *(Hand aus dem Sheet freistellen und vergrößern, das ist eine Notlösung → GEMINI)*
- 7 · 5 s · Donnerfelsen HG10 · MA6 · L Wind — Max im Profil, Blick auf seinen Gürtel. UT Max: „Einer musste ja gehen.“ *(Profil max_ansicht2, Kopf leicht gesenkt durch Warp)*
- 8 · 5 s · – · CA4 · S + Zoom — Calis Augen verengen sich. UT Cali: „Jetzt ist er der Feind.“ SFX Herzschlag. *(Augenpartie aus dem Sheet, das Verengen per Warp der Lider, keine Narbe)*
- 9 · 4 s · – · MA7 · S + Zoom — Max’ Augen mit oranger Bemalung. UT Max: „Jetzt bin ich der Feind.“ SFX zweiter Herzschlag.
- 10 · 4 s · Alter Baum HG3 als Silhouette + HG12 · S — Standbild Baum mit Speedlines (Titel im Schnitt). SFX Orchester-Schlag. *(Titel „Beerenkrieg“ als Titelkarte einblenden)*

### Block 02 – Teil B 1 (11–22), ca. 60 s
- 11 · 6 s · Hain HG2 · BR1 · L rollende Beere — Brökk kniet am Kessel, Beeren in Reihe. UT Brökk: „Zweiundvierzig Schuss. Alle reif.“
- 12 · 5 s · Donnerfelsen HG10 · MA6 · S + Zoom — Zoom auf Max’ Gürtel mit sechs Büscheln. UT Max: „Sechs Büschel. Mehr gab die Hecke nicht her.“ *(genau 6 Büschel sichtbar)*
- 13 · 5 s · Hain HG2 · PI1 · L Glitzern — Pip neben seinem Rucksack, Fläschchen mit orangem Trank. UT Pip: „Heiltränke sind auch fertig!“ *(Trank in Pips Hand von Lila auf Orange umfärben)*
- 14 · 5 s · HG15 · TO5 · L Kichern — Toni kniet im Profil über einer gebogenen Rute. UT Toni: „Drei Fallen, Chef! Drei Stück!“
- 15 · 4 s · HG10 · MA1 · W Kopfdrehung — Max von hinten, dreht den Kopf nur halb. UT Max: „Mhm.“ *(Rückansicht als Notlösung → GEMINI)*
- 16 · 4 s · HG15 · TO5 · L — Tonis große Ohren sinken langsam (Warp).
- 17 · 5 s · HG2 · PI1 · L Blinzeln — Pip im Profil, blickt zu Cali hoch. UT Pip: „Cali? Kommt Max heute auch?“
- 18 · 5 s · HG2 · CA2 · L Wind — Cali von vorn, Kapuzenschatten. UT Cali: „Max kommt immer.“ *(Mund im Schatten verdeckt)*
- 19 · 6 s · HG2 · PI1 · L Blinzeln — Pip senkt den Blick auf die Fläschchen. UT Pip: „Früher hat er mir die Tränke getragen.“ UT Cali (Off): „Früher.“
- 20 · 5 s · HG10 · GR1 · L Ohr — Grimm hinter dem runden Holzschild. UT Max (Off): „Grimm fragt nie was. Deshalb mag ich ihn.“ UT Grimm: „Hm.“
- 21 · 5 s · HG10 · SE1 · L Schal — Selin im Schatten, blickt nach links (lila Haut, orange Augen, Schal vor dem Mund). UT Selin: „Cali kommt bestimmt zuerst. Wie immer.“
- 22 · 5 s · HG10 · MA1 + SE1 · L Wind — Max von hinten, Selin vor ihm im Schatten. UT Max: „Soll er ruhig. Der Kleine hat eh schon Angst.“

### Block 03 – Teil B 2 (23–33 mit 27a), ca. 53 s
- 23 · 6 s · HG16 · K Schwenk — Von oben: Im Staub ist ein Baum gezeichnet, zwei Pfeile kommen von rechts. UT Max (Off): „Grimm vorn. Toni über den Hang.“
- 24 · 4 s · HG16 · L — Eine Stockspitze zieht einen dritten Pfeil bis hinter den Baum (die Linie wächst animiert). UT Max (Off): „Und Selin …“ SFX: Trommelschlag, bricht ab.
- 25 · 5 s · HG10 · MA1 + SE1 · L Wind — Max beugt sich von hinten zu Selin und flüstert, zu hören ist nur Wind.
- 26 · 4 s · HG10 · SE1 · W Nicken — Selin nickt, ihre orangen Augen leuchten kurz auf.
- 27 · 5 s · HG10 · MA1 → MA1b · W — Max reißt den Arm nach vorn (Warp des Arms). UT Max: „Donnersippe! Zum Baum!“
- 27a · 2 s · HG24 · K Zoom — Über dem Felskamm zucken Blitze, das Banner knattert.
- 28 · 5 s · Hain HG1 · FE1 · A3 — Fenja springt aus den Farnen auf einen Stein (Sprungbogen mit Smear). UT Fenja: „Sie kommen!“
- 29 · 6 s · HG1 · CA1 + FE1 · L Wind — Über Calis Schulter: Fenja blickt nach rechts. UT Fenja: „Die Donnersippe. Zum Baum.“
- 30 · 5 s · HG2 · CA2 · L Wind — UT Cali: „Dann sind wir zuerst da.“
- 31 · 5 s · HG2 · FE2 · L Ohr — Fenja im Profil, Arme verschränkt. UT Fenja: „Gegen Max? Auf offenem Feld?“
- 32 · 4 s · HG2 · CA1 · W Kopfdrehung — UT Cali: „Gerade gegen Max.“ *(→ GEMINI)*
- 33 · 2 s · HG11 Siedlungsweg · Realität (R) · R Gleiten — Hinter der Hecke fährt ein Rad vorbei, nur der Helm ist sichtbar. *(Realitätslook: Farben entsättigt, kein Anime-Grading)*

### Block 04 – Teil C (34–43), ca. 49 s
- 34 · 5 s · HG1 · BR3 + PI3 · K Gleiten — Brökk mit dem Kessel auf der Schulter und Pip gleiten nach rechts aus dem Bild. UT Brökk: „Abmarsch.“
- 35 · 5 s · HG10 · DS1 · K Gleiten nach links — Alle vier ziehen los: Grimm, Max, Toni, Selin. UT Max (Off): „Vier gegen vier. Gerecht.“
- 36 · 4 s · HG9 · FE3 · A3↺ — Fenja springt durch das hohe Gras voraus.
- 37 · 5 s · HG9 · PI4 · Lauf + Schwenk — Pip rennt hinterher, der Rucksack hüpft. UT Pip: „Wartet auf mich!“
- 38 · 5 s · HG5 · WA1 · K Gleiten — Die Wacht erreicht den Stamm als Erste. UT Cali (Off): „Erster.“
- 39 · 5 s · HG6 · CA6 · S + Zoom — Calis Hand mit einer Beere. UT Cali (Off): „Sieben Beeren. Sieben Treffer.“
- 40 · 5 s · HG6 · BR1 · L — Brökk stellt den Kessel zwischen die Wurzeln. UT Brökk: „Der Kessel bleibt hier. Wer was braucht, fragt.“
- 41 · 6 s · HG6 · CA1 · L Wind — Cali verteilt von hinten die Posten. UT Cali: „Fenja links am Stamm. Brökk am Kessel. Pip hinter die Wurzeln.“
- 42 · 4 s · HG6 · FE2 · L Ohr — Fenja im Profil, grinst. UT Fenja: „Mich trifft sowieso keiner.“
- 43 · 5 s · HG7 · DS1 · K Gleiten — Weit entfernt bleibt die Donnersippe am Wiesenrand stehen, noch zu VIERT. UT Max (Off): „Er war schneller. Natürlich war er schneller.“

### Block 05 – Teil D 1 (44–55a), ca. 60 s
- 44 · 6 s · HG8 · DS1b · K Gleiten nach links — Nur drei kommen über den Graben: Grimm vorn, dahinter Max und Toni.
- 44a · 3 s · HG22 · DS1b — Der Graben ist ein reißender Strom: Grimm stapft durch die Gischt, der Schild teilt das Wasser, Max und Toni warten auf Trittsteinen.
- 44b · 2 s · HG22 · TO1 · W — Toni hüpft von Stein zu Stein, Wasser spritzt.
- 45 · 5 s · HG6 · FE3 · L Ohr — Fenja im Profil, die Ohren zucken. UT Fenja: „Nur drei. Wo ist die Dunkelelfe?“
- 46 · 4 s · HG6 · CA2 · L Wind — UT Cali: „Egal. Erst Max.“
- 47 · 4 s · HG12 · CA4 · B — Calis Pupille zieht sich zusammen. SFX „Ziiing“.
- 48 · 6 s · HG6 · CA3 · A1 — Cali wirft, Zeitlupe im Profil, Handwurf mit lesbarem Ausholen. *(Profil-Warp → GEMINI)*
- 49 · 5 s · HG12 · Beere · K Durchlauf — Leuchtspur über die Wiese.
- 50 · 4 s · HG8 · GR1 · A4 klein — Die Beere prallt am Holzschild ab, Spritzer.
- 50a · 2 s · HG12 · GR1 · W + Speedlines — Grimm rutscht einen Schritt zurück und zieht zwei Furchen.
- 51 · 5 s · HG8 · MA3 · L Blinzeln — Max lugt hinter dem Schild hervor. UT Max: „Ein Wurf, ein Treffer? Von wegen!“
- 52 · 4 s · HG8 · MA3 · L Blinzeln — UT Max (Off): „Guter Wurf, Kleiner. Aber nicht gut genug.“
- 53 · 6 s · HG8 · MA4 · A2 — Max holt mit einem Büschel aus, Zeitlupe von hinten, die Zündschnur glimmt. *(→ GEMINI)*
- 54 · 5 s · HG12 · A5 — Das Büschel rotiert auf die Kamera zu.
- 55 · 5 s · HG5 · A4 groß + Wackeln — Große Explosion am Stamm, Blätterregen (Fiederblätter, keine Ovale).
- 55a · 3 s · HG7 · A25 + K Zoom raus — Von oben: Eine Druckwelle fegt das hohe Gras ringförmig flach.

### Block 06 – Teil D 2 (56–68 mit 59a, 60a, 61a), ca. 64 s
- 56 · 4 s · HG5 · FE1 · A3↺ — Fenja springt unberührt heraus. UT Fenja: „Daneben!“
- 57 · 5 s · HG6 · PI2 · L Tropfen — Pip liegt flach unter seinem Rucksack, seitlich. UT Pip (gedämpft): „Ist es vorbei?“
- 58 · 5 s · HG6 · BR4 · L — Brökk sieht Spritzer auf seiner Schürze. UT Brökk: „Spritzer zählen nicht. Nur Treffer.“ *(Spritzer bleiben ab hier bestehen)*
- 59 · 4 s · HG9 · TO2 · A8 + Schwenk — Toni rennt geduckt am Hang. UT Max (Off): „Toni. Natürlich läuft er allein los.“
- 59a · 3 s · HG23 · A21 — Der Hang wird zur Geröllhalde, Toni surft auf einem Stück Rinde abwärts.
- 60 · 4 s · HG6 · FE3 · W Zeigen — UT Fenja: „Rechts! Der Goblin!“
- 60a · 2 s · HG12 · CA4 · B — Calis Augen folgen Toni.
- 61 · 6 s · HG6 · CA3 · A1↺ + Freeze — Cali dreht sich, wirft, Standbild mit Speedlines.
- 61a · 2 s · HG23 · Beere · K Durchlauf — Die Leuchtspur schneidet durch die rutschenden Steine.
- 62 · 5 s · HG9 · TO3 · A7 + A4↺ — Treffer auf Tonis Brille, er plumpst hin. UT Toni: „Waaah!“
- 63 · 5 s · HG9 · TO4 · L Wind — Toni sitzt mit verschmierter Brille. UT Toni: „Ich bin getroffen …“ *(Toni ist ab hier raus, die Brille bleibt verschmiert)*
- 64 · 5 s · HG6 · PI3 · L — Pip im Profil, blickt über die Wurzeln zu Toni. UT Pip: „Er weint ja.“
- 65 · 5 s · HG6 · BR2 · L Blinzeln — UT Brökk: „Die Tränke sind für die Wacht. Regel.“
- 66 · 4 s · HG6 · PI3 · L — Pip senkt den Blick, die Fläschchen klirren.
- 67 · 5 s · HG8 · GR2 · A9 — Grimm hebt Toni auf die Schulter. UT Grimm: „Ich hab dich.“
- 68 · 5 s · HG8 · MA1 · L Wind — Max von hinten, sieht Toni nach. UT Max (Off): „Drei Fallen hat er gebaut. Ich hab nicht mal hingesehen.“

### Block 07 – Teil E 1 (69–79 mit 75a), ca. 53 s
- 69 · 5 s · HG8 · CA1 vorn, MA5 klein hinten · L Wind — Über Calis Schulter tritt Max ungeschützt vor, die Arme offen. UT Max: „Na los, Kleiner! Wirf!“
- 70 · 4 s · HG8 · MA5 · L Wind — Max ungeschützt, aus der Nähe *(Mund verdeckt oder Max von hinten)*. UT Max (Off): „Wirf schon. Zeig’s mir.“
- 71 · 4 s · – · CA6 · B + Zittern — Calis Hand mit der Beere, Herzschlag.
- 72 · 5 s · Hain · RB1 · S + Schwenk — Rückblende in verwaschenen Farben: Max und Cali von hinten, Max’ Arm um Calis Schulter. UT Cali (Off): „Letzten Sommer hat er mir das Werfen beigebracht.“ *(→ GEMINI)*
- 73 · 4 s · CA4 · B — Zweifel in Calis Augen.
- 74 · 5 s · HG8 · MA4 · A2↺ — Max wirft grinsend. UT Max (Off): „Dann eben nicht.“
- 75 · 4 s · HG6 · A6 + A4↺ — Cali hechtet weg, Explosion.
- 75a · 3 s · HG12 · A6↺ Zeitlupe + Speedlines — Die Druckwelle hebt Cali von den Füßen, er rollt ab und kommt auf einem Knie hoch.
- 76 · 6 s · HG8 · DS2 · K Gleiten — Max und Grimm mit Toni auf der Schulter ziehen nach rechts ab. UT Max: „Das war erst der Anfang!“ *(Max klein oder von hinten)*
- 77 · 5 s · HG7 · DS2 · K Gleiten — Die drei werden in der Ferne kleiner. UT Max (Off): „Er ist noch nicht so weit. Aber bald.“
- 78 · 5 s · HG6 · FE3 + CA5 · L — Fenja neben dem knienden Cali. UT Fenja: „Du hattest ihn. Warum hast du nicht geworfen?“
- 79 · 5 s · HG6 · CA5 → CA1 · W — Cali steht auf und sieht der Donnersippe nach. UT Cali: „… Der Wind war falsch.“

### Block 08 – Teil E 2 und Teil F (80–86), ca. 35 s
- 80 · 4 s · HG6 · BR2 · L Blinzeln — Brökk mustert ihn schweigend.
- 81 · 5 s · HG6 · PI1 · L — Pip sitzt an den Wurzeln und blickt in die Richtung, in die Toni getragen wurde.
- 82 · 5 s · HG10 · TO4 · L Wind — Toni sitzt am Trommelfass, die Brille verschmiert. UT Toni: „Meine Fallen hab ich nicht mal benutzt.“
- 83 · 6 s · HG10 · MA1 · W Kopfdrehung — Max von hinten, wendet sich halb zu Toni. UT Max: „Die brauchen wir noch.“ UT Max (Off): „Sag’s ihm einfach. Gut gemacht.“
- 84 · 5 s · HG5 · WA1 · L Wind — Die Wacht am Stamm, ruhig. UT Cali (Off): „Wir halten den Baum. Heute gehört er uns.“
- 85 · 6 s · HG4 · SE2 · K Schwenk hoch + Blinzeln — Die Kamera steigt in die Krone, dort öffnen sich Selins orange Augen.
- 86 · 4 s · HG12 · SE2 nah · S — Standbild von Selins Augen. Gong. ENDE.

## Endstand (Kontinuität)

- Cali hat 5 Beeren (7 zu Beginn, 2 geworfen).
- Max hat 4 Büschel (6 zu Beginn, 2 geworfen).
- Brökks Kessel: 42, unangetastet.
- Toni ist raus. Die Wacht ist unverletzt, Brökks Schürze hat Spritzer.
- Selin sitzt unentdeckt in der Krone.
