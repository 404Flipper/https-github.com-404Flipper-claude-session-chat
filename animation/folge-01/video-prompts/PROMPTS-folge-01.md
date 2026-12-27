# Beerenkrieg Folge 1 – Video-Prompts (Gemini Omni / Veo)

Je Einstellung ein Clip. **Anhängen:** das Startbild (falls vorhanden), sonst das Figurenblatt jeder Figur plus die Kulisse. Den Stilblock und die Negativliste vor jeden Prompt setzen (bei den Einstellungen schon eingesetzt). Dauer wie angegeben; Clips länger als 8 s in zwei Clips teilen und den zweiten mit dem letzten Bild des ersten beginnen.

**Qualitätsstandard v2 (für die Abnahme):** kein Standbild länger als 1,5 s · Aktion auf Zweiern · keine Farb- oder Formdrift gegenüber Bild 0 · jede Einstellung gegen das Figurenblatt geprüft · Beerenbüschel ohne Zündschnur · Max nur wie im Auftrag gezeigt (oft von hinten).

## Stilblock (immer voranstellen)

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).
```

## Negativ (falls das Werkzeug ein Feld dafür hat)

```
3D, CGI, photorealistic, morphing, warping faces, extra fingers, extra limbs, changing costume, colour drift, flicker, text, subtitles, watermark, visible fuse on berry bunches, smooth 60 fps interpolation
```

## Figuren (feste Merkmale)

- **Cali** – Blatt `assets/figuren/cali.png`: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback, washed-out colours
- **Max** – Blatt `assets/figuren/max.png`: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback, washed-out colours
- **Fenja** – Blatt `assets/figuren/fenja.jpg`: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; core colours (keep exact, no drift): hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown #65463C, trousers #825846, berries orange #E8682A; flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback, washed-out colours
- **Grimm** – Blatt `assets/figuren/grimm.png`: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim; core colours (keep exact, no drift): fur brown #714C38 (dark #483028), skin #DDB396, tunic #835F48, trousers #56463F, shield wood #77513C with iron rim #6A5C56; flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback, washed-out colours
- **Broekk** – Blatt `assets/figuren/broekk.jpg`: stocky dwarf boy, 9, red hair and beard, mustard-yellow shirt, leather apron, black cauldron full of rowan berries (42); core colours (keep exact, no drift): hair and beard red #AA3E21, skin #F1C4A5, shirt mustard #C78D45, apron leather #775136, trousers #3D322B, cauldron black #3B3A35, berries orange #E8682A; apron clean; mouth closed and identical in every drawing (dub rule: no visible lip movement); cauldron on his left side (image left), exactly 42 berries in it; a row of 8 berries on the stone stays unchanged except the one he nudges
- **Pip** – Blatt `assets/figuren/pip.jpg`: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE; core colours (keep exact, no drift): hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, healing potion orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement); backpack stays on the ground at image left; the bottle in his hands is ORANGE; the coloured bottles in the backpack stay as on the sheet
- **Toni** – Blatt `assets/figuren/toni.jpg`: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; core colours (keep exact, no drift): skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, shorts #826852, patches grey #66665E, boots #826852; goggles clean, blue-green glass; mouth closed and identical in every drawing (dub rule: no visible lip movement); the snare: a bent hazel rod pinned with a loop of cord, stays identical
- **Selin** – Blatt `assets/figuren/selin.jpg`: dark elf girl, 11, lilac skin, white hair, orange-amber eyes, pointed ears, black hoodie with a scarf up to the nose (mouth always hidden); core colours (keep exact, no drift): skin lilac #A898A4, hair white #DED7D3, eyes orange-amber #C89556, hoodie and scarf black #2E3234, trousers #424649, berries orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement)

## Einstellungen

### Einstellung 1 · 6 s

**Anhänge:** `assets/kulissen/alter-baum-totale_00_himmel-huegel.png`, `assets/kulissen/_01_baum_v8.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 1, 6 seconds. Setting: wide shot of the Old Rowan tree on its hill in golden prologue light; slow parallax camera move; match the attached background painting exactly.
Effect Wind in Laub und Gras: leaves and grass lean left; leaves and grass upright; leaves and grass lean right.
```

### Einstellung 2 · 5 s

**Anhänge:** `assets/kulissen/vogelbeerbaum-nah_bueschel_v8.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 2, 5 seconds. Setting: close-up of the crown with rowan berry bunches, golden light; match the attached background painting exactly.
Effect Beerenglanz: glint on berry A; glint fades; no glint; glint on berry B.
```

### Einstellung 3 · 6 s

**Anhänge:** `assets/kulissen/donnerfelsen_00_himmel.png`, `assets/kulissen/_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 3, 6 seconds. Setting: the Donnerfelsen with moving clouds and wind; parallax; match the attached background painting exactly.
Effect Wolken und Wind: clouds drift, grass leans left; grass upright.
```

### Einstellung 4 · 5 s

**Anhänge:** `assets/figuren/cali.png`, `assets/figuren/max.png`, `assets/figuren/fenja.jpg`, `assets/figuren/grimm.png`, `assets/kulissen/alter-baum-totale_01_baum_v8.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 4, 5 seconds. Setting: flashback: the Old Rowan, one army beneath it, washed-out warm colours, wind; match the attached background painting exactly.
Cali (front) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback, washed-out colours. Action: younger cali standing in a row under the tree, one united army, calm, hair and clothes in the wind; then younger cali turns the head 8° to the right toward the neighbour, hair lifts in the wind; then younger cali head turned 15° to the right, smiling with closed mouth, hair moving in the wind — blink: eyes closed.
Max (front) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback, washed-out colours. Action: younger max standing in a row under the tree, one united army, calm, hair and clothes in the wind; then younger max turns the head 8° to the left toward the neighbour, hair lifts in the wind; then younger max head turned 15° to the left, smiling with closed mouth, hair moving in the wind — blink: eyes closed.
Fenja (front) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback, washed-out colours. Action: younger fenja standing in a row under the tree, one united army, calm, hair and clothes in the wind; then younger fenja turns the head 8° to the right toward the neighbour, hair lifts in the wind; then younger fenja head turned 15° to the right, smiling with closed mouth, hair moving in the wind — blink: eyes closed.
Grimm (front) – fixed design: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim; flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback, washed-out colours. Action: younger grimm standing in a row under the tree, one united army, calm, hair and clothes in the wind; then younger grimm turns the head 8° to the left toward the neighbour, hair lifts in the wind; then younger grimm head turned 15° to the left, smiling with closed mouth, hair moving in the wind — blink: eyes closed.
Effect Wind: leaves and grass lean left; leaves and grass upright.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 5 · 5 s

**Anhänge:** `assets/figuren/max.png`, `assets/figuren/cali.png`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 5, 5 seconds. Setting: flashback in the Hain, washed-out warm colours, wind; match the attached background painting exactly.
Max (from behind) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback. Action: younger Max from behind, standing beside younger Cali, shoulders touching, hair in the wind; then younger Max from behind, standing beside younger Cali, shoulders touching, hair in the wind — hair and cloth edges stir slightly in the wind; then younger Max from behind, standing beside younger Cali, shoulders touching, hair in the wind — breathing in: shoulders and chest rise about 2 px, otherwise identical; then younger Max turns his head 10° to the right toward Cali; then younger Max head turned 20° toward Cali, tusk tip visible; then younger Max from behind, head turned 20° toward Cali; then younger Max from behind, head turned 20° toward Cali — breathing in: shoulders and chest rise about 2 px, otherwise identical; then younger Max from behind, head turned 20° toward Cali — hair and cloth edges stir slightly in the wind.
Cali (from behind) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback. Action: younger Cali from behind beside Max, hood edge in the wind; then younger Cali from behind beside Max, hood edge in the wind — hair and cloth edges stir slightly in the wind; then younger Cali from behind beside Max, hood edge in the wind — breathing in: shoulders and chest rise about 2 px, otherwise identical; then younger Cali turns his head 10° to the left toward Max; then younger Cali head turned 20° toward Max, cheek visible; then younger Cali from behind, head turned 20° toward Max; then younger Cali from behind, head turned 20° toward Max — hair and cloth edges stir slightly in the wind; then younger Cali from behind, head turned 20° toward Max — breathing in: shoulders and chest rise about 2 px, otherwise identical.
Effect Wind: grass leans left; grass upright.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 6 · 5 s

*Plan:* 6 · 5 s · Hain HG2 · CA6 · S + Zoom — Calis Hand mit einer Beere. UT Cali: „Dann ist er gegangen. Einfach so.“ *(Hand aus dem Sheet freistellen und vergrößern, das ist eine Notlösung → GEMINI)*

**Anhänge:** `assets/startbilder/e006_cali_000.png`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 6, 5 seconds. Setting: blurred Hain greenery, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; extreme close-up of a hand, slow zoom in; match the attached background painting exactly.
Cali (close-up of his hand) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 7 berries in his berry pouch (a berry in his hand is extra) Skin colour stays exactly as in drawing 0 (rosy), never pale yellow. Background behind the hand: the green rowan grove (dense green trees, as in the previous shots), NEVER a golden meadow; same framing in every drawing.. Action: close-up of Cali's open left hand, palm up, holding one rowan berry between thumb and fingers, grey robe sleeve at the wrist; then Cali's hand, fingers relax 1 px, sleeve edge stirs; then close-up of Cali's open left hand, palm up, holding one rowan berry between thumb and fingers, grey robe sleeve at the wrist — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali's fingers close 10° around the berry; then fingers close further, berry half hidden; then Cali's hand loosely closed around the berry, thumb on top; then Cali's hand loosely closed around the berry, thumb on top — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali's closed hand, slight tremble 1 px.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 7 · 5 s

*Plan:* 7 · 5 s · Donnerfelsen HG10 · MA6 · L Wind — Max im Profil, Blick auf seinen Gürtel. UT Max: „Einer musste ja gehen.“ *(Profil max_ansicht2, Kopf leicht gesenkt durch Warp)*

**Anhänge:** `assets/startbilder/e007_max_000.png`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 7, 5 seconds. Setting: Donnerfelsen, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right, wind; medium shot from the side; match the attached background painting exactly.
Max (profile facing left) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 6 berry bunches on his belt (a bunch in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Max in profile facing left at the rock, head lowered 15°, looking down at his belt with the bunches, mouth hidden by his lowered head and shoulder; then Max in profile facing left at the rock, head lowered 15°, looking down at his belt with the bunches, mouth hidden by his lowered head and shoulder — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max in profile facing left at the rock, head lowered 15°, looking down at his belt with the bunches, mouth hidden by his lowered head and shoulder — blink: eyelids half closed; then Max in profile facing left at the rock, head lowered 15°, looking down at his belt with the bunches, mouth hidden by his lowered head and shoulder — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 8 · 5 s

*Plan:* 8 · 5 s · – · CA4 · S + Zoom — Calis Augen verengen sich. UT Cali: „Jetzt ist er der Feind.“ SFX Herzschlag. *(Augenpartie aus dem Sheet, das Verengen per Warp der Lider, keine Narbe)*

**Anhänge:** `assets/figuren/cali.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 8, 5 seconds. Setting: dark warm gradient behind an extreme close-up; match the attached background painting exactly.
Cali (extreme close-up of the eyes) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 7 berries in his berry pouch (a berry in his hand is extra); NO scar. Action: extreme close-up of Cali's eyes under the hood, eyes open, grey irises, calm; then same, eyes open, breathing in (hood edge up 1 px); then eyes begin to narrow: upper lids lower 15%; then eyes narrower: upper lids lowered 30%, brows draw together; then Cali's eyes narrowed hard under the hood (lids lowered 45%), no scar; then Cali's eyes narrowed hard under the hood (lids lowered 45%), no scar — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali's eyes narrowed hard under the hood (lids lowered 45%), no scar — blink: eyelids half closed; then Cali's eyes narrowed hard under the hood (lids lowered 45%), no scar — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 9 · 4 s

*Plan:* 9 · 4 s · – · MA7 · S + Zoom — Max’ Augen mit oranger Bemalung. UT Max: „Jetzt bin ich der Feind.“ SFX zweiter Herzschlag.

**Anhänge:** `assets/figuren/max.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 9, 4 seconds. Setting: dark warm gradient, extreme close-up; match the attached background painting exactly.
Max (extreme close-up of the eyes) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 6 berry bunches on his belt (a bunch in his hand is extra). Action: extreme close-up of Max's eyes with orange war paint, eyes calm; then same, breathing in (brow up 1 px); then Max's eyes harden: brows lower 10%; then Max's brows lower 20%, pupils narrow; then Max's eyes hard, brows lowered 20%, orange war paint; then Max's eyes hard, brows lowered 20%, orange war paint — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max's eyes hard, brows lowered 20%, orange war paint — blink: eyelids half closed; then Max's eyes hard, brows lowered 20%, orange war paint — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 10 · 4 s

*Plan:* 10 · 4 s · Alter Baum HG3 als Silhouette + HG12 · S — Standbild Baum mit Speedlines (Titel im Schnitt). SFX Orchester-Schlag. *(Titel „Beerenkrieg“ als Titelkarte einblenden)*

**Anhänge:** `assets/kulissen/alter-baum-totale_01_baum_v8.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 10, 4 seconds. Setting: the Old Rowan as a dark silhouette against speed lines (HG12), title card; match the attached background painting exactly.
Effect Speedlines: radial speed lines set A; set B; set C.
```

### Einstellung 11 · 6 s

*Plan:* 11 · 6 s · Hain HG2 · BR1 · L rollende Beere — Brökk kniet am Kessel, Beeren in Reihe. UT Brökk: „Zweiundvierzig Schuss. Alle reif.“

**Anhänge:** `assets/startbilder/e011_broekk_000.png`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 11, 6 seconds. Setting: Hain clearing (Hain der Wacht): ferns, mossy stone, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; medium shot, camera at kneeling height; keep the lower centre free for Brökk, the cauldron and the berry row on a flat stone; match the attached background painting exactly.
Broekk (three-quarter view facing right) – fixed design: stocky dwarf boy, 9, red hair and beard, mustard-yellow shirt, leather apron, black cauldron full of rowan berries (42); core colours (keep exact, no drift): hair and beard red #AA3E21, skin #F1C4A5, shirt mustard #C78D45, apron leather #775136, trousers #3D322B, cauldron black #3B3A35, berries orange #E8682A; apron clean; mouth closed and identical in every drawing (dub rule: no visible lip movement); cauldron on his left side (image left), exactly 42 berries in it; a row of 8 berries on the stone stays unchanged except the one he nudges. Action: Brökk kneeling on his right knee in three-quarter view facing right, both hands resting on the rim of the black cauldron on his left, a row of rowan berries lined up on a flat stone in front of him, head tilted down looking at the row; then Brökk kneeling on his right knee in three-quarter view facing right, both hands resting on the rim of the black cauldron on his left, a row of rowan berries lined up on a flat stone in front of him, head tilted down looking at the row — blink: eyes closed; then Brökk kneeling on his right knee in three-quarter view facing right, both hands resting on the rim of the black cauldron on his left, a row of rowan berries lined up on a flat stone in front of him, head tilted down looking at the row — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Brökk as before, finger touches the last berry, pushes it 1 cm to straighten the row; then Brökk as before, finger lifts off the berry, hand 2 cm above it; then Brökk sitting back onto his heel, hands on the cauldron rim, satisfied, eyes on the berry row; then Brökk sitting back onto his heel, hands on the cauldron rim, satisfied, eyes on the berry row — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Brökk sitting back onto his heel, hands on the cauldron rim, satisfied, eyes on the berry row — blink: eyes closed.
Effect rollende Beere: one rowan berry from the row rolls 1 cm to the right, small glint; berry rolled 2 cm, glint moves; berry rolled 3 cm, stops; berry at rest, no glint.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 12 · 5 s

*Plan:* 12 · 5 s · Donnerfelsen HG10 · MA6 · S + Zoom — Zoom auf Max’ Gürtel mit sechs Büscheln. UT Max: „Sechs Büschel. Mehr gab die Hecke nicht her.“ *(genau 6 Büschel sichtbar)*

**Anhänge:** `assets/figuren/max.png`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 12, 5 seconds. Setting: Donnerfelsen, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; slow zoom on the belt; match the attached background painting exactly.
Max (close-up of the belt) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 6 berry bunches on his belt (a bunch in his hand is extra); exactly six bunches visible. Action: close-up of Max's belt from the front-side: six rowan berry bunches hanging, his hand resting on the buckle; then close-up of Max's belt from the front-side: six rowan berry bunches hanging, his hand resting on the buckle — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max's belt, the six bunches sway 2 px.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 13 · 5 s

*Plan:* 13 · 5 s · Hain HG2 · PI1 · L Glitzern — Pip neben seinem Rucksack, Fläschchen mit orangem Trank. UT Pip: „Heiltränke sind auch fertig!“ *(Trank in Pips Hand von Lila auf Orange umfärben)*

**Anhänge:** `assets/startbilder/e013_pip_000.png`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 13, 5 seconds. Setting: Hain clearing with ferns and a mossy stone, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; medium shot at Pip's eye height; keep the centre free for Pip and his backpack on the ground; match the attached background painting exactly.
Pip (profile facing right) – fixed design: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE; core colours (keep exact, no drift): hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, healing potion orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement); backpack stays on the ground at image left; the bottle in his hands is ORANGE; the coloured bottles in the backpack stay as on the sheet. Action: Pip in profile facing right, standing next to his big leather backpack which sits on the ground at his left (image left), holding up one small bottle of ORANGE potion in both hands at chest height, proud; then Pip in profile facing right, standing next to his big leather backpack which sits on the ground at his left (image left), holding up one small bottle of ORANGE potion in both hands at chest height, proud — blink: eyelids half closed; then Pip in profile facing right, standing next to his big leather backpack which sits on the ground at his left (image left), holding up one small bottle of ORANGE potion in both hands at chest height, proud — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Pip as before, lifts the bottle 3 cm higher toward the light, elbows rise; then Pip as before, bottle tilted back upright, eyes on the bottle; then Pip in profile facing right, bottle of orange potion held at chin height in both hands, looking at it proudly; then Pip in profile facing right, bottle of orange potion held at chin height in both hands, looking at it proudly — blink: eyes closed; then Pip in profile facing right, bottle of orange potion held at chin height in both hands, looking at it proudly — breathing in: shoulders and chest rise about 2 px, otherwise identical.
Effect Glitzern: small four-point sparkle on the orange bottle, upper right; sparkle bigger; sparkle fades; no sparkle; second sparkle on the bottle neck.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 14 · 5 s

