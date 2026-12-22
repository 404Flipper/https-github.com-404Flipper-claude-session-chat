# Beerenkrieg F01 – Prolog · Lieferung v9 (Nachprüfung der Konturen von v8)

Anlass: `kontrolle/v8-konturen-bericht.md` (N1, N2, 1, 3, 5). **Alle Zeiten bleiben unverändert:** Schnitte bei 6/11/17/22 s, Dauer 27,0 s. Der Ton ist aus v8 übernommen: −16,1 LUFS, True Peak −1,4 dBTP.
Datei: `beerenkrieg-f01-prolog-v9.mp4` (1920×1080, 24 fps, 33,7 MB). Szenen: `szenen/v9/`. Die Prüfausschnitte liegen 4-fach vergrößert unter `pruefausschnitte_4fach/`.

Die Ebenen-Fehler sind **in den Bibliotheks-Assets** behoben und gelten damit für alle Blöcke.

| Nr | Umsetzung |
|---|---|
| N1 Muss | In `alter-baum-totale_01_baum_v8.png` ist der Boden unter der Wurzellinie entfernt (Alpha 0). Der Wurzelfuß läuft elliptisch und weich aus, ohne senkrechte Enden, und darunter liegt ein flacher Bodenschatten (eine Stufe). Ohne den Teller hätte der Baum über der Hügelkante geschwebt, deshalb sind Baum- und Glanzebene in Einst. 1 um 0,045 tiefer gesetzt (`szenen/v9/e01.json`). Jetzt steht der Fuß auf dem Hügel. |
| N2 Muss | Die Stufe saß in der Fels-Ebene `donnerfelsen_05_fels_sauber.png`, nicht im Himmel. Die Gratlinie des fernen Höhenzugs ist als durchgehende, leicht gewellte Linie neu gesetzt, der Dunstrest links blendet weich aus. Das behebt zugleich HG10 (Asset D) in allen Donnerfelsen-Einstellungen. |
| 1 Sollte | Die kammartigen Finger am linken Kronenrand sind weg: Der Alpha-Rand ist mit einer runden Spitze geöffnet (41 px), dadurch besteht er aus runden Laubbüscheln. Die Tuschelinie der Szene zieht ihn nach. |
| 3 Kann | Pfahlkopf: Obere Kontur geschlossen, die zweite Linie und die losen Pixel sind mit Gras übermalt. Der Kopf hat jetzt eine Kontur. |
| 5 Kann | Der alte Stab ist entfernt. Der neue Stiel ist leicht gebogen, oben dünner (1,2 → 3,6 px), braungrün mit Tuschelinie und Lichtkante. |

Untertitel: Es gilt der neue Werkstatt-Standard, Inter SemiBold 46 px mit 3 px Kontur, Off-Sätze kursiv. Er gilt für alle Blöcke.
