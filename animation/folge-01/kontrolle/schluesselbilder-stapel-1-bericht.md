# Prüfbericht Schlüsselbilder Bild-zu-Video, Stapel 1 (Commit 2ab2d7a)

27.12.2026. Geprüft gegen die Sheets (`referenzen/figuren/`), die Video-Aufträge v2 (89249a5) und die Prüfliste „Bild-zu-Video“.

## Ergebnis

| Nr | Figur | Urteil |
|---|---|---|
| 074 | Max, Wurf | **FREIGEGEBEN mit Auflage** (Hosenfarbe, ohne Neuerzeugung) |
| 075a | Cali, Druckwelle | **FREIGEGEBEN mit Auflage** (5. Beere, Farben, ohne Neuerzeugung) |
| 028 | Fenja, Sprung | **NICHT FREIGEGEBEN** (Gesicht und Kostüm weichen vom Sheet ab) |

## 074 Max

In Ordnung:
- Dreiviertel von vorn mit Blick nach links. Links ist Platz für den Wurf, unter den Stiefeln Luft für die Kamera.
- Büschel in der rechten Hand, das Seil in der linken (wie im Sheet).
- Hauer, Kriegsbemalung, Tolle, Weste mit Schnürung, Armbänder.
- Mund geschlossen; die Hauer sind sichtbar, wie im Sheet.
- **Büschel am Gürtel: 4.** Links eines, in der Mitte eines, rechts eines, und ein viertes, das fast ganz hinter dem linken Handgelenk liegt (Stiel und Beerenrand sichtbar, `bilder/kb074-guertel.png`). Keine Zündschnur, nur Aufhängestiele.

Farben (ΔE gegen „fest“, helle Töne):

| Teil | Soll | Ist | ΔE |
|---|---|---|---|
| Haut | #A6A072 | #A4A06D | 2,8 |
| Haar | #523D31 | #533D31 | 0,5 |
| Weste | #705543 | #714F3D | 4,0 |
| Beeren | #E8682A | #EC682A | 1,8 |
| **Hose** | #7A6A53 | #6C5847 | **7,7** |

**Auflage:** Die Hose maskiert auf #7A6A53 ziehen (wie beim Orange). Eine Neuerzeugung ist nicht nötig.

**Hinweis für den Clip:** Das vierte Büschel liegt fast verdeckt. Hebt sich beim Wurf der linke Arm, muss es dann sichtbar und einzeln bleiben. Darauf prüfe ich den Clip.

## 075a Cali

In Ordnung:
- Profil nach rechts, von der Druckwelle von links abgehoben.
- Kapuze über der Kappe, graue Augen, keine Schleuder, keine Narbe.
- Beere in der Hand. Robe hell #817C76 (ΔE 1,2), Schatten #5F5754 (1,9). Hose #52453A (0,8).

Abweichungen:
- **Beutel: nur 4 Beeren sichtbar**, Soll 5 (`bilder/kb075a-beutel.png`). Eine 5. Beere im Beutel ergänzen.
- **Beeren zu gelb:** helle Beeren #EF7900 bzw. #D26300, ΔE 11–16 gegen #E8682A. Der Blauanteil fehlt ganz.
  - Die Koordination misst ΔE 1,5. Wahrscheinlich wirkt die Korrektur nur auf die Kanten, oder die Maske erfasst die gesättigten Kernpixel nicht.
  - Bitte am Beutel und an der Handbeere direkt nachmessen.
- **Tunika** #3C3D49 gegen #292933, ΔE 9,2, zu hell. **Haut** #EEC29D gegen #E9C8AD, ΔE 7,5.

**Auflage:** 5. Beere ergänzen (mit edit.py, nur der Beutel). Beeren, Tunika und Haut maskiert angleichen. Eine Neuerzeugung ist nicht nötig.

**Hinweis:** Die Speedlines sind selbst orange. Die Handbeere hebt sich nur über ihre Kontur ab; das genügt.

## 028 Fenja

