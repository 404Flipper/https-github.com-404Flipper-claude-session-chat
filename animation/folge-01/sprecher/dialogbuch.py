#!/usr/bin/env python3
"""Dialogbuch Folge 1 (Teil 1 des Sprecherpakets) aus den v12-Timecodes des Studios.

Eingaben (unter quellen/, unverändert übernommen):
  F01_timecodes_v12.csv        Studio, claude/beerenkrieg-studio 35924fd
  referenz-untertitel-v12.csv  Kontrolle, Figur und Off je Zeile
  F01_mund_sichtbar_v12.csv    Studio 8439906, Bildlage je Zeile (O/F/P)
Ausgaben: F01_dialogbuch_v12.csv, DIALOGBUCH-F01.md, pruefung-dialogbuch.txt
"""
import csv, re, os, sys

HIER = os.path.dirname(os.path.abspath(__file__))
Q = os.path.join(HIER, 'quellen')
FPS = 24

# Modus: Erzähler (Prolog, Off) · Bild (Figur im Bild; Mund verdeckt, von hinten
# oder geschlossen; eng am Untertitel ±0,2 s, Mund wird nach der Aufnahme animiert) · Off (Figur nicht im Bild, hörbar gesprochen) ·
# Gedanke (innere Stimme, nah am Mikrofon, nicht gespielt laut).
# Regie: Emotion · Lautstärke · Tempo.
REGIE = {
 'P00-001': ('Erzähler', 'ruhig, sachlich, wie ein Geheimnis eröffnen · leise bis mittel · langsam, Punkt nach „Baum“ halten'),
 'P00-002': ('Erzähler', 'rückblickend, selbstsicher, kein Kommandoton · mittel · ruhig'),
 'P00-003': ('Erzähler', 'nüchtern, leise Bitterkeit · leise · langsam, „nichts“ fallen lassen'),
 'P00-004': ('Erzähler', 'erinnernd, ein Hauch Wehmut auf „Früher“ · leise · langsam'),
 'P00-005': ('Erzähler', 'Stolz mit Rest Wehmut, kleine Pause nach „Meine Armee.“ · mittel · ruhig, zweiter Satz wärmer'),
 'B01-001': ('Bild', 'verletzt, aber beherrscht; Gegenschnitt-Monolog zu Max (getrennte Orte) · leise · langsam, „Einfach so.“ nachgeschoben; im Bild nur Calis Hand'),
 'B01-002': ('Gedanke', 'trotzig-gleichgültig gespielt, darunter schlechtes Gewissen · leise, nah · ruhig; Max im Bild, Mund zu (Abnahme Mundliste: Gedanke)'),
 'B01-003': ('Bild', 'kalt entschlossen, Wut unterdrückt · leise · langsam, jedes Wort gesetzt'),
 'B01-004': ('Bild', 'Antwort auf Cali, halb Trotz, halb Grinsen · leise · langsam, Spiegel zu B01-003'),
 'B02-001': ('Bild', 'zufrieden, nüchtern, zählt wie ein Buchhalter · mittel · bedächtig, Punkt hinter jedem Satz'),
 'B02-002': ('Bild', 'unzufrieden, knapp, Anführer-Ernst · mittel · zügig'),
 'B02-003': ('Bild', 'stolz, strahlend · mittel bis laut · eifrig-schnell'),
 'B02-004': ('Bild', 'begeistert, kaum zu bremsen, will Max beeindrucken · laut · schnell, „Drei Stück!“ hinterhergerufen'),
 'B02-005': ('Bild', 'beiläufige Bestätigung, nicht beeindruckt · leise · kurz, geschlossener Mund („Mhm“)'),
 'B02-006': ('Bild', 'hoffnungsvoll, etwas schüchtern · leise bis mittel · zögernd, Pause nach „Cali?“'),
 'B02-007': ('Bild', 'ruhige Gewissheit, kein Lob · mittel · knapp; Cali steht im Bild, Mund im Kapuzenschatten'),
 'B02-008': ('Bild', 'leise traurig, vermisst den alten Max · leise · langsam'),
 'B02-009': ('Off', 'ein Wort, abschließend, leise Bitterkeit · leise · kurz, kein Nachdruck'),
 'B02-010': ('Gedanke', 'warm, fast zärtlich über Grimm · leise, nah · ruhig'),
 'B02-011': ('Bild', 'brummige Zustimmung, freundlich · leise · kurz, geschlossener Mund („Hm“)'),
 'B02-012': ('Bild', 'kühl-amüsiert, wissend · leise, gedämpft durch Schal · ruhig'),
 'B02-013': ('Bild', 'lässig-großspurig, will vor Selin cool wirken · mittel · zügig, „Der Kleine“ mit Spott'),
 'B03-001': ('Off', 'Plan erklären, konzentriert, Anführer · mittel · zügig, sachlich'),
 'B03-002': ('Off', 'verschwörerisch, bricht ab · leise · langsamer werdend, Satz offen lassen'),
 'B03-003': ('Bild', 'Schlachtruf, voll und mitreißend, Kind mit großem Pathos · laut (gerufen) · kräftig, kurz'),
 'B03-004': ('Bild', 'Alarmruf im Sprung, atemlos · laut (gerufen) · schnell'),
 'B03-005': ('Bild', 'Meldung an Cali, wach, noch außer Atem · mittel · zügig'),
 'B03-006': ('Bild', 'entschlossen, ruhig · mittel · knapp'),
 'B03-007': ('Bild', 'skeptisch, frech · mittel · zügig, zwei Fragen'),
 'B03-008': ('Bild', 'trotzig, fest · mittel · knapp, Betonung auf „Gerade“'),
 'B04-001': ('Off', 'trocken, gemütlich-entschlossen, Ruf an die Gruppe · mittel · ein Wort, ruhig; wird als Off-Ruf ans Ende von 033 vorgezogen'),
 'B04-002': ('Gedanke', 'zufrieden, fair-spielerisch · leise, nah · ruhig'),
 'B04-003': ('Bild', 'außer Atem, ängstlich zurückgelassen · laut (gerufen) · im Lauf, hechelnd'),
 'B04-004': ('Off', 'leiser Triumph · leise · ein Wort, kurz'),
 'B04-005': ('Gedanke', 'konzentriert, kühl zählend · leise, nah · langsam, Parallelbau betonen'),
 'B04-006': ('Bild', 'streng, Regelmensch · mittel · bedächtig'),
 'B04-007': ('Bild', 'Posten verteilen, ruhig und klar · mittel · zügig, drei kurze Befehle'),
 'B04-008': ('Bild', 'grinsend, angeberisch-lässig · mittel · locker'),
 'B04-009': ('Gedanke', 'ärgerlich und heimlich stolz auf Cali · leise, nah · langsam, „Natürlich“ seufzend'),
 'B05-001': ('Bild', 'misstrauisch, Ohren gespitzt · leise bis mittel · zügig, Frage offen'),
 'B05-002': ('Bild', 'kalt fokussiert · mittel · knapp'),
 'B05-003': ('Bild', 'spöttisch-provozierend, gerufen · laut · zügig'),
 'B05-004': ('Gedanke', 'Anerkennung, die er nicht laut sagt; Grinsen · leise, nah · ruhig'),
 'B06-001': ('Off', 'triumphierend, frech, nah und direkt, kein Fernruf · laut (gerufen) · kurz; im Bild, Mund verdeckt (Arm), frei sprechen; Einsatz 0,4 s später'),
 'B06-002': ('Bild', 'ängstlich, gedämpft unter dem Rucksack · leise, gedämpft (unter Decke o. Ä. aufnehmen oder in der Mischung dämpfen) · zögernd'),
 'B06-003': ('Bild', 'trocken, stur · mittel · bedächtig, Punkt hinter jedem Satz'),
 'B06-004': ('Gedanke', 'Sorge hinter Spott · leise, nah · ruhig, „Natürlich“ seufzend'),
 'B06-005': ('Bild', 'Warnruf, dringend · laut (gerufen) · schnell'),
 'B06-006': ('Bild', 'Schreck beim Treffer und Sturz · laut · kurz, abfallend'),
 'B06-007': ('Bild', 'weinerlich, kleinlaut, tut dramatisch · leise · langsam, verklingend'),
 'B06-008': ('Bild', 'erschrocken-mitfühlend, flüsternd · leise · zögernd'),
 'B06-009': ('Bild', 'streng, endgültig, unsicher darunter · mittel · bedächtig, „Regel.“ als Schlusspunkt'),
 'B06-010': ('Off', 'sanft, beschützend · leise · langsam; Off am Ende von 066, Grimm erreicht Toni außerhalb des Bildes; 067 stumm'),
 'B06-011': ('Gedanke', 'Schuldgefühl, ehrlich · leise, nah · langsam, mit Pause zwischen den Sätzen'),
 'B07-001': ('Bild', 'Herausforderung, Arme offen, halb Spott, halb Hoffnung · laut (gerufen über die Wiese) · kräftig'),
 'B07-002': ('Gedanke', 'drängend, bittend, fast flüsternd · leise, nah · ruhig'),
 'B07-003': ('Gedanke', 'Erinnerung, weich, verwaschen wie das Bild · leise, nah · langsam'),
 'B07-004': ('Gedanke', 'enttäuscht, überspielt mit Grinsen · leise, nah · kurz; im Bild grinst Max mit geschlossenem Mund, Synchro-Prüffall (siehe Hinweise)'),
 'B07-005': ('Off', 'großspurig, Abschiedsruf über die Schulter · laut (gerufen) · kräftig; setzt ein, wenn Max aus dem Bild ist, Off über den Schnitt 076/077'),
 'B07-006': ('Gedanke', 'ruhige Zuversicht, Bruderstolz · leise, nah · langsam, „Aber bald.“ mit kleinem Lächeln'),
 'B07-007': ('Bild', 'leise, ernst, keine Anklage · leise · ruhig'),
 'B07-008': ('Bild', 'Ausrede, kaum hörbar unsicher, nach kurzer Pause · leise · langsam, Atem vor „Der“'),
 'B08-001': ('Bild', 'enttäuscht, kleinlaut · leise · langsam'),
 'B08-002': ('Bild', 'beiläufig-trocken, verschweigt das Lob · mittel · knapp; Max von hinten, halb gedreht'),
 'B08-003': ('Gedanke', 'ärgert sich über sich selbst, weich · leise, nah · ruhig, „Gut gemacht.“ fast zärtlich'),
 'B08-004': ('Gedanke', 'ruhiger Stolz, Abschluss der Folge · leise bis mittel, nah · langsam, getragen'),
}