*Plan:* 14 · 5 s · HG15 · TO5 · L Kichern — Toni kniet im Profil über einer gebogenen Rute. UT Toni: „Drei Fallen, Chef! Drei Stück!“

**Anhänge:** `assets/startbilder/e014_toni_000.png`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 14, 5 seconds. Setting: foot of the Donnerfelsen with scrub and dry grass, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; medium shot low to the ground; keep the lower centre free for Toni and the snare; match the attached background painting exactly.
Toni (profile facing right) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; core colours (keep exact, no drift): skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, shorts #826852, patches grey #66665E, boots #826852; goggles clean, blue-green glass; mouth closed and identical in every drawing (dub rule: no visible lip movement); the snare: a bent hazel rod pinned with a loop of cord, stays identical. Action: Toni kneeling in profile facing right, both hands holding down a bent springy rod (a snare trap) on the ground, grinning with closed lips — blink: eyelids half closed; then Toni kneeling in profile facing right, both hands holding down a bent springy rod (a snare trap) on the ground, grinning with closed lips; then Toni kneeling in profile facing right, both hands holding down a bent springy rod (a snare trap) on the ground, grinning with closed lips — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Toni holds the rod low, shoulders shake with a giggle (up 2 px), lips closed; then Toni holds the rod low, shoulders up 2 px (giggle), lips closed; then Toni kneeling in profile facing right, holding the bent rod down, big closed-mouth grin, ears perked; then Toni kneeling in profile facing right, holding the bent rod down, big closed-mouth grin, ears perked — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Toni kneeling in profile facing right, holding the bent rod down, big closed-mouth grin, ears perked — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 15 · 4 s

*Plan:* 15 · 4 s · HG10 · MA1 · W Kopfdrehung — Max von hinten, dreht den Kopf nur halb. UT Max: „Mhm.“ *(Rückansicht als Notlösung → GEMINI)*

**Anhänge:** `assets/figuren/max.png`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 15, 4 seconds. Setting: Donnerfelsen, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; medium shot from behind; match the attached background painting exactly.
Max (from behind) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 6 berry bunches on his belt (a bunch in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement) EXACTLY SIX berry bunches hang on his belt in every drawing (count them: 6). Seen from behind.. Action: Max from behind, standing upright, arms at his sides, facing away — quiff and vest edge stir in the wind; then Max from behind, standing upright, arms at his sides, facing away; then Max from behind, standing upright, arms at his sides, facing away — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max turns his head 15° to the right; then Max head 30° right, ear and tusk tip visible; then Max holds the half-turn (mouth not visible); then Max turns his head back 15°.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 16 · 4 s

*Plan:* 16 · 4 s · HG15 · TO5 · L — Tonis große Ohren sinken langsam (Warp).

**Anhänge:** `assets/startbilder/e016_toni_000.png`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 16, 4 seconds. Setting: foot of the Donnerfelsen, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; medium close-up; match the attached background painting exactly.
Toni (profile facing right) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; core colours (keep exact, no drift): skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, shorts #826852, patches grey #66665E, boots #826852; goggles clean, blue-green glass. Action: Toni kneeling in profile facing right, big ears pricked straight up, grin fading; then Toni's ears droop 10° from upright, eyes lowering, lips closed; then Toni's ears droop 35° from upright, eyes lowering, lips closed; then Toni's ears droop 50° from upright, eyes lowering, lips closed; then Toni's ears droop 65° from upright, eyes lowering, lips closed; then Toni with ears drooped 65°, looking down, lips closed; then Toni with ears drooped 65°, looking down, lips closed — blink: eyes closed; then Toni with ears drooped 65°, looking down, lips closed — breathing in: shoulders and chest rise about 2 px, otherwise identical.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 17 · 5 s

*Plan:* 17 · 5 s · HG2 · PI1 · L Blinzeln — Pip im Profil, blickt zu Cali hoch. UT Pip: „Cali? Kommt Max heute auch?“

**Anhänge:** `assets/figuren/pip.jpg`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 17, 5 seconds. Setting: Hain clearing, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; medium close-up; match the attached background painting exactly.
Pip (profile facing right) – fixed design: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE; core colours (keep exact, no drift): hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, healing potion orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Pip in profile facing right, looking up to the right (to Cali off-screen), mouth hidden behind the bottle he holds at his chin; then Pip in profile facing right, looking up to the right (to Cali off-screen), mouth hidden behind the bottle he holds at his chin — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Pip in profile facing right, looking up to the right (to Cali off-screen), mouth hidden behind the bottle he holds at his chin — blink: eyelids half closed; then Pip in profile facing right, looking up to the right (to Cali off-screen), mouth hidden behind the bottle he holds at his chin — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 18 · 5 s

*Plan:* 18 · 5 s · HG2 · CA2 · L Wind — Cali von vorn, Kapuzenschatten. UT Cali: „Max kommt immer.“ *(Mund im Schatten verdeckt)*

