# Prolog v10 – nur Ton

Anlass: Anordnung des Koordinators, die Musik unter den Sätzen auf ≥ 6 dB zu ducken. **Das Bild ist unverändert** (Videospur aus v9 bitgleich kopiert). Schnitte und Dauer (27,0 s) bleiben gleich.

Vorgehen: Für die v8/v9-Mischung gibt es keine Einzelspuren. Deshalb liegt auf der freigegebenen Mischung eine Absenkungskurve:
- Fenster: Satz ±0,3 s, Kosinusrampe 0,25 s.
- Beim ersten Satz beginnt das Fenster 0,1 s vor dem Satz, mit 0,15 s Rampe. So bleibt die Einblendung davor unberührt.
- Jeder Satz wird um genau so viel zusätzlich abgesenkt, dass er auf 9 dB kommt.
- Danach linear auf −16 LUFS normiert.

| Satz | Absenkung v9 | Absenkung v10 |
|---|---|---|
| 1 | 2,5 dB | 9,0 dB |
| 2 | 11,7 dB | 11,7 dB |
| 3 | 3,6 dB | 9,0 dB |
| 4 | 5,7 dB | 9,0 dB |
| 5 | 1,8 dB | 9,0 dB |

Lautheit −16,2 LUFS, True Peak −3,3 dBTP. Messung wie bei den Blöcken (`block.ton_pruefen`). Details stehen in `ton_pruefung.json`.
