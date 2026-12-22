"""Zeichenwerkstatt – Kommandozeile.  Aufruf aus animation/werkzeuge:  python3 -m zeichenwerkstatt <befehl> …"""
import argparse
import json

import numpy as np
from PIL import Image

from . import figuren, kulissen, stil, szene


def main():
    ap = argparse.ArgumentParser(prog="zeichenwerkstatt")
    sub = ap.add_subparsers(dest="befehl", required=True)

    a = sub.add_parser("freistellen", help="Ansichten eines Model Sheets freistellen")
    a.add_argument("bild")
    a.add_argument("ziel")
    a.add_argument("--verfahren", choices=["farbe", "anime", "beide"], default="farbe")
    a.add_argument("--toleranz", type=float, default=18)

    a = sub.add_parser("kulisse", help="Kulisse in Tiefenebenen zerlegen")
    a.add_argument("bild")
    a.add_argument("ziel")
    a.add_argument("--ebenen", help='JSON: [{"name":"baum","polygon":[[x,y],...]}] von hinten nach vorn')

    a = sub.add_parser("variante", help="silhouette | rueck | cel aus einer freigestellten Figur")
    a.add_argument("art", choices=["silhouette", "rueck", "cel"])
    a.add_argument("bild")
    a.add_argument("ausgabe")

    a = sub.add_parser("szene", help="Einstellung aus JSON rendern")
    a.add_argument("spez")
    a.add_argument("ausgabe")
    a.add_argument("--bilder", type=float, nargs="*", help="nur diese Zeitpunkte (s) als PNG neben AUSGABE, kein Video")

    a = sub.add_parser("block", help="Block aus mehreren Einstellungen rendern, schneiden und vertonen")
    a.add_argument("block")
    a.add_argument("ausgabe")
    a.add_argument("--parallel", type=int, default=3)
    a.add_argument("--neu", action="store_true")

    a = sub.add_parser("gemini", help="neue Zeichnung aus Referenzen (braucht API-Schlüssel)")
    a.add_argument("auftrag")
    a.add_argument("ausgabe")
    a.add_argument("--ref", action="append", required=True)
    a.add_argument("--modell")
    a.add_argument("--format", default="16:9")

    sub.add_parser("modelle", help="verfügbare Gemini-Bildmodelle anzeigen")

    x = ap.parse_args()
    if x.befehl == "freistellen":
        print("\n".join(figuren.freistellen(x.bild, x.ziel, x.verfahren, toleranz=x.toleranz)))
    elif x.befehl == "kulisse":
        print("\n".join(kulissen.zerlegen(x.bild, x.ziel, json.loads(x.ebenen) if x.ebenen else None)))
    elif x.befehl == "variante":
        rgba = np.array(Image.open(x.bild).convert("RGBA"))
        if x.art == "silhouette":
            out = figuren.silhouette(rgba)
        elif x.art == "rueck":
            out = figuren.rueckansicht(rgba)
        else:
            out = np.dstack([stil.cel(rgba[:, :, :3]), rgba[:, :, 3]])
        Image.fromarray(out).save(x.ausgabe)
    elif x.befehl == "szene":
        print(szene.rendern(x.spez, x.ausgabe, nur_zeiten=x.bilder))
    elif x.befehl == "block":
        from . import block
        print(block.rendern(x.block, x.ausgabe, x.parallel, x.neu))
    elif x.befehl == "gemini":
        from . import gemini
        print(gemini.zeichnen(x.auftrag, x.ref, x.ausgabe, x.modell, x.format))
    elif x.befehl == "modelle":
        from . import gemini
        print("\n".join(gemini.modelle()))


if __name__ == "__main__":
    main()
