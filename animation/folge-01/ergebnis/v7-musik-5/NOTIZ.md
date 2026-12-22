# Beerenkrieg F01 – Prolog · v7 mit Filmmusik, Runde 5: einheitliche Gesamtlautstärke

**Auftrag des Nutzers:** Die Anpassungen müssen radikaler sein, die Gesamtlautstärke soll einheitlich sein.
**Grundlage:** Runde 4 (cc66cfe, von der Kontrolle freigegeben). Musik, Atmo, Effekte und Trefferpunkte sind unverändert. Neu ist eine
Lautheitsregelung auf der fertigen Mischung (`einheitlich()` in `song.js`): Sie misst die Lautheit über 0,4 s (Hochpass 120 Hz),
korrigiert um −15 … +18 dB ohne Verzögerung (zentriert geglättet), läuft zweimal, dann Master auf −16 LUFS im MP4.
**Datei:** `beerenkrieg-f01-prolog-v7-musik-5.mp4`, Videostrom MD5-gleich mit v7, ohne Stimmen.

## Messwerte (gemessen, nicht gehört; ffmpeg ebur128 am MP4)

| | Runde 4 | Runde 5 |
|---|---|---|
| Integriert | −19,2 LUFS | **−16,0 LUFS** |
| Lautheitsbereich (LRA) | 6,7 LU | **1,3 LU** |
| Kurzzeit-Lautheit (3 s), Spanne nach dem Einblenden | −16,2 … −24,4 LUFS (≈ 8 LU) | **−15,3 … −17,0 LUFS (1,7 LU)** |
| Spitze | −2,4 dBFS | −3,6 dBFS |

Lautheit je Einstellung: E1 −16,5 · E2 −15,7 · E3 −15,4 · E4 −15,7 · E5 −16,2 LUFS (Spanne 1,1 LU).
Trefferpunkte 8/8 auf ±0 ms (Regelung wirkt nur auf den Pegel, nicht auf die Zeit). Kurzzeitkurve: `kurzzeit.txt` (1 Wert/s).

## Was dafür aufgegeben wird

- **Platz für die Stimmen:** Die Satzlücken sind aufgefüllt; die Musik taucht in der fertigen Spur nicht mehr hörbar ab.
  Die Absenkung steht weiter in der Mischung vor der Regelung. Für die Endmischung mit Phils Aufnahmen gibt es die alte Fassung
  unverändert per `PLATZ_FUER_STIMME=1 node song.js` (→ `out/music_platz_fuer_stimme.wav`, Stand Runde 4). Die einheitliche Fassung
  passt nicht ohne Neumischung zu den Stimmen.
- **Dramaturgie der Spitzen:** Der zweite Donner ist noch der lauteste Moment, aber nur 0,8 dB über dem Trommelschlag
  (Kontroll-Auflage aus Runde 1: ≥ 3 dB). Leise Stellen (Glitzern, Umhang) sind angehoben, Schläge abgeflacht.
- Die Spalten Musik/Wind/Natur/Fx und „Musik gegen Stimme“ in `messung.txt` beziehen sich auf die Stems VOR der Regelung; gültig für die
  fertige Spur ist die Spalte „mix“ und die Tabelle oben.