**Anhänge:** `assets/figuren/cali.png`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 18, 5 seconds. Setting: Hain clearing, medium close-up, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Cali (front, hood shadow over the lower face) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 7 berries in his berry pouch (a berry in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined; then Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined — blink: eyelids half closed; then Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 19 · 6 s

*Plan:* 19 · 6 s · HG2 · PI1 · L Blinzeln — Pip senkt den Blick auf die Fläschchen. UT Pip: „Früher hat er mir die Tränke getragen.“ UT Cali (Off): „Früher.“

**Anhänge:** `assets/figuren/pip.jpg`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 19, 6 seconds. Setting: Hain clearing, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; medium close-up; match the attached background painting exactly.
Pip (profile facing right) – fixed design: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE; core colours (keep exact, no drift): hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, healing potion orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Pip in profile facing right, holding an orange bottle, looking at it; then Pip in profile facing right, holding an orange bottle, looking at it — blink: eyelids half closed; then Pip in profile facing right, holding an orange bottle, looking at it — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Pip lowers his gaze and head 10° toward the bottles in his backpack, mouth hidden; then Pip lowers his gaze and head 30° toward the bottles in his backpack, mouth hidden; then Pip head lowered 30°, sad, looking at the bottles, mouth hidden; then Pip head lowered 30°, sad, looking at the bottles, mouth hidden — blink: eyelids half closed; then Pip head lowered 30°, sad, looking at the bottles, mouth hidden — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 20 · 5 s

*Plan:* 20 · 5 s · HG10 · GR1 · L Ohr — Grimm hinter dem runden Holzschild. UT Max (Off): „Grimm fragt nie was. Deshalb mag ich ihn.“ UT Grimm: „Hm.“

**Anhänge:** `assets/figuren/grimm.png`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 20, 5 seconds. Setting: Donnerfelsen, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; medium shot; match the attached background painting exactly.
Grimm (front, behind the shield) – fixed design: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim; core colours (keep exact, no drift): fur brown #714C38 (dark #483028), skin #DDB396, tunic #835F48, trousers #56463F, shield wood #77513C with iron rim #6A5C56; mouth closed and identical in every drawing (dub rule: no visible lip movement); mouth hidden by the shield. Action: Grimm behind his big round wooden shield, only eyes, bear ears and top of head visible above the rim; then Grimm behind his big round wooden shield, only eyes, bear ears and top of head visible above the rim — blink: eyelids half closed; then Grimm behind his big round wooden shield, only eyes, bear ears and top of head visible above the rim — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Grimm's left bear ear twitches; then Grimm's ear back upright; then Grimm behind the shield, eyes calm; then Grimm behind the shield, eyes calm — blink: eyelids half closed; then Grimm behind the shield, eyes calm — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 21 · 5 s

*Plan:* 21 · 5 s · HG10 · SE1 · L Schal — Selin im Schatten, blickt nach links (lila Haut, orange Augen, Schal vor dem Mund). UT Selin: „Cali kommt bestimmt zuerst. Wie immer.“

**Anhänge:** `assets/figuren/selin.jpg`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 21, 5 seconds. Setting: shadowed side of the Donnerfelsen, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Selin (three-quarter facing left) – fixed design: dark elf girl, 11, lilac skin, white hair, orange-amber eyes, pointed ears, black hoodie with a scarf up to the nose (mouth always hidden); core colours (keep exact, no drift): skin lilac #A898A4, hair white #DED7D3, eyes orange-amber #C89556, hoodie and scarf black #2E3234, trousers #424649, berries orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Selin in deep shadow, three-quarter view facing left, scarf up to the nose, orange eyes, arms crossed; then Selin in deep shadow, three-quarter view facing left, scarf up to the nose, orange eyes, arms crossed — blink: eyelids half closed; then Selin in deep shadow, three-quarter view facing left, scarf up to the nose, orange eyes, arms crossed — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Selin's eyes slide further left; then Selin's scarf end lifts in the wind; then Selin looking left, scarf end lifted; then Selin looking left, scarf end lifted — blink: eyelids half closed; then Selin looking left, scarf end lifted — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 22 · 5 s

*Plan:* 22 · 5 s · HG10 · MA1 + SE1 · L Wind — Max von hinten, Selin vor ihm im Schatten. UT Max: „Soll er ruhig. Der Kleine hat eh schon Angst.“

**Anhänge:** `assets/figuren/max.png`, `assets/figuren/selin.jpg`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 22, 5 seconds. Setting: shadowed side of the Donnerfelsen, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; Max from behind left, Selin in shadow right; match the attached background painting exactly.
Max (from behind) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 6 berry bunches on his belt (a bunch in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement) EXACTLY SIX berry bunches hang on his belt in every drawing (count them: 6).. Action: Max from behind, standing upright, arms at his sides, facing away; then Max from behind, standing upright, arms at his sides, facing away — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max from behind, standing upright, arms at his sides, facing away — quiff and vest edge stir in the wind.
Selin (three-quarter facing left) – fixed design: dark elf girl, 11, lilac skin, white hair, orange-amber eyes, pointed ears, black hoodie with a scarf up to the nose (mouth always hidden); core colours (keep exact, no drift): skin lilac #A898A4, hair white #DED7D3, eyes orange-amber #C89556, hoodie and scarf black #2E3234, trousers #424649, berries orange #E8682A Blinking changes ONLY the eyelids; figure brightness and white hair stay identical to drawing 0.. Action: Selin in deep shadow, three-quarter view facing left, scarf up to the nose, orange eyes, arms crossed; then Selin in deep shadow, three-quarter view facing left, scarf up to the nose, orange eyes, arms crossed — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Selin in deep shadow, three-quarter view facing left, scarf up to the nose, orange eyes, arms crossed — blink: eyelids half closed; then Selin in deep shadow, three-quarter view facing left, scarf up to the nose, orange eyes, arms crossed — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 23 · 6 s

*Plan:* 23 · 6 s · HG16 · K Schwenk — Von oben: Im Staub ist ein Baum gezeichnet, zwei Pfeile kommen von rechts. UT Max (Off): „Grimm vorn. Toni über den Hang.“

**Anhänge:** keine (prozeduraler Hintergrund)

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 23, 6 seconds. Setting: top-down view of dusty ground: a tree drawn in the dust, two arrows from the right; slow pan; match the attached background painting exactly.
Effect Staub: fine dust drifts; dust drifts further.
```

### Einstellung 24 · 4 s

*Plan:* 24 · 4 s · HG16 · L — Eine Stockspitze zieht einen dritten Pfeil bis hinter den Baum (die Linie wächst animiert). UT Max (Off): „Und Selin …“ SFX: Trommelschlag, bricht ab.

**Anhänge:** keine (prozeduraler Hintergrund)

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 24, 4 seconds. Setting: top-down dusty ground with the tree drawing and two arrows; match the attached background painting exactly.
Effect Stock und Linie: stick tip touches the ground at the right; a stick tip draws the third arrow in the dust, line grown to 10% (from the right to behind the tree); a stick tip draws the third arrow in the dust, line grown to 25% (from the right to behind the tree); a stick tip draws the third arrow in the dust, line grown to 40% (from the right to behind the tree); a stick tip draws the third arrow in the dust, line grown to 55% (from the right to behind the tree); a stick tip draws the third arrow in the dust, line grown to 70% (from the right to behind the tree); a stick tip draws the third arrow in the dust, line grown to 85% (from the right to behind the tree); a stick tip draws the third arrow in the dust, line grown to 100% (from the right to behind the tree); stick lifts off, line complete.
```

### Einstellung 25 · 5 s

*Plan:* 25 · 5 s · HG10 · MA1 + SE1 · L Wind — Max beugt sich von hinten zu Selin und flüstert, zu hören ist nur Wind.

**Anhänge:** `assets/startbilder/e025_max_000.png`, `assets/startbilder/e025_selin_000.png`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 25, 5 seconds. Setting: Donnerfelsen in shadow, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right, wind; two-shot; match the attached background painting exactly.
Max (from behind) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 6 berry bunches on his belt (a bunch in his hand is extra). Action: Max from behind standing next to Selin, upright; then Max leans 10° toward Selin (to the right), shoulders drop; then Max leans 30°, head beside Selin's ear, hand raised to shield his mouth; then Max leaning 30° to Selin's ear, hand shielding his mouth (whispering, mouth not visible); then Max leaning, quiff stirs; then Max straightens to 15° lean; then Max upright again from behind; then Max upright again from behind — breathing in: shoulders and chest rise about 2 px, otherwise identical.
Selin (profile facing left) – fixed design: dark elf girl, 11, lilac skin, white hair, orange-amber eyes, pointed ears, black hoodie with a scarf up to the nose (mouth always hidden); core colours (keep exact, no drift): skin lilac #A898A4, hair white #DED7D3, eyes orange-amber #C89556, hoodie and scarf black #2E3234, trousers #424649, berries orange #E8682A. Action: Selin in profile facing left, listening, scarf to the nose, eyes to the side; then Selin in profile facing left, listening, scarf to the nose, eyes to the side — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Selin in profile facing left, listening, scarf to the nose, eyes to the side — blink: eyelids half closed; then Selin in profile facing left, listening, scarf to the nose, eyes to the side — blink: eyes closed.
Effect Wind: grass blades bend left; grass blades straighten.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 26 · 4 s

*Plan:* 26 · 4 s · HG10 · SE1 · W Nicken — Selin nickt, ihre orangen Augen leuchten kurz auf.

**Anhänge:** `assets/figuren/selin.jpg`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 26, 4 seconds. Setting: shadowed rock, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Selin (three-quarter facing left) – fixed design: dark elf girl, 11, lilac skin, white hair, orange-amber eyes, pointed ears, black hoodie with a scarf up to the nose (mouth always hidden); core colours (keep exact, no drift): skin lilac #A898A4, hair white #DED7D3, eyes orange-amber #C89556, hoodie and scarf black #2E3234, trousers #424649, berries orange #E8682A. Action: Selin three-quarter facing left, scarf to the nose, eyes calm; then Selin head down 20°; then Selin head back up 10°; then Selin's orange eyes flare with light; then Selin's eyes glow brightest; then Selin three-quarter facing left, eyes normal orange; then Selin three-quarter facing left, eyes normal orange — blink: eyelids half closed; then Selin three-quarter facing left, eyes normal orange — breathing in: shoulders and chest rise about 2 px, otherwise identical.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 27 · 5 s

*Plan:* 27 · 5 s · HG10 · MA1 → MA1b · W — Max reißt den Arm nach vorn (Warp des Arms). UT Max: „Donnersippe! Zum Baum!“

**Anhänge:** `assets/figuren/max.png`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 27, 5 seconds. Setting: top of the Donnerfelsen, the meadow and the tree to the left, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Max (three-quarter from the front, facing left) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 6 berry bunches on his belt (a bunch in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Max on the rock edge in three-quarter view from the front, facing left toward the meadow, arms at his sides, mouth closed — blink: eyelids half closed; then Max on the rock edge in three-quarter view from the front, facing left toward the meadow, arms at his sides, mouth closed; then Max antic: pulls his right arm back and down, shoulders twist away, mouth closed; then Max throws the arm forward: arm at 45° up-forward, body leaning in; his raised arm and shoulder hide his mouth; then Max arm straight forward pointing left at the tree on the horizon, shoulder hides his mouth; then Max settle: arm pointing forward, steady, shoulder hides his mouth; then Max in three-quarter view pointing left with his right arm toward the tree, raised shoulder hides his mouth — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max in three-quarter view pointing left with his right arm toward the tree, raised shoulder hides his mouth — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 27a · 2 s

*Plan:* 27a · 2 s · HG24 · K Zoom — Über dem Felskamm zucken Blitze, das Banner knattert.

**Anhänge:** `assets/kulissen/donnerfelsen_00_himmel.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 27a, 2 seconds. Setting: the Donnerfelsen ridge in a storm sky, a banner on a pole; match the attached background painting exactly.
Effect Blitze und Banner: lightning bolt A flashes over the ridge, banner snaps right; bolt A fades, banner swings left; dark, banner right; lightning bolt B; bolt B fades, banner left; lightning bolt C; bolt C fades; dark.
```

### Einstellung 28 · 5 s

*Plan:* 28 · 5 s · Hain HG1 · FE1 · A3 — Fenja springt aus den Farnen auf einen Stein (Sprungbogen mit Smear). UT Fenja: „Sie kommen!“

**Anhänge:** `assets/figuren/fenja.jpg`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 28, 5 seconds. Setting: Hain clearing with tall ferns on the left and a flat grey stone right of centre, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; wide medium shot; keep the arc from the ferns to the stone free; match the attached background painting exactly.
Fenja (profile facing right) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; core colours (keep exact, no drift): hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown #65463C, trousers #825846, berries orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement); berry pouch on her hip Shirt stays light green, hair red, tail tip white in every drawing; no turquoise anywhere.. Action: Fenja crouching hidden in tall ferns, only ears, eyes and top of head visible, ears pricked, looking right — blink: eyelids half closed; then Fenja crouching hidden in tall ferns, only ears, eyes and top of head visible, ears pricked, looking right; then Fenja antic: lowest crouch, knees fully bent, arms back; then Fenja smear: elongated body in a stretched arc up-right, tail streaming, speed lines; then Fenja landing: both feet on the stone, knees deeply bent, one hand touches the stone; then Fenja settle: standing on the stone, slight overshoot upright, tail swings up; then Fenja standing on the stone in profile facing right, hand cupped in front of her mouth (mouth hidden), ears pricked — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Fenja standing on the stone in profile facing right, hand cupped in front of her mouth (mouth hidden), ears pricked — blink: eyes closed.
Effect Farnwedel: fern fronds at rest; fronds flung apart where she burst out; fronds swinging back; fronds overshoot; fronds settle; fronds at rest.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 29 · 6 s

*Plan:* 29 · 6 s · HG1 · CA1 + FE1 · L Wind — Über Calis Schulter: Fenja blickt nach rechts. UT Fenja: „Die Donnersippe. Zum Baum.“

**Anhänge:** `assets/figuren/cali.png`, `assets/figuren/fenja.jpg`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 29, 6 seconds. Setting: Hain clearing toward the open meadow on the right, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; over-the-shoulder framing: left third for Cali's hood, Fenja mid-ground right; match the attached background painting exactly.
Cali (from behind-left, over the shoulder) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 7 berries in his berry pouch (a berry in his hand is extra). Action: Cali seen over the shoulder from behind-left in the foreground left: hooded head and left shoulder; then Cali seen over the shoulder from behind-left in the foreground left: hooded head and left shoulder — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali seen over the shoulder from behind-left in the foreground left: hooded head and left shoulder — hood edge and robe fold lift 2 px in the wind.
Fenja (three-quarter to profile facing right) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; core colours (keep exact, no drift): hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown #65463C, trousers #825846, berries orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Fenja in the mid-ground right, standing in three-quarter view, looking to the right off-screen, arm relaxed; then Fenja in the mid-ground right, standing in three-quarter view, looking to the right off-screen, arm relaxed — blink: eyes closed; then Fenja in the mid-ground right, standing in three-quarter view, looking to the right off-screen, arm relaxed — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Fenja head turned fully right in profile, ears pricked, eyes narrowed; then Fenja lifts her right arm and points right, elbow bent ~120°, mouth hidden behind her raised shoulder; then Fenja in profile facing right, pointing right with a straight arm, mouth hidden behind her shoulder; then Fenja in profile facing right, pointing right with a straight arm, mouth hidden behind her shoulder — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Fenja in profile facing right, pointing right with a straight arm, mouth hidden behind her shoulder — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 30 · 5 s

*Plan:* 30 · 5 s · HG2 · CA2 · L Wind — UT Cali: „Dann sind wir zuerst da.“

**Anhänge:** `assets/figuren/cali.png`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 30, 5 seconds. Setting: Hain clearing, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Cali (front, hood shadow over the lower face) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 7 berries in his berry pouch (a berry in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined; then Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined — blink: eyelids half closed; then Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 31 · 5 s

*Plan:* 31 · 5 s · HG2 · FE2 · L Ohr — Fenja im Profil, Arme verschränkt. UT Fenja: „Gegen Max? Auf offenem Feld?“

**Anhänge:** `assets/figuren/fenja.jpg`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 31, 5 seconds. Setting: Hain clearing, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Fenja (profile facing left) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; core colours (keep exact, no drift): hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown #65463C, trousers #825846, berries orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Fenja in profile facing left, arms crossed, mouth hidden behind her raised shoulder; then Fenja in profile facing left, arms crossed, mouth hidden behind her raised shoulder — blink: eyelids half closed; then Fenja in profile facing left, arms crossed, mouth hidden behind her raised shoulder — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Fenja's right ear twitches; then ear back; then Fenja in profile, arms crossed, sceptical; then Fenja in profile, arms crossed, sceptical — blink: eyelids half closed; then Fenja in profile, arms crossed, sceptical — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 32 · 4 s

*Plan:* 32 · 4 s · HG2 · CA1 · W Kopfdrehung — UT Cali: „Gerade gegen Max.“ *(→ GEMINI)*

**Anhänge:** `assets/figuren/cali.png`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 32, 4 seconds. Setting: Hain clearing, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; medium close-up from behind; match the attached background painting exactly.
Cali (from behind-left, half-turning right) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 7 berries in his berry pouch (a berry in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement) Hood is UP over the cap in every drawing, the cap visible under the hood; never hood down on the shoulders.. Action: Cali from behind, hood edge stirs; then Cali from behind-left, hooded, looking ahead; then Cali turns his head 15° to the right; then Cali head 30° right, hood edge shows his cheek; then Cali head 45° right, cheek and nose tip visible, mouth in hood shadow; then Cali head turned 45° right, mouth hidden in the hood shadow, determined; then Cali head turned 45° right, mouth hidden in the hood shadow, determined — blink: eyes closed; then Cali head turned 45° right, mouth hidden in the hood shadow, determined — breathing in: shoulders and chest rise about 2 px, otherwise identical.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 33 · 2 s

*Plan:* 33 · 2 s · HG11 Siedlungsweg · Realität (R) · R Gleiten — Hinter der Hecke fährt ein Rad vorbei, nur der Helm ist sichtbar. *(Realitätslook: Farben entsättigt, kein Anime-Grading)*

**Anhänge:** `assets/kulissen/siedlung-hecke_00_hinten.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 33, 2 seconds. Setting: present-day housing estate behind a long hedge, desaturated reality look; match the attached background painting exactly.
Effect Radfahrer-Helm: a bicycle helmet (realistic, desaturated) seen above the hedge line, moving right.
```

### Einstellung 34 · 5 s

*Plan:* 34 · 5 s · HG1 · BR3 + PI3 · K Gleiten — Brökk mit dem Kessel auf der Schulter und Pip gleiten nach rechts aus dem Bild. UT Brökk: „Abmarsch.“

**Anhänge:** `assets/figuren/broekk.jpg`, `assets/figuren/pip.jpg`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 34, 5 seconds. Setting: Hain clearing, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; both walk out of frame to the right, feet planted; match the attached background painting exactly.
Broekk (profile facing right, walking) – fixed design: stocky dwarf boy, 9, red hair and beard, mustard-yellow shirt, leather apron, black cauldron full of rowan berries (42); core colours (keep exact, no drift): hair and beard red #AA3E21, skin #F1C4A5, shirt mustard #C78D45, apron leather #775136, trousers #3D322B, cauldron black #3B3A35, berries orange #E8682A; apron clean; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Brökk with the black cauldron on his right shoulder, holding it with both hands walking to the right, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Brökk with the black cauldron on his right shoulder, holding it with both hands walking to the right, passing: left leg swings past the standing right leg, body rising ; then Brökk with the black cauldron on his right shoulder, holding it with both hands walking to the right, contact: left heel touches ground in front, right leg straight behind, arms opposite ; then Brökk with the black cauldron on his right shoulder, holding it with both hands walking to the right, down: weight on left leg, knee bent ~20°, body lowest ; then Brökk with the black cauldron on his right shoulder, holding it with both hands walking to the right, up: on the ball of the left foot, right leg reaching forward, body highest .
Pip (profile facing right, walking) – fixed design: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE; core colours (keep exact, no drift): hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, healing potion orange #E8682A. Action: Pip with his big backpack walking to the right, contact: right heel touches ground in front, left leg straight behind, arms opposite (backpack bounces with each step); then Pip with his big backpack walking to the right, passing: left leg swings past the standing right leg, body rising (backpack bounces with each step); then Pip with his big backpack walking to the right, contact: left heel touches ground in front, right leg straight behind, arms opposite (backpack bounces with each step); then Pip with his big backpack walking to the right, down: weight on left leg, knee bent ~20°, body lowest (backpack bounces with each step); then Pip with his big backpack walking to the right, up: on the ball of the left foot, right leg reaching forward, body highest (backpack bounces with each step).
Keep every character exactly as on the attached model sheet.
```

### Einstellung 35 · 5 s

*Plan:* 35 · 5 s · HG10 · DS1 · K Gleiten nach links — Alle vier ziehen los: Grimm, Max, Toni, Selin. UT Max (Off): „Vier gegen vier. Gerecht.“

**Anhänge:** `assets/figuren/grimm.png`, `assets/figuren/max.png`, `assets/figuren/toni.jpg`, `assets/figuren/selin.jpg`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 35, 5 seconds. Setting: foot of the Donnerfelsen, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; the four set off to the left; match the attached background painting exactly.
Grimm (profile facing left, walking) – fixed design: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim. Action: Grimm walking to the left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Grimm walking to the left, passing: left leg swings past the standing right leg, body rising ; then Grimm walking to the left, down: weight on left leg, knee bent ~20°, body lowest ; then Grimm walking to the left, up: on the ball of the left foot, right leg reaching forward, body highest .
Max (from behind-left, walking) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); exactly 6 berry bunches on his belt (a bunch in his hand is extra). Action: Max walking to the left, seen from behind-left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Max walking to the left, seen from behind-left, passing: left leg swings past the standing right leg, body rising ; then Max walking to the left, seen from behind-left, down: weight on left leg, knee bent ~20°, body lowest ; then Max walking to the left, seen from behind-left, up: on the ball of the left foot, right leg reaching forward, body highest .
Toni (profile facing left, walking) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; goggles clean, blue-green glass. Action: Toni walking to the left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Toni walking to the left, passing: left leg swings past the standing right leg, body rising ; then Toni walking to the left, down: weight on left leg, knee bent ~20°, body lowest ; then Toni walking to the left, up: on the ball of the left foot, right leg reaching forward, body highest .
Selin (profile facing left, walking) – fixed design: dark elf girl, 11, lilac skin, white hair, orange-amber eyes, pointed ears, black hoodie with a scarf up to the nose (mouth always hidden). Action: Selin walking to the left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Selin walking to the left, passing: left leg swings past the standing right leg, body rising ; then Selin walking to the left, down: weight on left leg, knee bent ~20°, body lowest ; then Selin walking to the left, up: on the ball of the left foot, right leg reaching forward, body highest .
Keep every character exactly as on the attached model sheet.
```

### Einstellung 36 · 4 s

*Plan:* 36 · 4 s · HG9 · FE3 · A3↺ — Fenja springt durch das hohe Gras voraus.

**Anhänge:** `assets/figuren/fenja.jpg`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 36, 4 seconds. Setting: tall grass of the no-man's-land, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; pan right following Fenja; match the attached background painting exactly.
Fenja (profile facing right, leaping) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; core colours (keep exact, no drift): hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown #65463C, trousers #825846, berries orange #E8682A. Action: Fenja antic in tall grass, crouched, facing right; then Fenja leaps out of the grass up-right; then Fenja apex above the grass tips, tail streaming; then Fenja descends into the grass; then Fenja crouched in the grass, ready for the next leap; then Fenja crouched in the grass, ready for the next leap — blink: eyelids half closed; then Fenja crouched in the grass, ready for the next leap — blink: eyes closed; then Fenja crouched in the grass, ready for the next leap — breathing in: shoulders and chest rise about 2 px, otherwise identical.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 37 · 5 s

*Plan:* 37 · 5 s · HG9 · PI4 · Lauf + Schwenk — Pip rennt hinterher, der Rucksack hüpft. UT Pip: „Wartet auf mich!“

**Anhänge:** `assets/figuren/pip.jpg`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 37, 5 seconds. Setting: tall grass, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; pan following Pip; match the attached background painting exactly.
Pip (profile facing right, running) – fixed design: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE; core colours (keep exact, no drift): hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, healing potion orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement); mouth hidden behind his raised arm when calling. Action: Pip running to the right, contact: right foot strikes ground ahead, body leaning forward ~15°, left arm forward (backpack bounces up on the down beat, bottles clink); then Pip running to the right, down: right knee bent ~35°, body lowest (backpack bounces up on the down beat, bottles clink); then Pip running to the right, push-off: right leg extends behind, left knee drives forward and up (backpack bounces up on the down beat, bottles clink); then Pip running to the right, flight: both feet off the ground, left leg reaching forward (backpack bounces up on the down beat, bottles clink); then Pip running to the right, contact: left foot strikes ground ahead, right arm forward (backpack bounces up on the down beat, bottles clink); then Pip running to the right, down: left knee bent ~35°, body lowest (backpack bounces up on the down beat, bottles clink); then Pip running to the right, push-off: left leg extends behind, right knee drives forward and up (backpack bounces up on the down beat, bottles clink); then Pip running to the right, flight: both feet off the ground, right leg reaching forward (backpack bounces up on the down beat, bottles clink).
Keep every character exactly as on the attached model sheet.
```

### Einstellung 38 · 5 s

*Plan:* 38 · 5 s · HG5 · WA1 · K Gleiten — Die Wacht erreicht den Stamm als Erste. UT Cali (Off): „Erster.“

**Anhänge:** `assets/figuren/cali.png`, `assets/figuren/fenja.jpg`, `assets/figuren/broekk.jpg`, `assets/figuren/pip.jpg`, `assets/kulissen/alter-baum-totale_01_baum_v8.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 38, 5 seconds. Setting: the Old Rowan trunk, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; the Wacht arrives from the left; match the attached background painting exactly.
Cali (profile facing right, walking) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; exactly 7 berries in his berry pouch (a berry in his hand is extra). Action: Cali walking to the right, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Cali walking to the right, passing: left leg swings past the standing right leg, body rising ; then Cali walking to the right, down: weight on left leg, knee bent ~20°, body lowest ; then Cali walking to the right, up: on the ball of the left foot, right leg reaching forward, body highest .
Fenja (profile facing right, walking) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch. Action: Fenja walking to the right, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Fenja walking to the right, passing: left leg swings past the standing right leg, body rising ; then Fenja walking to the right, down: weight on left leg, knee bent ~20°, body lowest ; then Fenja walking to the right, up: on the ball of the left foot, right leg reaching forward, body highest .
Broekk (profile facing right, walking) – fixed design: stocky dwarf boy, 9, red hair and beard, mustard-yellow shirt, leather apron, black cauldron full of rowan berries (42); apron clean. Action: Broekk walking to the right, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Broekk walking to the right, passing: left leg swings past the standing right leg, body rising ; then Broekk walking to the right, down: weight on left leg, knee bent ~20°, body lowest ; then Broekk walking to the right, up: on the ball of the left foot, right leg reaching forward, body highest .
Pip (profile facing right, walking) – fixed design: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE. Action: Pip walking to the right, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Pip walking to the right, passing: left leg swings past the standing right leg, body rising ; then Pip walking to the right, down: weight on left leg, knee bent ~20°, body lowest ; then Pip walking to the right, up: on the ball of the left foot, right leg reaching forward, body highest .
Keep every character exactly as on the attached model sheet.
```

### Einstellung 39 · 5 s

*Plan:* 39 · 5 s · HG6 · CA6 · S + Zoom — Calis Hand mit einer Beere. UT Cali (Off): „Sieben Beeren. Sieben Treffer.“

**Anhänge:** `assets/figuren/cali.png`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 39, 5 seconds. Setting: roots of the Old Rowan, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; slow zoom; match the attached background painting exactly.
Cali (close-up of his hand) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 7 berries in his berry pouch (a berry in his hand is extra). Action: close-up of Cali's open hand with one rowan berry, the berry pouch at his hip behind it shows more berries; then close-up of Cali's open hand with one rowan berry, the berry pouch at his hip behind it shows more berries — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali's hand, fingers relax 1 px.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 40 · 5 s

*Plan:* 40 · 5 s · HG6 · BR1 · L — Brökk stellt den Kessel zwischen die Wurzeln. UT Brökk: „Der Kessel bleibt hier. Wer was braucht, fragt.“

**Anhänge:** `assets/figuren/broekk.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 40, 5 seconds. Setting: roots of the Old Rowan, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Broekk (three-quarter facing left) – fixed design: stocky dwarf boy, 9, red hair and beard, mustard-yellow shirt, leather apron, black cauldron full of rowan berries (42); core colours (keep exact, no drift): hair and beard red #AA3E21, skin #F1C4A5, shirt mustard #C78D45, apron leather #775136, trousers #3D322B, cauldron black #3B3A35, berries orange #E8682A; apron clean; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Brökk standing with the cauldron on his shoulder at the roots, three-quarter facing left; then Brökk lifts the cauldron off his shoulder, elbows bent; then Brökk bends his knees, cauldron lowering; then cauldron touches the ground between the roots; then Brökk upright, hands on hips; then Brökk standing beside the cauldron between the roots, hands on hips, mouth hidden by his beard; then Brökk standing beside the cauldron between the roots, hands on hips, mouth hidden by his beard — blink: eyelids half closed; then Brökk standing beside the cauldron between the roots, hands on hips, mouth hidden by his beard — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 41 · 6 s

*Plan:* 41 · 6 s · HG6 · CA1 · L Wind — Cali verteilt von hinten die Posten. UT Cali: „Fenja links am Stamm. Brökk am Kessel. Pip hinter die Wurzeln.“

**Anhänge:** `assets/figuren/cali.png`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 41, 6 seconds. Setting: roots and trunk of the Old Rowan, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; Cali from behind in the foreground, the others small in the background; match the attached background painting exactly.
Cali (from behind) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 7 berries in his berry pouch (a berry in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Cali from behind, robe edge stirs; then Cali from behind at the trunk, facing the group, arms at his sides — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali pointing left, arm straight; then Cali points to the centre-right (the cauldron) with his right arm; then Cali pointing centre-right, arm straight; then Cali points down-right (behind the roots); then Cali from behind, arms at his sides again; then Cali from behind, robe stirs.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 42 · 4 s

*Plan:* 42 · 4 s · HG6 · FE2 · L Ohr — Fenja im Profil, grinst. UT Fenja: „Mich trifft sowieso keiner.“

**Anhänge:** `assets/figuren/fenja.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 42, 4 seconds. Setting: roots of the Old Rowan, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Fenja (profile facing right) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; core colours (keep exact, no drift): hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown #65463C, trousers #825846, berries orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Fenja in profile facing right, closed-mouth grin, ears pricked, hand on hip; then Fenja in profile facing right, closed-mouth grin, ears pricked, hand on hip — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Fenja in profile facing right, closed-mouth grin, ears pricked, hand on hip — blink: eyelids half closed; then Fenja in profile facing right, closed-mouth grin, ears pricked, hand on hip — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 43 · 5 s

*Plan:* 43 · 5 s · HG7 · DS1 · K Gleiten — Weit entfernt bleibt die Donnersippe am Wiesenrand stehen, noch zu VIERT. UT Max (Off): „Er war schneller. Natürlich war er schneller.“

**Anhänge:** `assets/figuren/grimm.png`, `assets/figuren/max.png`, `assets/figuren/toni.jpg`, `assets/figuren/selin.jpg`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 43, 5 seconds. Setting: high wide shot of the meadow, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; the four (still FOUR) stop at the meadow edge; match the attached background painting exactly.
Grimm (small in the distance) – fixed design: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim. Action: Grimm walking to the left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Grimm walking to the left, contact: left heel touches ground in front, right leg straight behind, arms opposite ; then Grimm, small, stops: feet together; then Grimm, small in the distance, standing at the meadow edge — blink: eyes closed.
Max (small in the distance) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); exactly 6 berry bunches on his belt (a bunch in his hand is extra). Action: Max walking to the left, seen from behind-left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Max walking to the left, seen from behind-left, contact: left heel touches ground in front, right leg straight behind, arms opposite ; then Max, small, stops: feet together; then Max, small in the distance, standing at the meadow edge — blink: eyes closed.
Toni (small in the distance) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; goggles clean, blue-green glass. Action: Toni walking to the left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Toni walking to the left, contact: left heel touches ground in front, right leg straight behind, arms opposite ; then Toni, small, stops: feet together; then Toni, small in the distance, standing at the meadow edge — blink: eyes closed.
Selin (small in the distance) – fixed design: dark elf girl, 11, lilac skin, white hair, orange-amber eyes, pointed ears, black hoodie with a scarf up to the nose (mouth always hidden). Action: Selin walking to the left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Selin walking to the left, contact: left heel touches ground in front, right leg straight behind, arms opposite ; then Selin, small, stops: feet together; then Selin, small in the distance, standing at the meadow edge — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 44 · 6 s

*Plan:* 44 · 6 s · HG8 · DS1b · K Gleiten nach links — Nur drei kommen über den Graben: Grimm vorn, dahinter Max und Toni.

**Anhänge:** `assets/figuren/grimm.png`, `assets/figuren/max.png`, `assets/figuren/toni.jpg`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 44, 6 seconds. Setting: the ditch in the no-man's-land, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; only THREE cross (no Selin); match the attached background painting exactly.
Grimm (profile facing left, walking) – fixed design: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim; core colours (keep exact, no drift): fur brown #714C38 (dark #483028), skin #DDB396, tunic #835F48, trousers #56463F, shield wood #77513C with iron rim #6A5C56. Action: Grimm walking to the left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Grimm walking to the left, passing: left leg swings past the standing right leg, body rising ; then Grimm walking to the left, contact: left heel touches ground in front, right leg straight behind, arms opposite ; then Grimm walking to the left, down: weight on left leg, knee bent ~20°, body lowest ; then Grimm walking to the left, up: on the ball of the left foot, right leg reaching forward, body highest .
Max (from behind-left, walking) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 6 berry bunches on his belt (a bunch in his hand is extra). Action: Max walking to the left, seen from behind-left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Max walking to the left, seen from behind-left, passing: left leg swings past the standing right leg, body rising ; then Max walking to the left, seen from behind-left, contact: left heel touches ground in front, right leg straight behind, arms opposite ; then Max walking to the left, seen from behind-left, down: weight on left leg, knee bent ~20°, body lowest ; then Max walking to the left, seen from behind-left, up: on the ball of the left foot, right leg reaching forward, body highest .
Toni (profile facing left, walking) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; core colours (keep exact, no drift): skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, shorts #826852, patches grey #66665E, boots #826852; goggles clean, blue-green glass. Action: Toni walking to the left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Toni walking to the left, passing: left leg swings past the standing right leg, body rising ; then Toni walking to the left, contact: left heel touches ground in front, right leg straight behind, arms opposite ; then Toni walking to the left, down: weight on left leg, knee bent ~20°, body lowest ; then Toni walking to the left, up: on the ball of the left foot, right leg reaching forward, body highest .
Keep every character exactly as on the attached model sheet.
```

### Einstellung 44a · 3 s

*Plan:* 44a · 3 s · HG22 · DS1b — Der Graben ist ein reißender Strom: Grimm stapft durch die Gischt, der Schild teilt das Wasser, Max und Toni warten auf Trittsteinen.

**Anhänge:** `assets/figuren/grimm.png`, `assets/figuren/max.png`, `assets/figuren/toni.jpg`, `assets/kulissen/wiese-mauer-baum_03_strom.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 44a, 3 seconds. Setting: the ditch as a rushing stream with stepping stones, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Grimm (profile facing left) – fixed design: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim; core colours (keep exact, no drift): fur brown #714C38 (dark #483028), skin #DDB396, tunic #835F48, trousers #56463F, shield wood #77513C with iron rim #6A5C56. Action: Grimm wading through rushing water with his round shield held in front, splitting the water walking to the left, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Grimm wading through rushing water with his round shield held in front, splitting the water walking to the left, passing: left leg swings past the standing right leg, body rising ; then Grimm wading through rushing water with his round shield held in front, splitting the water walking to the left, contact: left heel touches ground in front, right leg straight behind, arms opposite ; then Grimm wading through rushing water with his round shield held in front, splitting the water walking to the left, down: weight on left leg, knee bent ~20°, body lowest ; then Grimm wading through rushing water with his round shield held in front, splitting the water walking to the left, up: on the ball of the left foot, right leg reaching forward, body highest .
Max (from behind) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 6 berry bunches on his belt (a bunch in his hand is extra). Action: Max from behind standing on a stepping stone, waiting; then Max from behind standing on a stepping stone, waiting — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max from behind standing on a stepping stone, waiting — hair and cloth edges stir slightly in the wind.
Toni (three-quarter facing left) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; core colours (keep exact, no drift): skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, shorts #826852, patches grey #66665E, boots #826852; goggles clean, blue-green glass. Action: Toni on a stepping stone, crouched, waiting, ears up; then Toni on a stepping stone, crouched, waiting, ears up — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Toni on a stepping stone, crouched, waiting, ears up — blink: eyelids half closed; then Toni on a stepping stone, crouched, waiting, ears up — blink: eyes closed.
Effect Gischt: spray around Grimm's shield, set A; set B; set C.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 44b · 2 s

*Plan:* 44b · 2 s · HG22 · TO1 · W — Toni hüpft von Stein zu Stein, Wasser spritzt.

**Anhänge:** `assets/figuren/toni.jpg`, `assets/kulissen/wiese-mauer-baum_03_strom.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 44b, 2 seconds. Setting: rushing stream with stepping stones, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Toni (profile facing left, hopping) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; core colours (keep exact, no drift): skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, shorts #826852, patches grey #66665E, boots #826852; goggles clean, blue-green glass. Action: Toni crouches on a stone, antic; then Toni leaps left; then Toni mid-air over the water; then Toni lands on the next stone, knees bent; then Toni settles; then Toni crouched on a stone.
Effect Spritzer: splash at the landing stone; splash spreads; splash falls; no splash.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 45 · 5 s

*Plan:* 45 · 5 s · HG6 · FE3 · L Ohr — Fenja im Profil, die Ohren zucken. UT Fenja: „Nur drei. Wo ist die Dunkelelfe?“

**Anhänge:** `assets/startbilder/e045_fenja_000.png`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 45, 5 seconds. Setting: roots and lower trunk of the Old Rowan tree, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; medium close-up from the side; keep the right half open toward the meadow; match the attached background painting exactly.
Fenja (profile facing right) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; core colours (keep exact, no drift): hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown #65463C, trousers #825846, berries orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Fenja in profile facing right, standing at the trunk among the roots, ears pricked, eyes narrowed, mouth closed — blink: eyelids half closed; then Fenja in profile facing right, standing at the trunk among the roots, ears pricked, eyes narrowed, mouth closed; then Fenja in profile facing right, standing at the trunk among the roots, ears pricked, eyes narrowed, mouth closed — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Fenja as before, both ears snap forward, mouth closed; then Fenja as before, ears forward again, mouth closed; then Fenja in profile facing right, ears forward, head tilted 5° down, puzzled, mouth closed; then Fenja in profile facing right, ears forward, head tilted 5° down, puzzled, mouth closed — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Fenja in profile facing right, ears forward, head tilted 5° down, puzzled, mouth closed — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 46 · 4 s

*Plan:* 46 · 4 s · HG6 · CA2 · L Wind — UT Cali: „Egal. Erst Max.“

**Anhänge:** `assets/figuren/cali.png`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 46, 4 seconds. Setting: roots of the Old Rowan, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Cali (front, hood shadow) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 7 berries in his berry pouch (a berry in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined; then Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined — blink: eyelids half closed; then Cali from the front, hood pulled low, the lower face (mouth) in deep hood shadow, eyes visible, determined — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 47 · 4 s

*Plan:* 47 · 4 s · HG12 · CA4 · B — Calis Pupille zieht sich zusammen. SFX „Ziiing“.

**Anhänge:** `assets/figuren/cali.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 47, 4 seconds. Setting: focus gradient with speed lines; match the attached background painting exactly.
Cali (extreme close-up of one eye) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 7 berries in his berry pouch (a berry in his hand is extra); NO scar. Action: extreme close-up of Cali's eye, pupil wide; then Cali's pupil contracts to 80% of its size; then Cali's pupil contracts to 60% of its size; then Cali's pupil contracts to 40% of its size; then Cali's eye, pupil contracted to 30%, focused; then Cali's eye, pupil contracted to 30%, focused — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali's eye, pupil contracted to 30%, focused — blink: eyelids half closed; then Cali's eye, pupil contracted to 30%, focused — blink: eyes closed.
Effect Ziiing-Glanz: no effect; glint streak across the eye; glint fades.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 48 · 6 s

*Plan:* 48 · 6 s · HG6 · CA3 · A1 — Cali wirft, Zeitlupe im Profil, Handwurf mit lesbarem Ausholen. *(Profil-Warp → GEMINI)*

**Anhänge:** `assets/startbilder/e048_cali_000.png`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 48, 6 seconds. Setting: meadow edge by the roots of the Old Rowan, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; full-body side view, slow motion; keep the space to the right of Cali free for the throw; match the attached background painting exactly.
Cali (profile facing right) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 6 berries in his berry pouch (a berry in his hand is extra); berry pouch on his left hip; pouch holds 6 throughout, the 7th berry is the one in his hand, thrown here. Action: Cali in profile facing right, standing, berry in his near (left) hand at hip, eyes on the target, robe hanging; then Cali wind-up 2: arm back at shoulder height, torso twisted away 20°, front foot lifts; then Cali antic hold: same as wind-up 3, eyes narrow, hood edge flutters (slow motion); then Cali throw 2: torso square to the target, elbow leads at head height; then Cali follow-through 1: arm swings down across his body, back foot rises; then Cali recover: straightening, throwing arm hanging, eyes follow the berry; then Cali in profile facing right, upright after the throw, eyes following the berry to the right — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali in profile facing right, upright after the throw, eyes following the berry to the right — blink: eyes closed.
Effect Beerenleuchten: no effect; small orange glow at the berry on release; glowing streak starting to the right; streak leaving frame right.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 49 · 5 s

*Plan:* 49 · 5 s · HG12 · Beere · K Durchlauf — Leuchtspur über die Wiese.

**Anhänge:** keine (prozeduraler Hintergrund)

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 49, 5 seconds. Setting: speed-line background, the meadow blurred below; match the attached background painting exactly.
Effect Leuchtspur: glowing orange berry with a short light streak behind it, flying to the right; streak tail fading at the right edge; no effect.
```

### Einstellung 50 · 4 s

*Plan:* 50 · 4 s · HG8 · GR1 · A4 klein — Die Beere prallt am Holzschild ab, Spritzer.

**Anhänge:** `assets/figuren/grimm.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 50, 4 seconds. Setting: meadow by the ditch, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Grimm (three-quarter facing left behind the shield) – fixed design: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim; core colours (keep exact, no drift): fur brown #714C38 (dark #483028), skin #DDB396, tunic #835F48, trousers #56463F, shield wood #77513C with iron rim #6A5C56. Action: Grimm crouched behind his round shield, facing left — blink: eyelids half closed; then Grimm crouched behind his round shield, facing left — blink: eyes closed; then Grimm crouched behind his round shield, facing left — breathing in: shoulders and chest rise about 2 px, otherwise identical; then berry hits the shield: Grimm jolts back 2 cm, ears flatten; then Grimm recovers, ears up; then Grimm crouched behind the shield; then Grimm crouched behind the shield — blink: eyelids half closed; then Grimm crouched behind the shield — blink: eyes closed.
Effect Abprall und Spritzer: no effect; berry bursts on the shield rim; orange splash spreads; droplets fall.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 50a · 2 s

*Plan:* 50a · 2 s · HG12 · GR1 · W + Speedlines — Grimm rutscht einen Schritt zurück und zieht zwei Furchen.

**Anhänge:** `assets/figuren/grimm.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 50a, 2 seconds. Setting: speed lines; match the attached background painting exactly.
Grimm (profile facing left) – fixed design: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim; core colours (keep exact, no drift): fur brown #714C38 (dark #483028), skin #DDB396, tunic #835F48, trousers #56463F, shield wood #77513C with iron rim #6A5C56. Action: Grimm braced behind the shield; then Grimm slides back, feet dragging; then Grimm slides further, two furrows in the ground; then Grimm stops, knees bent; then Grimm settles; then Grimm braced, furrows in front of his feet.
Effect Erdbrocken: clods fly from the furrows; clods fall; no effect.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 51 · 5 s

*Plan:* 51 · 5 s · HG8 · MA3 · L Blinzeln — Max lugt hinter dem Schild hervor. UT Max: „Ein Wurf, ein Treffer? Von wegen!“

**Anhänge:** `assets/figuren/max.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 51, 5 seconds. Setting: meadow by the ditch, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Max (front, peeking from behind the shield) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 6 berry bunches on his belt (a bunch in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: only the shield visible, Max hidden behind it; then Max peeks out from behind the shield edge: top of head and one eye; then Max peeks further: both eyes, nose; mouth hidden behind the shield rim; then Max peeking over Grimm's shield, eyes and war paint visible, mouth hidden behind the rim; then Max peeking over Grimm's shield, eyes and war paint visible, mouth hidden behind the rim — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max peeking over Grimm's shield, eyes and war paint visible, mouth hidden behind the rim — blink: eyelids half closed; then Max peeking over Grimm's shield, eyes and war paint visible, mouth hidden behind the rim — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 52 · 4 s

*Plan:* 52 · 4 s · HG8 · MA3 · L Blinzeln — UT Max (Off): „Guter Wurf, Kleiner. Aber nicht gut genug.“

**Anhänge:** `assets/figuren/max.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 52, 4 seconds. Setting: meadow by the ditch, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Max (front, peeking from behind the shield) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 6 berry bunches on his belt (a bunch in his hand is extra). Action: Max peeking over Grimm's shield, eyes and war paint visible, mouth hidden behind the rim; then Max peeking over Grimm's shield, eyes and war paint visible, mouth hidden behind the rim — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max peeking over Grimm's shield, eyes and war paint visible, mouth hidden behind the rim — blink: eyelids half closed; then Max peeking over Grimm's shield, eyes and war paint visible, mouth hidden behind the rim — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 54 · 5 s

*Plan:* 54 · 5 s · HG12 · A5 — Das Büschel rotiert auf die Kamera zu.

**Anhänge:** `assets/startbilder/e054_bueschel_000.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 54, 5 seconds. Setting: speed-line tunnel toward camera; match the attached background painting exactly.
Effect Büschel rotiert: Max's rowan berry bunch (NO fuse), tied stems, seen from the side, small in the centre.
```

### Einstellung 55 · 5 s

*Plan:* 55 · 5 s · HG5 · A4 groß + Wackeln — Große Explosion am Stamm, Blätterregen (Fiederblätter, keine Ovale).

**Anhänge:** `assets/startbilder/e055_blatt_000.png`, `assets/startbilder/e055_explosion_000.png`, `assets/kulissen/alter-baum-totale_01_baum_v8.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 55, 5 seconds. Setting: the Old Rowan trunk, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; camera shake; match the attached background painting exactly.
Effect Explosion: white flash; fireball small; fireball big; fireball biggest, berry juice spray; smoke ring; smoke expanding; smoke thinning; smoke wisps; no effect.
Effect Blätterregen: pinnate rowan leaves falling, set A; set B; set C; set D; set E; set F; set A.
```

### Einstellung 55a · 3 s

*Plan:* 55a · 3 s · HG7 · A25 + K Zoom raus — Von oben: Eine Druckwelle fegt das hohe Gras ringförmig flach.

**Anhänge:** `assets/startbilder/e055a_ring_000.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 55a, 3 seconds. Setting: top-down view of tall grass; zoom out; match the attached background painting exactly.
Effect Druckwelle: ring shockwave radius 10%, grass flattened inside; ring shockwave radius 20%, grass flattened inside; ring shockwave radius 30%, grass flattened inside; ring shockwave radius 40%, grass flattened inside; ring shockwave radius 50%, grass flattened inside; ring shockwave radius 60%, grass flattened inside; ring shockwave radius 70%, grass flattened inside; ring shockwave radius 80%, grass flattened inside; grass flattened, ring gone.
```

### Einstellung 56 · 4 s

*Plan:* 56 · 4 s · HG5 · FE1 · A3↺ — Fenja springt unberührt heraus. UT Fenja: „Daneben!“

**Anhänge:** `assets/figuren/fenja.jpg`, `assets/kulissen/alter-baum-totale_01_baum_v8.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 56, 4 seconds. Setting: trunk area with fading smoke, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Fenja (profile facing right) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; core colours (keep exact, no drift): hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown #65463C, trousers #825846, berries orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Fenja crouched in the smoke; then Fenja leaps out up-right, untouched; then Fenja descends; then Fenja lands, knees bent; then Fenja settles, mouth hidden behind her raised arm; then Fenja standing, arm raised, mouth hidden, cheeky; then Fenja standing, arm raised, mouth hidden, cheeky — blink: eyelids half closed; then Fenja standing, arm raised, mouth hidden, cheeky — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 57 · 5 s

*Plan:* 57 · 5 s · HG6 · PI2 · L Tropfen — Pip liegt flach unter seinem Rucksack, seitlich. UT Pip (gedämpft): „Ist es vorbei?“

**Anhänge:** `assets/figuren/pip.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 57, 5 seconds. Setting: roots of the Old Rowan, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Pip (side view, lying flat on his belly under the backpack) – fixed design: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE; core colours (keep exact, no drift): hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, healing potion orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Pip lying flat on his belly, head to the right, face down (mouth hidden), backpack on top of him; belly, knees and cheek on one ground line; orange bottle next to his head; then Pip lying flat on his belly, head to the right, face down (mouth hidden), backpack on top of him; belly, knees and cheek on one ground line; orange bottle next to his head — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Pip lying flat on his belly, head to the right, face down (mouth hidden), backpack on top of him; belly, knees and cheek on one ground line; orange bottle next to his head — blink: eyelids half closed; then Pip lying flat on his belly, head to the right, face down (mouth hidden), backpack on top of him; belly, knees and cheek on one ground line; orange bottle next to his head — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 58 · 5 s

*Plan:* 58 · 5 s · HG6 · BR4 · L — Brökk sieht Spritzer auf seiner Schürze. UT Brökk: „Spritzer zählen nicht. Nur Treffer.“ *(Spritzer bleiben ab hier bestehen)*

**Anhänge:** `assets/figuren/broekk.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 58, 5 seconds. Setting: roots, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Broekk (three-quarter facing left) – fixed design: stocky dwarf boy, 9, red hair and beard, mustard-yellow shirt, leather apron, black cauldron full of rowan berries (42); core colours (keep exact, no drift): hair and beard red #AA3E21, skin #F1C4A5, shirt mustard #C78D45, apron leather #775136, trousers #3D322B, cauldron black #3B3A35, berries orange #E8682A; apron with orange berry splashes (since shot 55); mouth closed and identical in every drawing (dub rule: no visible lip movement); mouth hidden by his beard. Action: Brökk looking down at his apron, holding the hem out with both hands, orange splashes on it; then Brökk looking down at his apron, holding the hem out with both hands, orange splashes on it — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Brökk looking down at his apron, holding the hem out with both hands, orange splashes on it — blink: eyelids half closed; then Brökk looking down at his apron, holding the hem out with both hands, orange splashes on it — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 59 · 4 s

*Plan:* 59 · 4 s · HG9 · TO2 · A8 + Schwenk — Toni rennt geduckt am Hang. UT Max (Off): „Toni. Natürlich läuft er allein los.“

**Anhänge:** `assets/figuren/toni.jpg`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 59, 4 seconds. Setting: grassy slope, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; pan following Toni; match the attached background painting exactly.
Toni (profile facing left, running crouched) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; core colours (keep exact, no drift): skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, shorts #826852, patches grey #66665E, boots #826852; goggles clean, blue-green glass. Action: Toni crouched low running to the left on the slope, contact: right foot strikes ground ahead, body leaning forward ~15°, left arm forward ; then Toni crouched low running to the left on the slope, down: right knee bent ~35°, body lowest ; then Toni crouched low running to the left on the slope, push-off: right leg extends behind, left knee drives forward and up ; then Toni crouched low running to the left on the slope, flight: both feet off the ground, left leg reaching forward ; then Toni crouched low running to the left on the slope, contact: left foot strikes ground ahead, right arm forward ; then Toni crouched low running to the left on the slope, down: left knee bent ~35°, body lowest ; then Toni crouched low running to the left on the slope, push-off: left leg extends behind, right knee drives forward and up ; then Toni crouched low running to the left on the slope, flight: both feet off the ground, right leg reaching forward .
Keep every character exactly as on the attached model sheet.
```

### Einstellung 59a · 3 s

*Plan:* 59a · 3 s · HG23 · A21 — Der Hang wird zur Geröllhalde, Toni surft auf einem Stück Rinde abwärts.

**Anhänge:** `assets/figuren/toni.jpg`, `assets/kulissen/wiese-mauer-baum.jpg`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 59a, 3 seconds. Setting: the slope as a scree field, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Toni (profile facing left, surfing) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; core colours (keep exact, no drift): skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, shorts #826852, patches grey #66665E, boots #826852; goggles clean, blue-green glass. Action: Toni surfing on a piece of bark down the scree, knees bent, arms out for balance, leaning back; then Toni surfing, left arm higher, body tilting right; then Toni surfing, arms level, crouching deeper; then Toni surfing, right arm higher, body tilting left.
Effect Geröll: pebbles sliding, set A; set B; set C.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 60 · 4 s

*Plan:* 60 · 4 s · HG6 · FE3 · W Zeigen — UT Fenja: „Rechts! Der Goblin!“

**Anhänge:** `assets/figuren/fenja.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 60, 4 seconds. Setting: roots, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Fenja (three-quarter facing right) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; core colours (keep exact, no drift): hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown #65463C, trousers #825846, berries orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Fenja three-quarter facing right, alert; then Fenja antic: draws her arm back; then Fenja points right, arm straight; then Fenja overshoot; then Fenja pointing right, mouth hidden; then Fenja pointing right, mouth hidden — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Fenja pointing right, mouth hidden — blink: eyelids half closed; then Fenja pointing right, mouth hidden — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 60a · 2 s

*Plan:* 60a · 2 s · HG12 · CA4 · B — Calis Augen folgen Toni.

**Anhänge:** `assets/figuren/cali.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 60a, 2 seconds. Setting: focus gradient; match the attached background painting exactly.
Cali (extreme close-up of the eyes) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 6 berries in his berry pouch (a berry in his hand is extra); NO scar. Action: extreme close-up, Cali's eyes look left; then extreme close-up, eyes moving to centre; then extreme close-up, eyes moving right; then extreme close-up, eyes far right, following; then extreme close-up, eyes far right.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 61 · 6 s

*Plan:* 61 · 6 s · HG6 · CA3 · A1↺ + Freeze — Cali dreht sich, wirft, Standbild mit Speedlines.

**Anhänge:** `assets/startbilder/e061_cali_000.png`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 61, 6 seconds. Setting: by the roots of the Old Rowan, slope visible to the right, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; full body; during the freeze the background is replaced by speed lines (HG12); match the attached background painting exactly.
Cali (three-quarter back turning to profile facing right) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 5 berries in his berry pouch (a berry in his hand is extra); pouch holds 5 throughout, the 6th berry is the one in his hand, thrown here. Action: Cali standing three-quarter from behind, facing left, looking over his shoulder to the right toward the slope; then Cali turned to profile facing right, berry in his near (left) hand; then Cali wind-up: arm back at shoulder height, torso twisted away; then Cali throw: front foot plants, hips rotate, elbow leads; then Cali smear: arm as blurred arc, speed lines; then Cali freeze, speed lines shift (second speed-line drawing); then Cali freeze, speed lines shift (third speed-line drawing); then Cali upright, breathing in, eyes to the right.
Effect Speedlines-Freeze: no effect; radial speed lines, set A; radial speed lines, set B; radial speed lines, set C.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 61a · 2 s

*Plan:* 61a · 2 s · HG23 · Beere · K Durchlauf — Die Leuchtspur schneidet durch die rutschenden Steine.

**Anhänge:** `assets/kulissen/wiese-mauer-baum.jpg`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 61a, 2 seconds. Setting: scree slope with sliding stones; match the attached background painting exactly.
Effect Leuchtspur: glowing orange berry with a short light streak, flying left; streak tail fading.
```

### Einstellung 62 · 5 s

*Plan:* 62 · 5 s · HG9 · TO3 · A7 + A4↺ — Treffer auf Tonis Brille, er plumpst hin. UT Toni: „Waaah!“

**Anhänge:** `assets/startbilder/e062_toni_000.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 62, 5 seconds. Setting: grassy slope of the no-man's-land, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; medium-wide side view; keep the centre free for the fall; match the attached background painting exactly.
Toni (profile facing left) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; core colours (keep exact, no drift): skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, shorts #826852, patches grey #66665E, boots #826852; goggles smeared with orange berry juice (since shot 62); mouth closed and identical in every drawing (dub rule: no visible lip movement); the goggles are CLEAN in the first two drawings and SMEARED ORANGE from the hit on. Action: Toni running crouched in profile facing left on the slope, goggles clean on his forehead; then Toni hit: berry bursts on his goggles, head snaps back 20°, orange splash on the lenses; then Toni falling backward, legs up, ears flapping, goggles smeared orange; then Toni stretch: bounces up 3 cm, ears up; then Toni lands sitting again, legs splayed, arms behind him; then Toni sitting, head wobbling right, mouth hidden behind his raised arm; then Toni sitting on the slope, legs splayed, goggles smeared orange, forearm raised in front of his mouth, dazed — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Toni sitting on the slope, legs splayed, goggles smeared orange, forearm raised in front of his mouth, dazed — blink: eyes closed.
Effect Treffer-Spritzer: no effect; orange berry splash bursting from the goggles; splash droplets spread; droplets fall; dust puff under Toni; dust spreading; dust fading.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 63 · 5 s

*Plan:* 63 · 5 s · HG9 · TO4 · L Wind — Toni sitzt mit verschmierter Brille. UT Toni: „Ich bin getroffen …“ *(Toni ist ab hier raus, die Brille bleibt verschmiert)*

**Anhänge:** `assets/figuren/toni.jpg`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 63, 5 seconds. Setting: grassy slope, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Toni (front, sitting) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; core colours (keep exact, no drift): skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, shorts #826852, patches grey #66665E, boots #826852; goggles smeared with orange berry juice (since shot 62); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Toni sitting on the slope, goggles smeared orange, forearm in front of his mouth, tears in his eyes; then Toni sitting on the slope, goggles smeared orange, forearm in front of his mouth, tears in his eyes — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Toni sitting on the slope, goggles smeared orange, forearm in front of his mouth, tears in his eyes — blink: eyelids half closed; then Toni sitting on the slope, goggles smeared orange, forearm in front of his mouth, tears in his eyes — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 64 · 5 s

*Plan:* 64 · 5 s · HG6 · PI3 · L — Pip im Profil, blickt über die Wurzeln zu Toni. UT Pip: „Er weint ja.“

**Anhänge:** `assets/figuren/pip.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 64, 5 seconds. Setting: roots, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Pip (profile facing right) – fixed design: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE; core colours (keep exact, no drift): hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, healing potion orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Pip in profile facing right peeking over the roots, mouth hidden behind a root; then Pip in profile facing right peeking over the roots, mouth hidden behind a root — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Pip in profile facing right peeking over the roots, mouth hidden behind a root — blink: eyelids half closed; then Pip in profile facing right peeking over the roots, mouth hidden behind a root — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 65 · 5 s

*Plan:* 65 · 5 s · HG6 · BR2 · L Blinzeln — UT Brökk: „Die Tränke sind für die Wacht. Regel.“

**Anhänge:** `assets/figuren/broekk.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 65, 5 seconds. Setting: roots, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Broekk (three-quarter facing left) – fixed design: stocky dwarf boy, 9, red hair and beard, mustard-yellow shirt, leather apron, black cauldron full of rowan berries (42); core colours (keep exact, no drift): hair and beard red #AA3E21, skin #F1C4A5, shirt mustard #C78D45, apron leather #775136, trousers #3D322B, cauldron black #3B3A35, berries orange #E8682A; apron with orange berry splashes (since shot 55); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Brökk standing beside the cauldron with arms crossed, mouth hidden by his beard, stern look; then Brökk standing beside the cauldron with arms crossed, mouth hidden by his beard, stern look — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Brökk standing beside the cauldron with arms crossed, mouth hidden by his beard, stern look — blink: eyelids half closed; then Brökk standing beside the cauldron with arms crossed, mouth hidden by his beard, stern look — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 66 · 4 s

*Plan:* 66 · 4 s · HG6 · PI3 · L — Pip senkt den Blick, die Fläschchen klirren.

**Anhänge:** `assets/figuren/pip.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 66, 4 seconds. Setting: roots, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Pip (profile facing right) – fixed design: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE; core colours (keep exact, no drift): hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, healing potion orange #E8682A. Action: Pip in profile facing right, looking ahead; then Pip lowers his gaze 10°, the bottles in his backpack shift (clink); then Pip lowers his gaze 20°, the bottles in his backpack shift (clink); then Pip lowers his gaze 30°, the bottles in his backpack shift (clink); then Pip head lowered 30°, sad; then Pip head lowered 30°, sad — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Pip head lowered 30°, sad — blink: eyelids half closed; then Pip head lowered 30°, sad — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 67 · 5 s

*Plan:* 67 · 5 s · HG8 · GR2 · A9 — Grimm hebt Toni auf die Schulter. UT Grimm: „Ich hab dich.“

**Anhänge:** `assets/figuren/grimm.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 67, 5 seconds. Setting: meadow by the ditch, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; match the attached background painting exactly.
Grimm (three-quarter facing right) – fixed design: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim; core colours (keep exact, no drift): fur brown #714C38 (dark #483028), skin #DDB396, tunic #835F48, trousers #56463F, shield wood #77513C with iron rim #6A5C56; mouth closed and identical in every drawing (dub rule: no visible lip movement); Toni's goggles smeared. Action: Grimm kneels beside sitting Toni, arms reaching; then Grimm grips Toni under the arms; then Grimm swings Toni onto his left shoulder; then Toni belly-down on Grimm's shoulder, Grimm's arm around Toni's thighs; then Grimm stands upright with Toni on his shoulder; then Grimm standing with Toni over his left shoulder, arm around Toni's thighs, mouth hidden behind Toni's legs; then Grimm standing with Toni over his left shoulder, arm around Toni's thighs, mouth hidden behind Toni's legs — blink: eyelids half closed; then Grimm standing with Toni over his left shoulder, arm around Toni's thighs, mouth hidden behind Toni's legs — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 68 · 5 s

*Plan:* 68 · 5 s · HG8 · MA1 · L Wind — Max von hinten, sieht Toni nach. UT Max (Off): „Drei Fallen hat er gebaut. Ich hab nicht mal hingesehen.“

**Anhänge:** `assets/startbilder/e068_max_000.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 68, 5 seconds. Setting: meadow by the ditch, late afternoon, warm-neutral light from the upper left, soft cast shadows to the lower right; Max from behind in the foreground; match the attached background painting exactly.
Max (from behind) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 5 berry bunches on his belt (a bunch in his hand is extra). Action: Max from behind, standing, watching Grimm carry Toni away to the right, shoulders slightly sunk; then Max from behind, standing, watching Grimm carry Toni away to the right, shoulders slightly sunk — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max from behind, quiff and vest edge stir in the wind.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 69 · 5 s

*Plan:* 69 · 5 s · HG8 · CA1 vorn, MA5 klein hinten · L Wind — Über Calis Schulter tritt Max ungeschützt vor, die Arme offen. UT Max: „Na los, Kleiner! Wirf!“

**Anhänge:** `assets/figuren/cali.png`, `assets/figuren/max.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 69, 5 seconds. Setting: meadow, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; over Cali's shoulder, Max small in the distance; match the attached background painting exactly.
Cali (from behind, over the shoulder) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 5 berries in his berry pouch (a berry in his hand is extra). Action: Cali seen over the shoulder from behind-left in the foreground left: hooded head and left shoulder; then Cali seen over the shoulder from behind-left in the foreground left: hooded head and left shoulder — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali seen over the shoulder from behind-left in the foreground left: hooded head and left shoulder — hood edge and robe fold lift 2 px in the wind.
Max (front, small in the background) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 5 berry bunches on his belt (a bunch in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Max small in the background stepping forward with arms open, unprotected, head tilted down (mouth not readable at this size); then Max small in the background stepping forward with arms open, unprotected, head tilted down (mouth not readable at this size) — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max small in the background stepping forward with arms open, unprotected, head tilted down (mouth not readable at this size) — blink: eyelids half closed; then Max small in the background stepping forward with arms open, unprotected, head tilted down (mouth not readable at this size) — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 70 · 4 s

*Plan:* 70 · 4 s · HG8 · MA5 · L Wind — Max ungeschützt, aus der Nähe *(Mund verdeckt oder Max von hinten)*. UT Max (Off): „Wirf schon. Zeig’s mir.“

**Anhänge:** `assets/figuren/max.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 70, 4 seconds. Setting: meadow, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; medium close-up; match the attached background painting exactly.
Max (three-quarter from the front, facing left) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 5 berry bunches on his belt (a bunch in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement) Seen from behind (three-quarter from behind), face not visible: his line is spoken off-screen.. Action: Max in three-quarter view from the front, facing left, unprotected, arms spread wide open, chest out, chin lowered so his mouth is closed and unchanged, provoking grin in the eyes; then Max in three-quarter view from the front, facing left, unprotected, arms spread wide open, chest out, chin lowered so his mouth is closed and unchanged, provoking grin in the eyes — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max in three-quarter view from the front, facing left, unprotected, arms spread wide open, chest out, chin lowered so his mouth is closed and unchanged, provoking grin in the eyes — blink: eyelids half closed; then Max in three-quarter view from the front, facing left, unprotected, arms spread wide open, chest out, chin lowered so his mouth is closed and unchanged, provoking grin in the eyes — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 71 · 4 s

*Plan:* 71 · 4 s · – · CA6 · B + Zittern — Calis Hand mit der Beere, Herzschlag.

**Anhänge:** `assets/figuren/cali.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 71, 4 seconds. Setting: dark warm gradient, heartbeat pulse; match the attached background painting exactly.
Cali (close-up of his hand) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 5 berries in his berry pouch (a berry in his hand is extra). Action: close-up of Cali's hand clutching a berry, trembling right 1 px; then close-up of Cali's hand clutching a berry, trembling left 1 px.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 72 · 5 s

*Plan:* 72 · 5 s · Hain · RB1 · S + Schwenk — Rückblende in verwaschenen Farben: Max und Cali von hinten, Max’ Arm um Calis Schulter. UT Cali (Off): „Letzten Sommer hat er mir das Werfen beigebracht.“ *(→ GEMINI)*

**Anhänge:** `assets/figuren/max.png`, `assets/figuren/cali.png`, `assets/kulissen/hain-der-wacht_00.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 72, 5 seconds. Setting: flashback in washed-out warm colours (saturation 50%): Hain in summer light; slow pan; match the attached background painting exactly.
Max (from behind) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback: younger. Action: younger Max (head 12% bigger, torso shorter) from behind, his near arm across Cali's back, hand on Cali's far shoulder — hair and cloth edges stir slightly in the wind; then younger Max (head 12% bigger, torso shorter) from behind, his near arm across Cali's back, hand on Cali's far shoulder — breathing in: shoulders and chest rise about 2 px, otherwise identical; then younger Max lifts his hand from Cali's shoulder to Cali's head; then younger Max ruffling, hand rubbing to the right; then younger Max ruffling, hand rubbing to the left; then younger Max hand back on Cali's far shoulder; then younger Max from behind, arm across Cali's back, hand on his far shoulder, relaxed; then younger Max from behind, arm across Cali's back, hand on his far shoulder, relaxed — hair and cloth edges stir slightly in the wind.
Cali (from behind) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; flashback last summer: battle continuity (berry/bunch counts, smears, splashes) does not apply; flashback: younger. Action: younger Cali from behind next to Max, under Max's arm, head tilted 5° toward Max — hair and cloth edges stir slightly in the wind; then younger Cali from behind next to Max, under Max's arm, head tilted 5° toward Max — breathing in: shoulders and chest rise about 2 px, otherwise identical; then younger Cali notices the hand, shoulders rise; then younger Cali ducked further, hood askew, shoulders shaking; then younger Cali ducked, shoulders down; then younger Cali upright, leans 5° into Max; then younger Cali from behind leaning 5° into Max, hood slightly askew; then younger Cali from behind leaning 5° into Max, hood slightly askew — hair and cloth edges stir slightly in the wind.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 73 · 4 s

*Plan:* 73 · 4 s · CA4 · B — Zweifel in Calis Augen.

**Anhänge:** `assets/figuren/cali.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 73, 4 seconds. Setting: dark warm gradient; match the attached background painting exactly.
Cali (extreme close-up of the eyes) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 5 berries in his berry pouch (a berry in his hand is extra); NO scar. Action: extreme close-up of Cali's eyes, brows raised in doubt, eyes wet; then extreme close-up of Cali's eyes, brows raised in doubt, eyes wet — breathing in: shoulders and chest rise about 2 px, otherwise identical; then extreme close-up of Cali's eyes, brows raised in doubt, eyes wet — blink: eyelids half closed; then extreme close-up of Cali's eyes, brows raised in doubt, eyes wet — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 74 · 5 s

*Plan:* 74 · 5 s · HG8 · MA4 · A2↺ — Max wirft grinsend. UT Max (Off): „Dann eben nicht.“

**Anhänge:** `assets/figuren/max.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 74, 5 seconds. Setting: meadow by the ditch, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; full body, space to the left for the throw; match the attached background painting exactly.
Max (three-quarter from the front, facing left) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 4 berry bunches on his belt (a bunch in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement); 4 bunches stay on the belt throughout, the 5th is the one in his hand, thrown here. Action: Max in three-quarter view from the front, facing left, berry bunch in his right hand at hip, closed-mouth grin; then Max wind-up 2: arm back at shoulder height, torso twisted away 25°; then Max antic hold: as wind-up 3, eyes narrowed, grin; then Max release: arm extended forward-left, bunch (NO fuse) leaving the fingers; then Max follow-through 1: arm swings down across his body, back foot rises; then Max recovers upright, arms at his sides, closed-mouth grin; then Max in three-quarter view facing left, upright after the throw, closed-mouth grin — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max in three-quarter view facing left, upright after the throw, closed-mouth grin — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 75 · 4 s

*Plan:* 75 · 4 s · HG6 · A6 + A4↺ — Cali hechtet weg, Explosion.

**Anhänge:** `assets/figuren/cali.png`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 75, 4 seconds. Setting: roots, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; match the attached background painting exactly.
Cali (profile facing right, diving left) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 5 berries in his berry pouch (a berry in his hand is extra). Action: Cali standing, eyes wide; then Cali antic crouch; then Cali mid-air horizontal; then Cali lands on his shoulder; then Cali comes up on one knee; then Cali on one knee, shielding his head with his arm; then Cali on one knee, shielding his head with his arm — blink: eyelids half closed; then Cali on one knee, shielding his head with his arm — blink: eyes closed.
Effect Explosion: no effect; flash; fireball; fireball big; smoke; smoke thinning.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 75a · 3 s

*Plan:* 75a · 3 s · HG12 · A6↺ Zeitlupe + Speedlines — Die Druckwelle hebt Cali von den Füßen, er rollt ab und kommt auf einem Knie hoch.

**Anhänge:** `assets/figuren/cali.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 75a, 3 seconds. Setting: slow motion, speed lines; match the attached background painting exactly.
Cali (profile facing right) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 5 berries in his berry pouch (a berry in his hand is extra) Hood stays UP over the cap in every drawing, also while rolling.. Action: Cali lifted off his feet by the blast, body horizontal; then Cali in the air, robe flaring; then Cali rolls over his back; then Cali rolls to a crouch; then Cali comes up on one knee; then Cali on one knee, head up, breathing hard; then Cali on one knee, head up, breathing hard — blink: eyes closed; then Cali on one knee, head up, breathing hard — breathing in: shoulders and chest rise about 2 px, otherwise identical.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 76 · 6 s

*Plan:* 76 · 6 s · HG8 · DS2 · K Gleiten — Max und Grimm mit Toni auf der Schulter ziehen nach rechts ab. UT Max: „Das war erst der Anfang!“ *(Max klein oder von hinten)*

**Anhänge:** `assets/figuren/max.png`, `assets/figuren/grimm.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 76, 6 seconds. Setting: meadow by the ditch, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; medium-wide, camera static, the group walks out to the right; feet must stay planted on the ground line; match the attached background painting exactly.
Max (from behind-right, walking) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 4 berry bunches on his belt (a bunch in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Max from behind-right walking to the right away from camera, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Max from behind-right walking to the right away from camera, passing: left leg swings past the standing right leg, body rising ; then Max from behind-right walking to the right away from camera, contact: left heel touches ground in front, right leg straight behind, arms opposite ; then Max from behind-right walking to the right away from camera, down: weight on left leg, knee bent ~20°, body lowest ; then Max from behind-right walking to the right away from camera, up: on the ball of the left foot, right leg reaching forward, body highest .
Grimm (profile facing right, walking) – fixed design: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim; core colours (keep exact, no drift): fur brown #714C38 (dark #483028), skin #DDB396, tunic #835F48, trousers #56463F, shield wood #77513C with iron rim #6A5C56; round shield on his back. Action: Grimm in profile with Toni over his shoulder walking to the right, contact: right heel touches ground in front, left leg straight behind, arms opposite (Toni hangs belly-down over Grimm's left shoulder, Grimm's arm around Toni's thighs); then Grimm in profile with Toni over his shoulder walking to the right, passing: left leg swings past the standing right leg, body rising (Toni hangs belly-down over Grimm's left shoulder, Grimm's arm around Toni's thighs); then Grimm in profile with Toni over his shoulder walking to the right, contact: left heel touches ground in front, right leg straight behind, arms opposite (Toni hangs belly-down over Grimm's left shoulder, Grimm's arm around Toni's thighs); then Grimm in profile with Toni over his shoulder walking to the right, down: weight on left leg, knee bent ~20°, body lowest (Toni hangs belly-down over Grimm's left shoulder, Grimm's arm around Toni's thighs); then Grimm in profile with Toni over his shoulder walking to the right, up: on the ball of the left foot, right leg reaching forward, body highest (Toni hangs belly-down over Grimm's left shoulder, Grimm's arm around Toni's thighs).
Keep every character exactly as on the attached model sheet.
```

### Einstellung 77 · 5 s

*Plan:* 77 · 5 s · HG7 · DS2 · K Gleiten — Die drei werden in der Ferne kleiner. UT Max (Off): „Er ist noch nicht so weit. Aber bald.“

**Anhänge:** `assets/figuren/max.png`, `assets/figuren/grimm.png`, `assets/kulissen/wiese-mauer-baum_01_land_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 77, 5 seconds. Setting: high wide shot of the no-man's-land, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; the three are small and get smaller (scale in compositing); match the attached background painting exactly.
Max (from behind, small) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 4 berry bunches on his belt (a bunch in his hand is extra). Action: Max from behind-right walking to the right away from camera, contact: right heel touches ground in front, left leg straight behind, arms opposite ; then Max from behind-right walking to the right away from camera, passing: left leg swings past the standing right leg, body rising ; then Max from behind-right walking to the right away from camera, contact: left heel touches ground in front, right leg straight behind, arms opposite ; then Max from behind-right walking to the right away from camera, down: weight on left leg, knee bent ~20°, body lowest ; then Max from behind-right walking to the right away from camera, up: on the ball of the left foot, right leg reaching forward, body highest .
Grimm (from behind, small) – fixed design: bear boy, 10, tallest, bear ears and fur, claws, good-natured, big round wooden shield with iron rim; core colours (keep exact, no drift): fur brown #714C38 (dark #483028), skin #DDB396, tunic #835F48, trousers #56463F, shield wood #77513C with iron rim #6A5C56. Action: Grimm in profile with Toni over his shoulder walking to the right, contact: right heel touches ground in front, left leg straight behind, arms opposite (Toni hangs belly-down over Grimm's left shoulder, Grimm's arm around Toni's thighs); then Grimm in profile with Toni over his shoulder walking to the right, passing: left leg swings past the standing right leg, body rising (Toni hangs belly-down over Grimm's left shoulder, Grimm's arm around Toni's thighs); then Grimm in profile with Toni over his shoulder walking to the right, contact: left heel touches ground in front, right leg straight behind, arms opposite (Toni hangs belly-down over Grimm's left shoulder, Grimm's arm around Toni's thighs); then Grimm in profile with Toni over his shoulder walking to the right, down: weight on left leg, knee bent ~20°, body lowest (Toni hangs belly-down over Grimm's left shoulder, Grimm's arm around Toni's thighs); then Grimm in profile with Toni over his shoulder walking to the right, up: on the ball of the left foot, right leg reaching forward, body highest (Toni hangs belly-down over Grimm's left shoulder, Grimm's arm around Toni's thighs).
Keep every character exactly as on the attached model sheet.
```

### Einstellung 78 · 5 s

*Plan:* 78 · 5 s · HG6 · FE3 + CA5 · L — Fenja neben dem knienden Cali. UT Fenja: „Du hattest ihn. Warum hast du nicht geworfen?“

**Anhänge:** `assets/figuren/cali.png`, `assets/figuren/fenja.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 78, 5 seconds. Setting: by the roots of the Old Rowan after the explosion, scorched grass, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; medium shot; Cali kneels left of centre, Fenja right of him; match the attached background painting exactly.
Cali (from behind-right, kneeling) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 5 berries in his berry pouch (a berry in his hand is extra) Hood is UP over the cap in every drawing, the cap is visible under the hood, hair mostly hidden; never hood down, never open black hair.. Action: Cali kneeling on his right knee seen from behind-right, head lowered, robe pooled on the ground, left hand on his left knee; then Cali kneeling on his right knee seen from behind-right, head lowered, robe pooled on the ground, left hand on his left knee — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali kneeling on his right knee seen from behind-right, head lowered, robe pooled on the ground, left hand on his left knee — robe hem and hood edge lift 2 px in the wind.
Fenja (profile facing left) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; core colours (keep exact, no drift): hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown #65463C, trousers #825846, berries orange #E8682A; mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Fenja standing beside Cali in profile facing left (toward him), arms hanging, mouth hidden as she looks down at him over her shoulder; then Fenja standing beside Cali in profile facing left (toward him), arms hanging, mouth hidden as she looks down at him over her shoulder — blink: eyelids half closed; then Fenja standing beside Cali in profile facing left (toward him), arms hanging, mouth hidden as she looks down at him over her shoulder — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Fenja tilts her head 10° down toward Cali, ears fold back slightly; then Fenja ears fold back further, tail droops; then Fenja looking down at Cali, ears back, tail low, mouth hidden; then Fenja looking down at Cali, ears back, tail low, mouth hidden — blink: eyelids half closed; then Fenja looking down at Cali, ears back, tail low, mouth hidden — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 79 · 5 s

*Plan:* 79 · 5 s · HG6 · CA5 → CA1 · W — Cali steht auf und sieht der Donnersippe nach. UT Cali: „… Der Wind war falsch.“

**Anhänge:** `assets/figuren/cali.png`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 79, 5 seconds. Setting: roots, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; match the attached background painting exactly.
Cali (from behind-right) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 5 berries in his berry pouch (a berry in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Cali kneeling on his right knee seen from behind-right, head lowered, robe pooled on the ground, left hand on his left knee; then Cali lifts his head; then Cali rising halfway; then Cali standing, slight overshoot; then Cali settles, standing; then Cali turns his head right toward the Donnersippe; then Cali standing from behind-right, looking right after the Donnersippe, mouth not visible — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali standing from behind-right, looking right after the Donnersippe, mouth not visible — hair and cloth edges stir slightly in the wind.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 80 · 4 s

*Plan:* 80 · 4 s · HG6 · BR2 · L Blinzeln — Brökk mustert ihn schweigend.

**Anhänge:** `assets/figuren/broekk.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 80, 4 seconds. Setting: roots, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; match the attached background painting exactly.
Broekk (three-quarter facing left) – fixed design: stocky dwarf boy, 9, red hair and beard, mustard-yellow shirt, leather apron, black cauldron full of rowan berries (42); core colours (keep exact, no drift): hair and beard red #AA3E21, skin #F1C4A5, shirt mustard #C78D45, apron leather #775136, trousers #3D322B, cauldron black #3B3A35, berries orange #E8682A; apron with orange berry splashes (since shot 55). Action: Brökk standing beside the cauldron with arms crossed, mouth hidden by his beard, stern look; then Brökk standing beside the cauldron with arms crossed, mouth hidden by his beard, stern look — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Brökk standing beside the cauldron with arms crossed, mouth hidden by his beard, stern look — blink: eyelids half closed; then Brökk standing beside the cauldron with arms crossed, mouth hidden by his beard, stern look — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 81 · 5 s

*Plan:* 81 · 5 s · HG6 · PI1 · L — Pip sitzt an den Wurzeln und blickt in die Richtung, in die Toni getragen wurde.

**Anhänge:** `assets/figuren/pip.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 81, 5 seconds. Setting: roots, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; match the attached background painting exactly.
Pip (three-quarter facing right) – fixed design: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE; core colours (keep exact, no drift): hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, healing potion orange #E8682A. Action: Pip sitting at the roots, hugging his knees, looking to the right; then Pip sitting at the roots, hugging his knees, looking to the right — blink: eyelids half closed; then Pip sitting at the roots, hugging his knees, looking to the right — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Pip turns his head 10° further right; then Pip's head 20° right, gazing into the distance; then Pip sitting, gazing right into the distance; then Pip sitting, gazing right into the distance — blink: eyelids half closed; then Pip sitting, gazing right into the distance — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 82 · 5 s

*Plan:* 82 · 5 s · HG10 · TO4 · L Wind — Toni sitzt am Trommelfass, die Brille verschmiert. UT Toni: „Meine Fallen hab ich nicht mal benutzt.“

**Anhänge:** `assets/figuren/toni.jpg`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 82, 5 seconds. Setting: Donnerfelsen camp, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; match the attached background painting exactly.
Toni (three-quarter facing left, sitting) – fixed design: green-skinned goblin boy, 8, big pointed ears, brass goggles on the forehead, rope coil over the shoulder, patched brown tunic and shorts, tool pouches, brown boots; core colours (keep exact, no drift): skin pale green #BDC0A2, hair black #212221, goggles brass #906F46 with lens #425457, tunic brown #93755B, shorts #826852, patches grey #66665E, boots #826852; goggles smeared with orange berry juice (since shot 62); mouth closed and identical in every drawing (dub rule: no visible lip movement). Action: Toni sitting against a drum barrel, goggles smeared orange, chin on his knees (mouth hidden); then Toni sitting against a drum barrel, goggles smeared orange, chin on his knees (mouth hidden) — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Toni sitting against a drum barrel, goggles smeared orange, chin on his knees (mouth hidden) — blink: eyelids half closed; then Toni sitting against a drum barrel, goggles smeared orange, chin on his knees (mouth hidden) — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 83 · 6 s

*Plan:* 83 · 6 s · HG10 · MA1 · W Kopfdrehung — Max von hinten, wendet sich halb zu Toni. UT Max: „Die brauchen wir noch.“ UT Max (Off): „Sag’s ihm einfach. Gut gemacht.“

**Anhänge:** `assets/figuren/max.png`, `assets/kulissen/donnerfelsen_05_fels_v9.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 83, 6 seconds. Setting: Donnerfelsen camp, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right (evening gold); Max from behind in the left foreground, Toni at the drum barrel to the right (separate shot); match the attached background painting exactly.
Max (from behind, half-turning right) – fixed design: young orc, 12, tusks, orange war paint across the eyes as on the sheet, hair quiff, vest, rope and pouch, rowan-berry bunches hanging on his belt (bunches have NO visible fuse); core colours (keep exact, no drift): skin olive green #A6A072, hair dark brown #523D31, war paint orange #A46A3E, vest brown #705543, shirt #8A7A62, trousers #7A6A53, boots #644B3B, berry bunches orange #E8682A; exactly 4 berry bunches on his belt (a bunch in his hand is extra); mouth closed and identical in every drawing (dub rule: no visible lip movement) He is seen from BEHIND / three-quarter behind in every drawing; his head never turns far enough to show his face or mouth.. Action: Max from behind, standing upright, arms at his sides, facing away; then Max from behind, standing upright, arms at his sides, facing away — quiff and vest edge stir in the wind; then Max from behind, standing upright, arms at his sides, facing away — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max turns his head 15° to the right (we still see only the back of his head and a tusk tip); then Max head turned 45° right, cheek silhouette visible, mouth NOT visible; then Max from behind, head turned 45° to the right toward Toni, mouth not visible; then Max from behind, head turned 45° to the right toward Toni, mouth not visible — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Max half-turned, quiff stirs in the wind.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 84 · 5 s

*Plan:* 84 · 5 s · HG5 · WA1 · L Wind — Die Wacht am Stamm, ruhig. UT Cali (Off): „Wir halten den Baum. Heute gehört er uns.“

**Anhänge:** `assets/figuren/cali.png`, `assets/figuren/fenja.jpg`, `assets/figuren/broekk.jpg`, `assets/figuren/pip.jpg`, `assets/kulissen/alter-baum-totale_01_baum_v8.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 84, 5 seconds. Setting: the Old Rowan trunk, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; match the attached background painting exactly.
Cali (three-quarter) – fixed design: elf boy, 10, grey hooded robe over a cap, dark blue tunic, berry pouch on the belt; NO slingshot, NO scar; throws berries by hand; core colours (keep exact, no drift): hair dark brown #2A211B, skin #E9C8AD, hood/robe grey #847F79 (shadow #5E5650), tunic dark blue #292933, trousers #51453B, boots #72503D, berries orange #E8682A; exactly 5 berries in his berry pouch (a berry in his hand is extra). Action: Cali standing calmly at the trunk; then Cali standing calmly at the trunk — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Cali standing calmly at the trunk — blink: eyelids half closed; then Cali standing calmly at the trunk — blink: eyes closed.
Fenja (three-quarter) – fixed design: fox girl, 10, fox ears and bushy fox tail, red braids, freckles, light green shirt, brown vest, berry pouch; core colours (keep exact, no drift): hair, ears and tail red #9E4C37 (tail tip white), skin #F1D0BD, shirt light green #C7C29D, vest brown #65463C, trousers #825846, berries orange #E8682A. Action: Fenja standing calmly at the trunk; then Fenja standing calmly at the trunk — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Fenja standing calmly at the trunk — blink: eyelids half closed; then Fenja standing calmly at the trunk — blink: eyes closed.
Broekk (three-quarter) – fixed design: stocky dwarf boy, 9, red hair and beard, mustard-yellow shirt, leather apron, black cauldron full of rowan berries (42); core colours (keep exact, no drift): hair and beard red #AA3E21, skin #F1C4A5, shirt mustard #C78D45, apron leather #775136, trousers #3D322B, cauldron black #3B3A35, berries orange #E8682A; apron with orange berry splashes (since shot 55). Action: Broekk standing calmly at the trunk; then Broekk standing calmly at the trunk — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Broekk standing calmly at the trunk — blink: eyelids half closed; then Broekk standing calmly at the trunk — blink: eyes closed.
Pip (three-quarter) – fixed design: smallest, 7, brown curls, pointed ears, barefoot with hairy feet, green shirt, brown shorts, big leather backpack with coloured bottles; his healing potions are ORANGE; core colours (keep exact, no drift): hair brown #956E56, skin #F0CCB5, shirt green #7F906A, shorts #5D4439, backpack leather #7F5B48, healing potion orange #E8682A. Action: Pip standing calmly at the trunk; then Pip standing calmly at the trunk — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Pip standing calmly at the trunk — blink: eyelids half closed; then Pip standing calmly at the trunk — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 85 · 6 s

*Plan:* 85 · 6 s · HG4 · SE2 · K Schwenk hoch + Blinzeln — Die Kamera steigt in die Krone, dort öffnen sich Selins orange Augen.

**Anhänge:** `assets/figuren/selin.jpg`, `assets/kulissen/vogelbeerbaum-nah_01_land.png`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 85, 6 seconds. Setting: camera tilts up into the crown of the Old Rowan, evening gold; match the attached background painting exactly.
Selin (front, hidden in leaves) – fixed design: dark elf girl, 11, lilac skin, white hair, orange-amber eyes, pointed ears, black hoodie with a scarf up to the nose (mouth always hidden); core colours (keep exact, no drift): skin lilac #A898A4, hair white #DED7D3, eyes orange-amber #C89556, hoodie and scarf black #2E3234, trousers #424649, berries orange #E8682A. Action: Selin hidden in the crown, eyes closed, only a dark shape among leaves; then Selin hidden in the crown, eyes closed, only a dark shape among leaves — breathing in: shoulders and chest rise about 2 px, otherwise identical; then Selin hidden in the crown, leaves around her stir in the wind; then Selin's eyes half open; then Selin's orange eyes open in the leaves — blink: eyelids half closed; then Selin's orange eyes open in the leaves — blink: eyes closed; then Selin's orange eyes open in the leaves; then Selin's orange eyes open in the leaves — breathing in: shoulders and chest rise about 2 px, otherwise identical.
Keep every character exactly as on the attached model sheet.
```

### Einstellung 86 · 4 s

*Plan:* 86 · 4 s · HG12 · SE2 nah · S — Standbild von Selins Augen. Gong. ENDE.

**Anhänge:** `assets/figuren/selin.jpg`

```
1990s Japanese TV anime, hand-drawn 2D cel animation. Clean dark plum ink outlines (#2A1E28), flat cel shading with one hard shadow tone, warm hand-painted watercolour backgrounds. Animated on twos (12 drawings per second, played at 24 fps), snappy key poses with holds, no floaty interpolation. Strictly 2D: no 3D render, no CGI look, no photorealism, no lens blur, no motion-blur smear, no morphing between poses. Characters keep the exact design, proportions and colours of the attached model sheet in every frame. Camera locked unless a move is stated. No text, no subtitles, no logos, no watermark. Silent clip (sound is added later).

Shot 86, 4 seconds. Setting: dark focus gradient, late afternoon turning golden toward evening, warm light from the upper left, long shadows to the right; match the attached background painting exactly.
Selin (extreme close-up of the eyes) – fixed design: dark elf girl, 11, lilac skin, white hair, orange-amber eyes, pointed ears, black hoodie with a scarf up to the nose (mouth always hidden); core colours (keep exact, no drift): skin lilac #A898A4, hair white #DED7D3, eyes orange-amber #C89556, hoodie and scarf black #2E3234, trousers #424649, berries orange #E8682A. Action: extreme close-up of Selin's glowing orange eyes, scarf below; then extreme close-up of Selin's glowing orange eyes, scarf below — breathing in: shoulders and chest rise about 2 px, otherwise identical; then extreme close-up of Selin's glowing orange eyes, scarf below — blink: eyelids half closed; then extreme close-up of Selin's glowing orange eyes, scarf below — blink: eyes closed.
Keep every character exactly as on the attached model sheet.
```
