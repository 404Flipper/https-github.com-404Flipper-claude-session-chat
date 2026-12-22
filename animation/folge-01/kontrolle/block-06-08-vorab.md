# Prüfvorlage Blöcke 06–08 (Einst. 56–86) – vorab

Grundlage: `PRODUKTIONSPLAN.md` (fe05ecd), `SERIENREGELN-entscheidungen.md`, Konturregeln (`v6-konturen.md`, `v8-konturen-bericht.md`) und die Fehlermuster aus den Blöcken 01–05. Diese Vorlage nennt vorab, woran die Abnahme hängt. Jede Zeile ist eine Prüfstelle mit Soll.

## 1. Fehlermuster aus Block 01–05: hier nicht wiederholen

| Muster | Erstmals | Soll für 06–08 |
|---|---|---|
| Asset-Fehler A–F (Calis Gesichtsschatten, Selins Iris, Max-Rückansicht, HG10, Calis Hand, HG8) | Block 01–05 | Nur noch die abgenommenen Assets aus `claude/beerenkrieg-assets` verwenden. |
| Ungefüllter Bildrand bei Ausschnitten (Augen, HG15) | Block 01/02 | Jeder Ausschnitt überdeckt alle vier Ränder um ≥ 20 px, über die ganze Einstellung (auch bei Zoom und Wackeln). |
| Papierweiß aus dem Sheet (zwischen Beinen, Armen, Seilen) | Block 01/02/05 | Nach dem Freistellen Innenflächen prüfen: kein Pixel über 240 innerhalb der Figurenkontur, der nicht zur Zeichnung gehört. |
| Ebenenreste mit harter Kante am Bildrand | Block 04/05 | Ebenen enden außerhalb des Bildes oder laufen weich in die Nachbarebene. |
| Schleuderreste | Block 01/03/04 | Bei jeder Cali-Ansicht die Hüfte und die Hände prüfen. |
| Rückwärtsgleiten / falsche Blickrichtung | Block 04/05 | Figuren blicken in Laufrichtung. Wacht schaut nach rechts, Donnersippe nach links, sofern das Bild nichts anderes verlangt. |
| Figuren schweben | Block 02/03 | Füße auf einer Bodenlinie, flacher Bodenschatten. |
| Lautheit und Spitze | alle | −16 LUFS ± 1 ohne Stimme, True Peak ≤ −1 dBTP, Bett unter jedem Satz ≥ 6 dB tiefer. |
| Untertitel | alle | Inter 46 px, Kontur wie Prolog v8, unten mittig, Off-Sätze kursiv. |

## 2. Synchro-Risiken (Muss, wenn verletzt)

| Einst. | Satz | Risiko | Soll |
|---|---|---|---|
| 57 | Pip (gedämpft) | liegt seitlich unter dem Rucksack | Mund vom Rucksack verdeckt oder Profil ohne Mundbewegung |
| 58 | Brökk | spricht | Profil, Bart über dem Mund |
| 62/63 | Toni „Waaah!“, „Ich bin getroffen …“ | Goblin-Gesicht, oft frontal im Sheet | Profil, Kopf gesenkt oder Hände vor dem Gesicht; keine Mundbewegung |
| 64/65 | Pip, Brökk | – | Profil |
| 67 | Grimm „Ich hab dich.“ | Grimm frontal mit Toni | Profil oder hinter dem Schild, nur Augen und Ohren |
| 69 | Max „Na los, Kleiner! Wirf!“ | Max klein hinten, Cali vorn über der Schulter | Max so klein, dass kein Mund lesbar ist (Kopf ≤ 40 px hoch), oder von hinten |
| 70 | Max (Off) | „Max ungeschützt, aus der Nähe“ | Satz ist Off. Max **nicht von vorn mit Gesicht**: von hinten, oder nah ohne Mund (Bildrand oder Haar und Schatten über dem Mund), oder nur Oberkörper ohne Kopf |
| 72 | Cali (Off) in der Rückblende | Max und Cali von hinten | von hinten, kein Gesicht |
| 74 | Max (Off) „Dann eben nicht.“ | „Max wirft grinsend“ | Grinsen nur angedeutet (Augen) oder von hinten; Off-Satz kursiv |
| 76 | Max „Das war erst der Anfang!“ | Max im Bild | klein oder von hinten, wie im Plan |
| 77 | Max (Off) | klein in der Ferne | OK, wenn ≤ 40 px Kopfhöhe |
| 78 | Fenja | spricht neben dem knienden Cali | Profil (Fenja-Profil aus 42), keine Mundbewegung |
| 79 | Cali „… Der Wind war falsch.“ | steht auf, sieht nach | von hinten (rueck34) oder Profil mit Kapuze über dem Mund |
| 82 | Toni | sitzt am Trommelfass | Profil, Brille verschmiert |
| 83 | Max | „wendet sich halb zu Toni“ | von hinten (Asset C), keine Kopfdrehung bis zum Gesicht |
| 84 | Cali (Off) | Wacht am Stamm | OK |

## 3. Kontinuität