# Abnahme Mundliste der Kontrolle (claude/beerenkrieg-kontrolle be08d92): diese Zeilen
# verstoßen im Bild gegen die Synchro-Regel und werden Off bzw. Gedanke.
ABNAHME_OFF = {'B01-002', 'B04-001', 'B06-001', 'B06-010', 'B07-005'}
# Vom Studio danach verschoben (35924fd); die Referenz der Kontrolle hat noch die alten Zeiten.
VERSCHOBEN = {'B04-001', 'B06-001', 'B06-010', 'B07-005', 'B07-006'}

VOKAL = 'aeiouyäöü'
DIPH = ('äu', 'eu', 'ei', 'ai', 'au', 'ie')
def silben(text):
    n = 0
    for w in re.findall(r"[A-Za-zÄÖÜäöüß’']+", text):
        wl = w.lower().replace('’', '').replace("'", '')
        if re.fullmatch(r'm?h+m+|hm', wl):  # Mhm, Hm
            n += 2 if wl.startswith('mh') else 1
            continue
        for d in DIPH: wl = wl.replace(d, '#')
        k = len(re.findall(r'#|a+|e+|i+|o+|u+|y|ä|ö|ü', wl))
        n += max(k, 1)
    return n

# Einzelwortprüfung des Zählers (Ziel: richtige deutsche Silbenzahl)
for w, s in [('Zweiundvierzig', 4), ('Munition', 4), ('Armee', 2), ('Heiltränke', 3), ('Mhm', 2),
             ('Waaah', 1), ('Dunkelelfe', 4), ('Büschel', 2), ('beigebracht', 3), ('Treffer', 2), ('Zeig’s', 1)]:
    assert silben(w) == s, (w, silben(w), s)

