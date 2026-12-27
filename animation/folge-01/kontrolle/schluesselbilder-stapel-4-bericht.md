# Prüfbericht Schlüsselbilder Stapel 4 (Commit b314302)

27.12.2026. Übersicht: `bilder/stapel4-uebersicht-0..2.jpg`, Details (Toni gegen Sheet, Gürtel 076/077): `bilder/stapel4-details.jpg`.

| Nr | Soll (Startpose) | Befund | Beeren-ΔE | Urteil |
|---|---|---|---|---|
| 056 | Fenja kauert im Rauch, Profil rechts | Unter der Alten Eberesche, Rauch, Zöpfe, Schwanz, Beutel, braune Hose. Stimmt. | 5,2 (#F27028) | **FREIGEGEBEN** |
| 059 | Toni rennt geduckt nach links | Pose und Brille (sauber, vor 062) stimmen. **Gesicht weicht ab:** lange spitze Nase und kantiges Kinn; das Sheet `toni.jpg` zeigt ein rundes Gesicht mit kleiner Nase. **Erfundene Trankflasche** im Gras. | 10,5 | **zurück** |
| 059a | Toni surft auf Rinde das Geröll hinab | Pose stimmt, aber dasselbe **Nasen-Gesicht** wie in 059. Viele lose Beeren im Geröll (vom Kampf plausibel, aber bitte weniger). | Streubeeren bitte nachmessen | **zurück** (Gesicht) |
| 061 | Cali **steht** dreiviertel von hinten und schaut über die Schulter nach rechts | Cali ist schon **mitten im Wurf**, die Beere fliegt, und die Speedlines stehen im Hintergrund. Das Bild zeigt das Ende der Aktion statt des Starts. Augen grau, Kapuze oben, das stimmt. | 11,5 | **zurück** (Startpose) |
| 062 | Toni rennt geduckt, Profil links, Brille sauber | Stimmt. Das Gesicht liegt näher am Sheet als in 059. | keine Beeren | **FREIGEGEBEN** |
| 067 | Grimm kniet **neben der sitzenden Toni** und greift zu | **Toni fehlt.** Grimm greift ins Leere. | 4,1 | **zurück** |
| 075 | Cali steht mit großen Augen, Profil rechts (vor dem Hechtsprung nach links) | Cali steht im Ausfallschritt und greift nach rechts. **Kapuze und Kappe sind zu einer Zipfelmütze verschmolzen.** | 3,6 | **zurück** |
| 076 | Max schräg von hinten, Grimm mit Toni auf der Schulter, beide nach rechts | Richtung, Grimm mit Toni und Schild auf dem Rücken stimmen. **4 Büschel am Gürtel**, korrekt. **Aber Max hält ein Büschel in der Hand.** Nach der gekürzten 74 (Sirs Entscheidung) hat er keins mehr in der Hand. | 2,9 | **frei mit Auflage**: Handbüschel per Edit entfernen |
| 077 | Totale, beide klein von hinten nach rechts | Komposition trägt, die Figuren könnten kleiner sein. **Büschel ROT** (#E42819). Sichtbar 3, der Rest ist verdeckt; für die Rückansicht plausibel. | **24,1** | **frei mit Auflage**: Rot per ROI auf #E8682A ziehen, auch die roten Flecken auf dem Weg |

Freigegeben sind 056, 062, 076 (nach Auflage) und 077 (nach Auflage). Zurück gehen 059, 059a, 061, 067 und 075.

## Muster für den Generator (an Werkstatt)
1. **Startpose wird übersprungen** (061, 075, schon 048): Gemini zeichnet gern den spannendsten Moment statt des Ausgangszustands. Bitte im Schlüsselbild-Prompt ausdrücklich „the moment BEFORE the action: calm starting pose, no motion yet, no speed lines“ verlangen.
2. **Zweite Figur fehlt** (067): Wenn eine Figur nur in der Pose einer anderen vorkommt (Toni in Grimms Satz), braucht sie einen eigenen Figurblock mit Sheet-Anhang.
3. **Toni-Gesicht:** „round face, small button nose, big round eyes as on the model sheet“ in Tonis feste Beschreibung aufnehmen.
4. **Kapuze und Kappe getrennt:** für Cali „separate flat cap with a brim UNDER the grey hood“.
