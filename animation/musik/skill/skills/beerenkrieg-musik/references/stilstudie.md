# Stilstudie Filmmusik

Grundlage: veröffentlichte Analysen, Interviews und Rezensionen, nicht eigenes Hören (Claude kann keine Musik hören). Ziel ist Handwerk, das sich nachbauen lässt, keine Melodien.

## Hans Zimmer
- **Ostinato:** fester Rhythmus, die Töne folgen den Akkorden; darunter Liegetöne (Pedal). Streicher-Ostinato plus Taiko in den Batman-Filmen; Musik und Sounddesign verschmelzen.
- **Shepard-Ton** (Dunkirk): scheinbar endlos steigende Spannung; dort drei gleichzeitig auf verschiedenen Zeitskalen.
- **Braam** (Inception): tiefe, langsam anschwellende Blechfläche; abgeleitet aus stark verlangsamten Takten von Piafs „Non, je ne regrette rien“.
- Umsetzung im Studio: `ostinato`, `pedal`, `shepard`, `braam` in `cinematic.js`.

## Joe Hisaishi (Studio Ghibli)
- Minimalismus (Einfluss Reich und Glass): kurze Muster, die sich wiederholen und langsam verändern.
- Dur-Pentatonik und japanische In-Skala; modale Wechsel statt Dominante → Tonika; Dur und Moll übereinander.
- Ein Thema trägt oft den ganzen Film, in vielen Klangfarben.
- Umsetzung: Flöte oder Klavier mit Harfen-Arpeggio, D-Dorisch.

## Hiroyuki Sawano (Attack on Titan)
- „Electronic orchestral rock“: Orchester plus Synth, Gitarre, Gesang.
- Wiederholte Perkussion, Polyrhythmik und Polymetrik, große Crescendi mit plötzlicher Stille; meist Moll.
- Einflüsse: Sakamoto, Hisaishi, Kanno, Zimmer, Elfman.
- Umsetzung: Ostinato und Taiko mit Crescendo (`gainAt`), harter Stopp vor dem Schlag.

## 90er-Fantasy-Anime
- Record of Lodoss War (Mitsuo Hagita, 1990): Klassik mit New Age, Fantasy-Epos.
- Escaflowne (Yoko Kanno, Hajime Mizoguchi): klassisch, in Warschau aufgenommen; Kanno auch bei Lodoss Chronicles (1998).
- Umsetzung: Holzflöte, Harfe, Streicher, Chor; diese Klangfarbe ist die Heimat von Beerenkrieg.

## Kenji Kawai (Ghost in the Shell)
- Taiko auf Wunsch des Regisseurs: militärisches Gefühl.
- Frauenchor singt in altem Japanisch mit Harmonik aus bulgarischer Volksmusik.
- Umsetzung: `taiko`, `choir` auf offenen Quinten.

## Yuki Kajiura
- „Kajiurago“: erfundene Sprache, nach Klang gewählt; modale Skalen, gepaarte hohe Frauenstimmen, Folk-Elemente, treibende Perkussion, Einfluss gregorianischer Gesänge.
- Umsetzung: `choir` mit wechselnden Vokalen, Motiv „Magie“.

## Quellen
- faroutmagazine.co.uk/keeping-score-hans-zimmer-used-science-soundtrack-dunkirk/
- kottke.org/18/05/hans-zimmers-clever-use-of-the-shepard-scale-in-dunkirk
- soundstudiesblog.com/tag/leitmotifs/
- theplaylist.net/?p=92087 · theworld.org/stories/2018/03/24/yet-another-puzzle-inception
- flypaper.soundfly.com/discover/why-joe-hisaishis-music-for-studio-ghibli-tugs-at-our-heartstrings/
- digitalcc.coloradocollege.edu/record/4039/files/Music_Grench_TheJoeHisaishiExperience.pdf
- en.wikipedia.org/wiki/Music_of_Attack_on_Titan · gamerant.com/attack-on-titan-composer · journal.isi.ac.id/index.php/promusika/article/download/4454/2102
- rpgfan.com/music-review/record-of-lodoss-war · yokokanno.fandom.com/wiki/ESCAFLOWNE_ORIGINAL_SOUND_TRACK
- theghostintheshell.jp/en/feature/deepdive-report
- mutualimages-journal.org/index.php/mi/article/download/119/95/452 · canta-per-me.net/yuki-kajiura/interviews/fate-zero-english/
