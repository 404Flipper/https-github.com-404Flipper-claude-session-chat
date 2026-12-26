# Beerenkrieg Folge 1 – Ton-Plan für ElevenLabs (Geräusche, Atmo, Musik)
# Zeiten in Sekunden auf der Gesamtfassung (440,0 s), aus zeitleiste.json und aus Messungen:
#   Trefferzeiten der alten Tonspur (Einsätze) und Helligkeitssprünge im Bild (Explosionen, Blitze).
# Keine Stimmen. Unter den geplanten Sätzen tritt alles zurück (Satzlücken, Entscheidung des Nutzers).
# Stilangaben ohne Namen echter Komponisten: ElevenLabs lehnt solche Prompts ab, und wir übernehmen nur Handwerk.
import json

# ---------- Atmo-Flächen (geloopt, je Abschnitt; 1 s Überblendung) ----------
ATMO = {
    'wiese': ('Late summer meadow in the afternoon: soft wind through tall grass, gentle crickets, a few distant birds, calm and warm, no music', 30),
    'fels': ('Strong wind over a rocky ridge, gusts whistling past stones, a cloth banner flapping now and then, no music', 20),
    'graben': ('Rushing shallow stream over rocks, lively water, splashes, outdoors in summer, no music', 20),
    'rueckblende': ('Very soft warm summer breeze, faint bees, dreamy and distant, quiet, no music', 15),
    'abend': ('Quiet meadow after a game, light wind in leaves, sparse crickets, peaceful, slightly melancholic, no music', 30),
}
ATMO_SPUR = [  # (von, bis, Fläche, Pegel dB)
    (0, 11, 'wiese', -24), (11, 17, 'fels', -22), (17, 27, 'rueckblende', -26),
    (27, 120, 'wiese', -25), (120, 125, 'wiese', -20),  # 25: Max flüstert, zu hören ist nur Wind
    (125, 134, 'wiese', -25), (134, 136, 'fels', -18), (136, 212, 'wiese', -24),
    (212, 223, 'graben', -19), (223, 281, 'wiese', -24), (281, 363, 'wiese', -24),
    (363, 368, 'rueckblende', -26), (368, 405, 'wiese', -24), (405, 440, 'abend', -24),
]