| Ab Einst. | Stand | Prüfung |
|---|---|---|
| 56 | Fenja unberührt nach der Explosion | keine Flecken an Fenja |
| 57 | Pip liegt, Fläschchen orange | Trank orange (Asset) |
| 58 | **Brökks Schürze mit Spritzern** | Spritzer-Muster als festes Asset (gleiche Lage und Form). Sichtbar in 58, 65, 80 und überall, wo Brökk vorkommt. |
| 61 | **Cali wirft: 6 → 5 Beeren** | Wurf mit Ausholen, Freeze mit Speedlines |
| 62 | **Toni getroffen, Brille verschmiert, Toni raus** | Verschmierung als festes Asset (beide Gläser, gleiches Muster) in 62, 63, 76, 77, 82 |
| 63 | Toni sitzt, Brille verschmiert | – |
| 65 | Tränke nur für die Wacht | Pip gibt Toni keinen Trank |
| 67 | Grimm hebt Toni auf die Schulter | ab hier trägt Grimm Toni bis 77 |
| 68 | Max von hinten | Gürtel: 5 Büschel |
| 69–70 | Max ungeschützt, Arme offen | 5 Büschel am Gürtel |
| 71 | Calis Hand mit Beere | Hand-Asset E, eine Beere |
| 74 | **Max wirft: 5 → 4 Büschel** | Ausholen lesbar (wie Muss 2 in Block 05) |
| 75 | Cali hechtet weg, Explosion | Cali unverletzt; Baum und Hain unverändert |
| 76–77 | Donnersippe zieht ab: Max, Grimm mit Toni auf der Schulter | genau drei Figuren, Toni auf Grimm, Brille verschmiert |
| 78 | Cali kniet, Fenja daneben | – |
| 80 | Brökk mustert Cali | Schürze mit Spritzern |
| 81 | Pip an den Wurzeln | – |
| 82 | Toni am Trommelfass | Brille verschmiert |
| 84 | Wacht am Stamm, ruhig | Kessel zwischen den Wurzeln (seit 40), 42 Beeren, unangetastet |
| 85–86 | **Selin in der Krone**, orange Augen | Iris-Asset B. Selin ist seit 44 nicht im Bild gewesen. Krone unverändert, keine Verwandlung des Baums. |
| Ende | Cali 5 Beeren, Max 4 Büschel, Kessel 42, Toni raus, Wacht unverletzt | Gegencheck im letzten Bild jeder Figur |

## 4. Rückblende 72

- Verwaschene Farben: Sättigung etwa 50 %, warmer Schleier, weiche Vignette. Konturen bleiben klar; kein Weichzeichner auf den Figuren (kein Motion Blur, keine Tiefenunschärfe).
- Max und Cali von hinten (Assets C und Cali-rueck34), Max' Arm um Calis Schulter. Keine Romantik, Bruder-Geste.
- Ort: Hain, sommerlich; nicht der Alte Baum verwandelt.
- Übergang in und aus der Rückblende: harter Schnitt oder kurze Weißblende (≤ 6 Bilder), nicht länger.
- Zählt nicht als Realitätsschnitt (33 bleibt der einzige).

## 5. Licht Richtung Abend

| Teil | Einst. | Soll |
|---|---|---|
| D 2 | 56–68 | warm-neutral wie Teil C/D 1 |
| E 1 | 69–79 | merklich goldener, Schatten länger und wärmer; Himmel leicht ins Gelb |
| E 2 / F | 80–86 | Abendgold, tiefstehendes Licht von links; 85/86 in der Krone mit Gegenlicht |

Keine Dämmerung und keine blaue Stunde, die sind Folge 3 vorbehalten. Innerhalb eines Teils muss die Lichtstufe über alle Einstellungen gleich bleiben. Prüfung: mittlere Farbtemperatur bzw. Gelbanteil je Einstellung vergleichen; Sprünge zwischen Nachbareinstellungen sind ein Mangel.

## 6. Übertreibung und Effekte

- 59a Geröllhalde und 61a Leuchtspur durch rutschende Steine: erlaubt, nur Hang und Schlachtfeld.
- 75 Explosion: wie 55 (flache Farbformen, Fiederblätter); Baum und Hain unverändert.
- 75a: Cali wird gehoben, rollt ab, kniet. Zeitlupe mit Speedlines, auf Zweien bzw. Dreien; Landung mit Hold.
- 61 Freeze: Standbild mit Speedlines ≥ 0,5 s.
- 86 Standbild Selins Augen: Gong. Iris orange, Rand gefüllt (Muster aus Block 01 Muss 3).

## 7. Bewegung

- Würfe 61 und 74: lesbares Ausholen (ein Bild mit Arm hinten und Hold ≥ 0,3 s), Hold am Höhepunkt.
- 59 Toni rennt geduckt, 75 Cali hechtet: wenigstens Auf-und-Ab bzw. Bogen; Querung des halben Bildes unter 0,5 s nur mit Speedlines.
- 76/77 Abzug: in Laufrichtung blicken (nach rechts), Toni auf Grimms Schulter mitgeführt (gleiche Verformung wie Grimm).
- 85 Kameraschwenk hoch in die Krone: gleichmäßig, Kamera auf Einsen; Selins Blinzeln auf Zweien.

## 8. Ablauf der Prüfung

Je Block: Schnitte und Dauern messen, Untertitelzeiten gegen zeiten.json, Pegel unter den Sätzen, Spitze; je Einstellung Anfang, Mitte und Ende; die Prüfstellen dieser Vorlage gezielt vergrößert (4-fach, Nearest Neighbor); Kontinuitätstabelle fortschreiben.