Abweichungen vom Sheet (`bilder/kb028-gesicht.png`):
1. **Fuchsschnauze mit schwarzer Nase und Wangenfell.** Fenja hat im Sheet ein Menschengesicht mit Sommersprossen; nur Ohren und Schwanz sind Fuchs. Die Sommersprossen fehlen.
2. **Mund offen.** Das verstößt gegen die Synchro-Regel.
3. **Schulter nackt.** Das hellgrüne Hemd (#C7C29D) und die braune Weste fehlen. Es ist Haut zu sehen, wo das Hemd sein müsste.
4. **Zu viel sichtbar:** Laut Auftrag sollen nur Ohren, Augen und Scheitel aus den Farnen ragen. Sichtbar sind Kopf, Hals und Schulter.

**Neuerzeugung:**
- Fenja tiefer in den Farn setzen, so dass die Wedel ab Nasenhöhe abwärts alles verdecken. Das löst Mund, Kostüm und Schnauze zugleich.
- Im Prompt ausdrücklich verlangen: „human face with freckles, no animal snout, no black nose“.
- Zu den „Menschenohren“ aus Versuch 2: Das Sheet zeigt neben den Fuchsohren ein kleines spitzes Ohr an der Schläfe, vorn wie im Profil. Das gehört zum Design und ist kein Fehler. Verdeckt der Farn das Gesicht bis zu den Augen, stellt sich die Frage aber kaum.

Kulisse: Birkenhain, Farne links, flacher Stein rechts, der Bogen dazwischen frei. In Ordnung.

## Budget-Empfehlung

Sir hat 10 € gesetzt, verbraucht sind ca. 3,62 €. **Zuerst 074 und 075a animieren**, jeweils nach den Korrekturen oben (die Farbkorrekturen laufen lokal und kosten nichts):
- 074 ist dem freigegebenen Pilot 053 am ähnlichsten, das Risiko ist also gering.
- 075a schließt die bisherige Zwischenlösung (die Rolle fehlte).

Für 028 zuerst nur das neue Schlüsselbild erzeugen (ca. 0,14 €) und abnehmen lassen.

---

## Nachprüfung Stapel 1, v2 (Commit 3bf190e), 27.12.2026

| Nr | Urteil |
|---|---|
| 074 Max | **FREIGEGEBEN**, darf animiert werden |
| 075a Cali | **FREIGEGEBEN mit Auflage** (Kasten weichzeichnen, lokal und kostenlos), danach animieren |
| 028 Fenja | **NOCH NICHT**: Gesicht und Kostüm jetzt richtig, aber die Blickrichtung stimmt nicht |

### 074
- Die Hose wurde nur im Beinbereich geändert. Kein einziges Beerenpixel und kein Hautpixel ist verändert.
- Das Gesamtbild ist sonst identisch mit v1.

### 075a
- **Beutel: 5 Beeren**, die fünfte liegt hinten rechts und passt in Kontur und Glanzlicht (8-fach geprüft).
  - An ihrem rechten Rand sitzen zwei, drei Pixel Einsetzkante. In 1080p ist das unsichtbar, keine Auflage.
- Beeren, Tunika und Haut: Die Werte der Koordination habe ich nachvollzogen. Die Hand bleibt ohne Speedline-Fehler, die vordere Hand ist unverändert sauber.
- **Auflage: Kasten um die Handbeere.**
  - Hinter der Handbeere steht im Speedline-Hintergrund ein hartkantiges Rechteck: linke Kante bei x = 1439, Unterkante bei y ≈ 336.
  - Innen fehlt der Blauanteil, (235,106,47) statt (244,111,75) außen. Das ergibt eine sichtbare Stufe von etwa ΔE 10. Beleg: `bilder/kb075a-v2-kasten.png`, 3-fach.
  - Der Kasten stammt schon aus der **ersten** Orangekorrektur (v1). In Stapel 1 habe ich ihn übersehen; das geht auf meine Rechnung.
  - Abhilfe: Hintergrund im Kasten auf die v0-Pixel zurücksetzen und nur Hand und Beere korrigieren, oder die ROI-Kante weich auslaufen lassen (≥ 20 px). Im Clip würde der Kasten 6 s lang stehen.

### 028
In Ordnung:
- Menschengesicht mit Sommersprossen.
- Fuchsohren mit weißem Innenfell und das kleine spitze Ohr an der Schläfe, wie im Sheet.
- Mund vom Farn verdeckt, Schultern verdeckt.
- Der Stein ist ein natürlicher Findling, der Bogen zum Stein bleibt frei.

Abweichung: **Frontaler Blick in die Kamera mit weit aufgerissenen Augen.**
- Das Drehbuch will Fenja lauernd, mit Blick nach rechts auf den Stein. Gleich danach springt sie nach rechts.
- Frontal liest sich die Einstellung als „Fenja ertappt, schaut den Zuschauer an“.
- Das Videomodell müsste den Kopf in der 0,8-s-Halte drehen. Genau bei Kopfdrehungen entstehen Gesichtsmorphing und Geisterbilder.
- **Kein Startbild.**

Abhilfe (billig): Per Edit nur Kopf und Blick ändern, nicht das ganze Bild neu erzeugen: „head turned three-quarter to the right, eyes looking right toward the stone, calm focused expression“. Ohren, Farn und Stein bleiben. Zur Not genügt schon der Blick nach rechts bei frontalem Kopf.

### Budget
- Verbraucht sind etwa 4,18 € von 10 €. Zwei Clips zu je höchstens 2,50 € bringen den Stand auf etwa 9,20 €.
- Ein Clip für 028 passt danach nicht mehr in Sirs Grenze. Den 028-Edit (ca. 0,14 €) kann man vorziehen; die Animation braucht dann Sirs Entscheidung über das Budget.