# ---------- Geräusche: (Name, Prompt, Dauer s, [(Zeit, Pegel dB, Pan)]) ----------
SFX = [
    # Prolog
    ('trommel', 'Single huge war drum hit in a wide open field, deep boom with long natural tail, cinematic', 3, [(3.75, -8, 0)]),
    ('glitzer', 'Tiny magical sparkle, a bright glassy twinkle like sunlight glinting on a berry, delicate', 1.5, [(9.0, -20, -0.3), (9.5, -21, 0.1), (10.25, -20, 0.35)]),
    ('banner', 'A heavy cloth war banner snapping and flapping in a sudden gust of wind', 2.5, [(11.6, -16, -0.3), (13.9, -17, -0.2), (15.8, -16, -0.3)]),
    ('umhang', 'A wool cloak fluttering in a gust of wind, close, soft cloth movement', 2, [(17.2, -18, -0.3), (19.9, -18, -0.1)]),
    ('donner_fern', 'Distant thunder rumbling over hills, low and long, no rain', 4, [(21.75, -14, 0.2)]),
    ('donner_nah', 'Close thunder crack followed by a heavy rolling rumble, no rain, cinematic', 5, [(25.95, -9, 0.2)]),
    # Block 1
    ('herz', 'A single deep heavy heartbeat thump, cinematic, low and tense, close', 1.5, [(38.4, -10, 0), (42.8, -9, 0), (360.3, -10, 0), (361.3, -9, 0), (368.4, -13, 0)]),
    ('titel', 'Massive cinematic orchestral hit for an anime title card: full brass stab, timpani and big drum together, then a short ringing tail', 3, [(47.0, -7, 0)]),
    # Block 2
    ('beeren', 'Round berries being set down one by one in a row on a wooden board, soft small clicks', 3, [(51.0, -20, -0.1)]),
    ('flaeschchen', 'Small glass potion bottles clinking gently together in a leather bag', 1.5, [(62.0, -19, 0.2), (336.4, -18, 0.1)]),
    ('rute', 'A thin green wooden branch being bent slowly, creaking, then a soft spring snap of a twig trap', 2, [(66.5, -19, 0)]),
    ('ohren', 'A soft, sad, comedic descending whistle, short and gentle, cartoon droop', 1.5, [(75.6, -22, 0)]),
    ('schild', 'Knuckles knocking twice on a round wooden shield, solid and dull', 1, [(95.6, -18, 0.2)]),
    # Block 3
    ('kratzen', 'A wooden stick scratching lines into dry dusty ground, close', 3, [(110.6, -18, 0), (116.3, -17, 0)]),
    ('trommel_kurz', 'One war drum hit that is cut off abruptly, muted immediately by a hand, no tail', 1, [(118.4, -10, 0)]),
    ('windstoss', 'A long gust of wind rising and falling through tall grass and leaves, close', 5, [(120.2, -14, -0.4), (400.0, -15, -0.5)]),
    ('glimmen', 'An eerie soft magical shimmer, a quiet glowing tone that swells and fades, mysterious', 2, [(125.8, -19, 0.3), (433.3, -18, 0)]),
    ('armschwung', 'A fast arm swing whoosh through the air, sharp and short', 1, [(129.6, -15, 0.2)]),
    ('blitz', 'Sharp lightning crack with an immediate thunder clap and rumble, close, no rain', 3, [(134.29, -8, 0.3)]),
    ('farn', 'Someone leaping out of ferns, leaves rustling, then landing lightly on a stone', 2, [(136.8, -17, -0.2), (281.4, -16, 0)]),
    ('fahrrad', 'A bicycle rolling past behind a hedge, freewheel ticking, a single soft chain rattle, quiet suburban', 2, [(161.0, -18, 0.4)]),
    # Block 4
    ('kessel_tragen', 'Footsteps on grass while a heavy iron kettle clanks softly on someone’s shoulder', 5, [(163.0, -18, 0.2)]),
    ('marsch', 'A small group of children walking together through a meadow, steady footsteps on grass, light gear rattling', 5, [(168.0, -19, 0.3)]),
    ('gras_sprung', 'Someone bounding quickly through tall dry grass, rustling swishes', 4, [(173.0, -18, -0.2)]),
    ('rucksack', 'A child running on grass with a big backpack bouncing, small glass bottles jingling inside', 5, [(177.0, -18, 0.2)]),
    ('kessel_ab', 'A heavy iron kettle set down between tree roots, deep metallic thunk and settle', 1.5, [(193.4, -16, 0)]),
    # Block 5
    ('waten', 'Heavy footsteps wading through rushing water, a wooden shield pushing through the current, splashes', 3, [(218.0, -14, 0)]),
    ('steine', 'Light quick hops from stone to stone across a stream, small splashes', 2, [(221.0, -16, 0.2)]),
    ('ohrzucken', 'A tiny quick flick, like a fox ear twitching, soft', 0.6, [(223.6, -22, -0.2)]),
    ('ziiing', 'Anime focus sting: a bright metallic ziiing that rings out, sharp eyes locking on target', 1.5, [(232.2, -10, 0)]),
    ('wurf_zeitlupe', 'Slow motion throw: a deep, stretched whoosh of an arm swinging, cinematic and heavy', 3, [(238.0, -12, -0.2)]),
    ('leuchtspur', 'A glowing magical projectile streaking across a meadow, bright whooshing trail that passes by', 4, [(242.0, -12, -0.4)]),
    ('aufprall_schild', 'A berry smashing hard against a wooden shield: solid thud with a juicy splat', 1.5, [(248.0, -8, 0.2)]),
    ('furchen', 'Feet sliding backwards through soft dirt, scraping two furrows, a grunt-free effort sound', 2, [(251.0, -14, 0.2)]),
    ('zuendschnur', 'A fuse hissing and crackling as it burns, close and tense', 5, [(262.5, -12, 0)]),
    ('rotation', 'An object spinning fast as it flies toward the listener, rotating whirr growing louder', 5, [(268.0, -12, 0)]),
    ('explosion', 'Big cartoon-safe explosion of a berry bomb: deep boom, wet burst, debris and leaves falling afterwards, cinematic', 5, [(273.3, -5, 0), (377.5, -6, 0)]),
    ('druckwelle', 'A shockwave rushing outward, a huge whoosh flattening tall grass in a ring', 3, [(278.0, -11, 0), (381.0, -12, 0)]),
    # Block 6
    ('rennen', 'Quick crouched running footsteps on grass and a slope, light breathing-free', 4, [(295.0, -17, 0.3)]),
    ('geroell', 'Loose rocks and gravel sliding down a slope like a small avalanche, a piece of bark scraping as it surfs', 3, [(299.0, -12, 0.2)]),
    ('wurf', 'A fast overhand throw whoosh, sharp', 1.5, [(308.6, -12, -0.2), (373.8, -12, 0.2)]),
    ('spur_steine', 'A glowing projectile whooshing through falling stones, small rock ticks around it', 2, [(314.0, -13, 0.2)]),
    ('treffer_brille', 'A soft berry hitting glasses with a wet splat, light and comic', 1, [(317.0, -12, 0.2)]),
    ('plumpsen', 'A child sitting down hard on grass, soft bump', 1, [(318.8, -15, 0.2)]),
    ('heben', 'Someone big lifting a child onto his shoulder, cloth rustling and a soft effort shuffle', 2, [(340.4, -18, 0)]),
    # Block 7
    ('rueckblende_ein', 'A soft magical transition swell into a memory, gentle airy whoosh with a faint chime', 1.5, [(362.6, -17, 0)]),
    ('rollen', 'A body rolling over on grass and coming up on one knee, rustling impacts', 3, [(381.5, -15, -0.2)]),
    ('abzug', 'Footsteps of a small group walking away into the distance on grass, receding', 6, [(384.0, -20, 0.4)]),
    # Block 8
    ('fass', 'Fingers tapping slowly on a wooden barrel, dull hollow taps', 2, [(414.9, -18, 0.2)]),
    ('krone', 'Leaves rustling high in a tree crown, branches swaying, rising perspective', 6, [(430.0, -18, 0)]),
    ('gong', 'One deep temple gong strike with a long shimmering decay', 6, [(436.2, -7, 0)]),
]

