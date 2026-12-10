"""Make a print-ready QR code for your menu.
Usage:   python make_qr.py https://your-site.netlify.app            -> qr_menu.png / qr_menu.svg
         python make_qr.py https://your-site.netlify.app/#riz riz   -> qr_riz.png  (opens that dish directly in 3D)
Install once:  pip install segno
"""
import sys, segno
url = sys.argv[1]
name = sys.argv[2] if len(sys.argv) > 2 else "menu"
qr = segno.make(url, error="h")      # high error-correction: still scans if the print is worn
qr.save(f"qr_{name}.png", scale=20, border=4)
qr.save(f"qr_{name}.svg", scale=20, border=4)             # SVG = sharp at any print size
print("saved", f"qr_{name}.png", "and", f"qr_{name}.svg", "->", url)