def tc_bild(tc):
    h, m, s, f = map(int, tc.split(':'))
    return ((h * 60 + m) * 60 + s) * FPS + f

def main():
    tc = list(csv.DictReader(open(os.path.join(Q, 'F01_timecodes_v12.csv'), encoding='utf-8')))
    ref = list(csv.DictReader(open(os.path.join(Q, 'referenz-untertitel-v12.csv'), encoding='utf-8'), delimiter=';'))
    mund = {r['zeilen_id']: r for r in csv.DictReader(open(os.path.join(Q, 'F01_mund_sichtbar_v12.csv'), encoding='utf-8'))}
    assert len(tc) == len(ref) == 66, (len(tc), len(ref))
    zeilen, fehler, warn = [], [], []
    for t, r in zip(tc, ref):
        zid = t['zeilen_id']
        if t['text'] != r['Text']: fehler.append(f'{zid}: Text weicht von Referenz ab: {t["text"]!r} / {r["Text"]!r}')
        if zid not in VERSCHOBEN and abs(float(t['ein_s']) - float(r['Ein_s'])) > 2 / FPS + 0.05:  # Referenz auf 0,1 s gerundet
            fehler.append(f'{zid}: Ein {t["ein_s"]} gegen Referenz {r["Ein_s"]}')
        if tc_bild(t['ein_tc']) != int(t['ein_bild']) or tc_bild(t['aus_tc']) != int(t['aus_bild']):
            fehler.append(f'{zid}: TC und Bildnummer passen nicht zusammen')
        modus, regie = REGIE[zid]
        ref_off = r['Off/gedämpft'] == 'Off' or zid in ABNAHME_OFF
        if ref_off == (modus == 'Bild'):
            fehler.append(f'{zid}: Referenz {"Off" if ref_off else "im Bild"}, Dialogbuch {modus}')
        syl = silben(t['text'])
        dauer = float(t['dauer_s'])
        sps = syl / dauer
        if sps > 6: warn.append(f'{zid}: {sps:.1f} Silben/s > 6')
        zeilen.append({
            'zeilen_id': zid, 'block': t['block'], 'einstellung': t['einstellung'],
            'ein_tc': t['ein_tc'], 'aus_tc': t['aus_tc'], 'ein_s': t['ein_s'], 'aus_s': t['aus_s'],
            'figur': r['Figur'], 'modus': modus, 'bildlage': mund[zid]['kategorie'],
            'im_bild': mund[zid]['im_bild'], 'text': t['text'], 'regie': regie,
            'fenster_s': f'{dauer:.3f}', 'silben': syl, 'silben_je_s': f'{sps:.1f}',
            'sprechlaenge_s': f'{syl / 4.5:.1f}',
        })
    ids = [z['zeilen_id'] for z in zeilen]
    assert len(set(ids)) == 66
    for z in ids:
        if not re.fullmatch(r'(P00|B0[1-8])-\d{3}', z): fehler.append(f'{z}: ID-Schema')
    assert set(REGIE) == set(ids)

    felder = list(zeilen[0])
    with open(os.path.join(HIER, 'F01_dialogbuch_v12.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, felder); w.writeheader(); w.writerows(zeilen)

    # Zusammenfassung je Figur
    figuren = {}
    for z in zeilen:
        d = figuren.setdefault(z['figur'], {'n': 0, 'syl': 0, 'fenster': 0.0, 'modi': {}})
        d['n'] += 1; d['syl'] += z['silben']; d['fenster'] += float(z['fenster_s'])
        d['modi'][z['modus']] = d['modi'].get(z['modus'], 0) + 1

    md = []
    md.append('# Beerenkrieg – Folge 1: Dialogbuch (v12)\n')
    md.append('Teil 1 des Sprecherpakets (`AUFTRAG-sprecherpaket.md`). Erstellt von der ElevenLabs-Abteilung aus den Timecodes des Studios '
              '(`claude/beerenkrieg-studio` 35924fd, Gesamtfassung v12 5b67c0f mit den Synchro-Korrekturen für v13) und der Figurenzuordnung der Kontrolle '
              '(`referenz-untertitel-v12.csv`). Maschinenlesbar: `F01_dialogbuch_v12.csv`. Erzeugt mit `dialogbuch.py`, Prüfprotokoll `pruefung-dialogbuch.txt`.\n')
    md.append('## Grundregeln für die Aufnahme\n')
    md.append('- **Kinder, die Krieger spielen.** Alle Figuren sind echte Kinder (7–12) an Max\' Geburtstag. Gespielt wird mit kindlichem Ernst und Pathos. '
              'Keine Monster-, Ork-, Bären- oder Elfenstimmen, keine verstellten Erwachsenenstimmen. Max und Cali sind leibliche Brüder.\n'
              '- **Münder:** Münder in der Bildvorlage noch geschlossen; in der Endfassung nach den Aufnahmen animiert. '
              'Bild-Zeilen eng am Untertitel (±0,2 s) und deutlich artikuliert; Off, Gedanke und Erzähler frei im Fenster, ohne Mundanimation. '
              '*(Entscheidung Sir, 30.12.)*\n'
              '- **Modus:** *Bild* = Figur im Bild, aber von hinten, im Profil mit geschlossenem Mund oder verdeckt; normal gesprochen. '
              '*Off* = Figur nicht im Bild (oder Mund nicht zu sehen), hörbar gesprochen. '
              '*Gedanke* = innere Stimme: leiser, nah am Mikrofon, nicht laut gespielt. '
              '*Erzähler* = Prolog, beide Brüder aus dem Off, rückblickend.\n'
              '- **Regie** steht als *Emotion · Lautstärke · Tempo*.\n'
              '- **Länge:** *Fenster* = Ein bis Aus laut Untertitel. *Silben/s* = Silben ÷ Fenster (Grenze 6). '
              '*Sprechlänge* = Silben ÷ 4,5 (ruhiges Kindertempo), eine Schätzung als Orientierung.\n'
              '- **Bildlage** (Studio, Mundliste): O = Off/verdeckt, F = Figur klein oder fern, P = Figur spricht im Bild, Mund wird nach der Aufnahme animiert.\n'
              '- Zeitbasis 24 fps, nicht drop-frame, TC ab 00:00:00:00. Folge 1 = 10 516 Bilder = 00:07:18:04.\n')
    md.append('## Übersicht je Figur\n')
    md.append('| Figur | Zeilen | Bild | Off | Gedanke | Erzähler | Silben | Fenster gesamt | Sprechlänge ca. |')
    md.append('|---|---|---|---|---|---|---|---|---|')
    for fig in sorted(figuren, key=lambda k: -figuren[k]['n']):
        d = figuren[fig]; m = d['modi']
        md.append(f"| {fig} | {d['n']} | {m.get('Bild',0)} | {m.get('Off',0)} | {m.get('Gedanke',0)} | {m.get('Erzähler',0)} | {d['syl']} | {d['fenster']:.1f} s | {d['syl']/4.5:.0f} s |")
    md.append(f"| **Summe** | **{len(zeilen)}** | | | | | **{sum(d['syl'] for d in figuren.values())}** | **{sum(d['fenster'] for d in figuren.values()):.1f} s** | |\n")

    md.append('## Hinweise an Studio und Kontrolle (Synchro-Regel)\n')
    pf = [z for z in zeilen if z['bildlage'] == 'P']
    md.append(f'Die Mundliste des Studios führt {len(pf)} Zeilen mit Bildlage P (Figur spricht im Bild, Mundanimation nach der Aufnahme). In der Bildvorlage sind alle Münder geschlossen; die Mundanimation folgt nach den Aufnahmen. '
              'Die folgende Zuordnung zu Bild, Off und Gedanke stammt aus der Abnahme der Kontrolle und bleibt unverändert. Max spricht nur von hinten, hinter dem Schild oder klein im Hintergrund, bis zur Endfassung; danach darf Max im Bild mit bewegtem Mund sprechen (Entscheidung Sir 30.12., Koordination bba78d4).\n')
    md.append('Die Kontrolle hat die Prüffälle im Bild geprüft (`kontrolle/sprecherpaket/abnahme-mundliste.md`, be08d92). '
              'Fünf Zeilen verstoßen gegen die Regel und sind hier als Off bzw. Gedanke geführt:\n')
    md.append('| Zeile | Einst. | Figur | Befund | im Dialogbuch | Timecode |')
    md.append('|---|---|---|---|---|---|')
    md.append('| B01-002 | 007 | Max | Max halbnah im Bild | Gedanke | unverändert |')
    md.append('| B04-001 | 034 | Brökk | Mund sichtbar | Off-Ruf am Ende von 033 | 00:02:41:12–00:02:42:22 |')
    md.append('| B06-001 | 056 | Fenja | erste 0,4 s Mund sichtbar | Off, Einsatz 0,4 s später | 00:04:42:08–00:04:44:07 |')
    md.append('| B06-010 | 067 | Grimm | Gesicht frontal | Off am Ende von 066, 067 stumm | 00:05:37:14–00:05:39:10 |')
    md.append('| B07-005 | 076 | Max | Max mittelgroß im Profil | Off über den Schnitt 076/077 | 00:06:26:13–00:06:29:08 |')
    md.append('')
    md.append('Außerdem als Gedanke geführt: B06-004 (059, Max nicht im Bild) und B07-004 (074, Max grinst mit geschlossenem Mund; laut Kontrolle bleibt er zu). '
              'Die Timecodes stammen aus der korrigierten Datei des Studios (35924fd); dadurch rückt auch B07-006 auf 00:06:29:13–00:06:33:03. Die Bildvorlage folgt mit der Gesamtfassung v13.\n')
    md.append('Die Zeilen mit Bildlage P hat die Kontrolle bestätigt. Sie sind Bild-Zeilen: eng am Untertitel sprechen, deutlich artikuliert.\n')
    for z in pf:
        md.append(f"- {z['zeilen_id']} ({z['figur']}, Einst. {z['einstellung']}): {z['im_bild']} – **{mund[z['zeilen_id']].get('status', '')}**")
    md.append('')

    md.append('## Dialogbuch\n')
    block_alt = None
    for z in zeilen:
        if z['zeilen_id'][:3] != block_alt:
            block_alt = z['zeilen_id'][:3]
            titel = 'Prolog' if block_alt == 'P00' else f'Block {block_alt[1:]}'
            md.append(f'\n### {titel}\n')
            md.append('| ID | Einst. | Ein | Aus | Figur | Modus | Text | Regie | Fenster | Silben | Silben/s |')
            md.append('|---|---|---|---|---|---|---|---|---|---|---|')
        md.append(f"| {z['zeilen_id']} | {z['einstellung']} | {z['ein_tc']} | {z['aus_tc']} | {z['figur']} | {z['modus']} | {z['text']} | {z['regie']} | {float(z['fenster_s']):.2f} s | {z['silben']} | {z['silben_je_s']} |")
    md.append('\n## Wildtracks (ohne Zeilen-ID, je Figur)\n')
    md.append('Nicht im Untertitel, aber im Bild hörbar: Ausholen und Wurf (Max, Cali), Hechtsprung und Aufprall (Cali), Absprung und Landung (Fenja), '
              'Hecheln und Ducken (Pip), Kessel heben und absetzen (Brökk), Kichern (Toni, Einst. 014) und Schniefen (Toni, nach 063), '
              'Stoß gegen den Schild und Heben (Grimm), Flüstern ohne Worte (Max zu Selin, Einst. 025, nur Wind hörbar), leiser Atem (Selin). '
              'Die genaue Liste gehört in die technischen Vorgaben (Teil 7).\n')
    open(os.path.join(HIER, 'DIALOGBUCH-F01.md'), 'w', encoding='utf-8').write('\n'.join(md))

    prot = [f'Prüfung Dialogbuch v12: {len(zeilen)} Zeilen']
    prot.append(f'D1 Text wortgleich zur Referenz: {"ok" if not [e for e in fehler if "Text" in e] else "FEHLER"}')
    prot.append(f'D2 Ein-Zeit gegen Referenz (±2 Bilder, Referenz auf 0,1 s gerundet) und TC/Bildnummer: {"ok" if not [e for e in fehler if "Ein " in e or "TC" in e] else "FEHLER"}')
    prot.append(f'D3 IDs eindeutig, Schema: {"ok" if not [e for e in fehler if "Schema" in e] else "FEHLER"}')
    prot.append(f'D4 Figur je Zeile aus Referenz übernommen: ok')
    prot.append(f'D5 Modus gegen Off der Referenz: {"ok" if not [e for e in fehler if "Off" in e] else "FEHLER"}; Bildlage P: {len(pf)}, davon nicht als konform bestätigt: {len([z for z in pf if not mund[z['zeilen_id']].get('status', '').startswith('konform')])}')
    prot.append(f'D6 Silben/s ≤ 6: {"ok" if not warn else "WARNUNG"}; Maximum {max(float(z["silben_je_s"]) for z in zeilen):.1f} '
                f'({max(zeilen, key=lambda z: float(z["silben_je_s"]))["zeilen_id"]})')
    prot += fehler + warn
    open(os.path.join(HIER, 'pruefung-dialogbuch.txt'), 'w', encoding='utf-8').write('\n'.join(prot) + '\n')
    print('\n'.join(prot))
    return 1 if fehler else 0

if __name__ == '__main__':
    sys.exit(main())