# ---------- Musik: Stücke mit Kompositionsplan (Abschnitte in Sekunden) ----------
BASIS_POS = ['orchestral fantasy anime score', '1990s anime soundtrack', 'cinematic', 'live orchestra', 'D dorian', 'instrumental']
BASIS_NEG = ['vocals with lyrics', 'rap', 'electronic dance beat', 'pop', 'rock drum kit', 'guitar solo']
MUSIK = [  # (Name, Start, [(Dauer, Abschnittstext, eigene Stile)], Pegel dB, harter Schluss bei)
    ('m_prolog', 0.0, [
        (11, '[Intro] Solo wooden flute melody over harp arpeggios and a warm string pad, golden late-summer light, nostalgic, calm', ['wooden flute', 'harp', 'warm strings']),
        (11, '[Build] Low string pedal tone with soft tremolo, distant taiko drums, tension rising slowly', ['low strings', 'tremolo', 'distant taiko']),
        (5, '[Swell] Deep brass swell and wordless low choir, dark and grand, then fading', ['low brass', 'wordless choir', 'swell']),
    ], -18, None),
    ('m_b01', 27.0, [
        (10, '[Intro] Sparse solo cello, sad and quiet, two brothers who became enemies', ['solo cello', 'melancholic', 'sparse']),
        (9, '[Tension] Low string drone with a slow pulse like a heartbeat, tension building, ends abruptly', ['low strings drone', 'slow pulse', 'tense']),
    ], -19, 46.0),
    ('m_b02', 50.0, [
        (29, '[Camp] Light playful pizzicato strings and flute, children preparing for a game, warm and cozy afternoon', ['pizzicato strings', 'flute', 'playful', 'warm']),
        (16, '[Wistful] Gentle melancholic flute and soft strings, missing an old friend', ['flute', 'soft strings', 'wistful']),
        (15, '[Shadow] Dark mysterious low strings and a faint shimmer, someone hiding in the shadows', ['low strings', 'mysterious', 'dark shimmer']),
    ], -20, None),
    ('m_b03a', 110.0, [
        (9, '[Plan] Quiet tense muted string ostinato, plotting a strategy, low and secretive', ['muted strings ostinato', 'tense', 'secretive']),
    ], -20, 118.4),
    ('m_b03b', 125.0, [
        (4, '[Eyes] Eerie high string harmonics shimmer, mysterious', ['string harmonics', 'eerie']),
        (7, '[Battle call] Pounding taiko drums and a heroic brass call, the army charges', ['taiko drums', 'brass fanfare', 'epic']),
        (25, '[Hurry] Urgent driving string ostinato with light percussion, determination, steady build', ['driving strings ostinato', 'percussion', 'determined']),
    ], -19, 161.0),
    ('m_b04', 163.0, [
        (19, '[March] Adventurous light march with snare drum, strings and horns, setting out across the meadow', ['snare march', 'horns', 'adventurous strings']),
        (25, '[Positions] Confident restrained heroic theme, quiet under talking, warm horns and strings', ['warm horns', 'restrained', 'heroic']),
        (5, '[Enemy] Ominous low brass and timpani roll, the enemy appears in the distance', ['low brass', 'timpani roll', 'ominous']),
    ], -20, None),
    ('m_b05', 212.0, [
        (20, '[Approach] Battle tension: steady taiko pulse and low string ostinato, enemies crossing a river', ['taiko pulse', 'low string ostinato', 'battle tension']),
        (15, '[Slow motion] Suspended ethereal strings and wordless choir, time slowed down, breathless', ['ethereal strings', 'wordless choir', 'suspended']),
        (15, '[Taunt] Tense staccato strings back and forth, a rival taunting', ['staccato strings', 'tense', 'playful menace']),
        (11, '[Build] Crescendo with rising strings, timpani and brass, building to a huge impact', ['crescendo', 'timpani', 'rising brass']),
    ], -18, 273.3),
    ('m_b06', 281.0, [
        (14, '[Relief] Light comic pizzicato and woodwinds, a quick funny moment after the blast', ['pizzicato', 'woodwinds', 'comic']),
        (21, '[Chase] Fast action strings and percussion, a chase down a rocky slope', ['fast strings', 'action percussion', 'chase']),
        (5, '[Hit] A short sting and then the music drops away', ['sting', 'drop']),
        (24, '[Sad] Tender sad solo piano and soft strings, a child crying, friends helping', ['solo piano', 'soft strings', 'tender', 'sad']),
        (5, '[Regret] Low quiet strings, regret', ['low strings', 'regret']),
    ], -19, None),
    ('m_b07a', 350.0, [
        (13, '[Standoff] Tense sustained strings with a low drum like a heartbeat, a standoff between brothers', ['sustained strings', 'low drum', 'standoff']),
        (5, '[Memory] Warm nostalgic flute and music box melody, a happy summer memory, hazy', ['music box', 'flute', 'nostalgic']),
        (10, '[Doubt] Rising dissonant strings, doubt and hesitation, building tension', ['dissonant strings', 'rising', 'hesitation']),
    ], -19, 377.5),
    ('m_b07b', 381.0, [
        (9, '[Retreat] War drums receding into the distance, proud and slow', ['war drums', 'receding', 'proud']),
        (15, '[Question] Melancholic quiet strings and a lonely flute, an unanswered question, unresolved', ['lonely flute', 'quiet strings', 'unresolved']),
    ], -20, None),
    ('m_b08', 405.0, [
        (20, '[Aftermath] Quiet reflective solo flute with soft strings, the game is over for today', ['solo flute', 'soft strings', 'reflective']),
        (5, '[Resolve] Warm gentle resolve, the main theme in horns, holding the tree', ['warm horns', 'main theme', 'resolve']),
        (6, '[Omen] Mysterious rising shimmer and an ominous low drone, eyes opening in the dark', ['rising shimmer', 'ominous drone', 'mysterious']),
    ], -19, 436.2),
]

if __name__ == '__main__':
    out = {'atmo': {k: {'prompt': p, 'dauer': d} for k, (p, d) in ATMO.items()},
           'atmo_spur': [dict(zip(('von', 'bis', 'flaeche', 'db'), a)) for a in ATMO_SPUR],
           'sfx': [{'name': n, 'prompt': p, 'dauer': d, 'einsaetze': [dict(zip(('t', 'db', 'pan'), e)) for e in ev]} for n, p, d, ev in SFX],
           'musik': [{'name': n, 'start': s, 'abschnitte': [{'dauer': d, 'text': t, 'stile': st} for d, t, st in ab], 'db': db, 'schluss': sl} for n, s, ab, db, sl in MUSIK],
           'basis_pos': BASIS_POS, 'basis_neg': BASIS_NEG}
    json.dump(out, open('plan.json', 'w'), ensure_ascii=False, indent=1)
    print(len(SFX), 'Geräusche,', sum(len(e[3]) for e in SFX), 'Einsätze,', len(MUSIK), 'Musikstücke,', len(ATMO), 'Atmo-Flächen')
