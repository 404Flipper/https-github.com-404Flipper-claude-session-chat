# Beerenkrieg F01 – Prolog · v7 mit Filmmusik, Runde 7 (Kann-Punkt nach Freigabe von Runde 6)

Runde 6 ist freigegeben (`kontrolle/v7-musik-5-bericht.md`, Nachprüfung Runde 6). Runde 7 ändert nur zwei Dinge:
- **Ausklang Donner 2: ohne Wirkung (Berichtigung).** Die Ausnahme von der Kompression reichte schon in Runde 6 bis zum Ende
  (Donner 2 bei 25,95 s + 1,2 s ≥ 27 s). Die Hauptspur ist deshalb bitgleich mit Runde 6. Der Wiederanstieg im Ausklang
  (100 ms ab 25,9 s: −16,4 · −11,4 · −13,2 · −10,1 · −13,1 · −16,7 · −15,0 · −16,6 · −22,1 · −25,9 dB, Messung der Kontrolle) kommt nicht von
  der Kompression. Er stammt aus dem Material: Das Donnergrollen ist mit 1,7 Hz amplitudenmoduliert, dazu kommt der Chor auf „a“. Meine frühere Angabe
  „fällt gleichmäßig“ beruhte auf 0,2-s-Schritten, die diese Schwankung glätten.
- **Prüf-Mischung mit Platzhalter-Stimmen** (`pruef-mit-platzhalterstimme.mp4`, erzeugt mit `PRUEF_VO=1 node song.js`). Das ist die fertige
  Spur plus die Stimmen aus `assets/vo` in eingemessener Lautstärke, auf −16 LUFS normalisiert. Gemessen: **−15,7 LUFS, LRA 6,6 LU, TP −1,3 dBTP**.
  Stimme gegen Bett je Satz: 10,5 (c4) bis 18,3 dB (m2), gemessen vor der Normalisierung auf −16 LUFS.
- Hauptspur `beerenkrieg-f01-prolog-v7-musik-7.mp4`: −16,0 LUFS, LRA 6,2 LU, TP −1,6 dBTP, Satzlücken 7,1–10,6 dB, Donner 2 +4,3 dB über der Trommel, Treffer 8/8.

---

## Runde 6 (Grundlage)

**Auftrag:** Der Nutzer will eine einheitliche Gesamtlautstärke. Runde 5 erreichte das mit einer schnellen Lautheitsregelung, die Kontrolle gab sie aber nicht frei: Die Regelung pumpte, die Effekte wurden verfälscht, die Satzlücken waren weg.
Runde 6 folgt dem Vorschlag der Kontrolle. **Grundlage:** Runde 4 (freigegeben). Musik, Atmo, Effekte, Treffer und Ducking sind unverändert.
**Datei:** `beerenkrieg-f01-prolog-v7-musik-7.mp4`, Videostrom MD5-gleich mit v7, ohne Stimmen.

## Was neu ist (`song.js`: `anheben()`, `verdichten()`)
1. **Statischer Ausgleich je Abschnitt** (kein Regeln): 0–3,5 · 3,5–6 · 6–11 · 11–14 · 14–17 · 17–21,45 · 21,45–27 s
   (Grenzen an den Schnitten, kurz vor Trommelschlag und erstem Donner und in der Mitte des Schwenks). Gemessen wird außerhalb
   der Satzfenster, ausgeglichen auf den Median, ±6 dB: +1,9 / −3,6 / 0 / −2,2 / −1,4 / +0,2 / 0 dB. Übergänge enden an der Grenze und sind höchstens 3 dB/s steil.
2. **Sanfte Kompression** 2:1, Attack 30 ms, Release 400 ms, höchstens 6 dB (tatsächlich höchstens 2,0 dB). Unter den Sätzen
   und auf Trommelschlag und Donnern (je 1,2 s) ist sie per Seitenkette ausgenommen.
3. **Master auf −16 LUFS im MP4**, True-Peak-Limiter.

## Messung am MP4 (gemessen, nicht gehört; `einheitlich.txt`, Werkzeug `musik/werkzeuge/einheitlich-pruefen.js`)

| Ziel der Kontrolle | Runde 4 | Runde 6 | |
|---|---|---|---|
| Integriert −16 LUFS | −19,2 | **−16,0** | erfüllt |
| True Peak | −2,4 | **−1,6 dBTP** | erfüllt (≤ −1,5 wäre die Vorgabe; der Limiter arbeitet mit −1,5, das AAC liegt 0,1 dB darüber) |
| Kurzzeit-Spanne 3–26 s ≤ 6 LU | 9,7 | **7,3** | **nicht erreicht** |
| LRA ≤ 4 LU | 6,7 | **6,2** | **nicht erreicht** |
| Absenkung unter den Sätzen ≥ 6 dB | 7,3–12,0 | **7,1–10,6** | erfüllt |
| Donner 2 ≥ 3 dB über Trommel | 3,2 | **4,3** | erfüllt |
| Effekte ≥ 60 % des Abstands von Runde 4 | – | **60–169 %** | erfüllt |
| Regelhub ≤ 3 dB/s | – | statisch ≤ 3 dB/s, Kompression ≤ 2 dB | erfüllt |

Lautheit je Einstellung: E1 −17,5 · E2 −16,8 · E3 −14,7 · E4 −16,0 · E5 −17,7 LUFS. Trefferpunkte 8/8 auf ±0 ms.

## Warum LRA und Spanne nicht auf das Ziel kommen
Die Satzlücken (≥ 6 dB, bis 3 s lang) sind selbst die größte Schwankung der Kurzzeit-Lautheit. Ausprobiert (Werte in der Sitzung gemessen):
- tiefere Kompressionsschwelle: LRA 5,6, Banner 1 fällt unter 60 %;
- flachere Satzlücken (Musik-Ducking 0,55): LRA 5,3, m5 nur noch 5,2 dB, Trommel unter 60 %;
- steile Übergänge (0,4 s): LRA 5,4, aber 14 dB/s vor dem Trommelschlag.
Mehr Einheitlichkeit geht nur, wenn die Satzlücken kleiner werden oder wegfallen. Das entscheidet Phil (siehe Runde 5).
