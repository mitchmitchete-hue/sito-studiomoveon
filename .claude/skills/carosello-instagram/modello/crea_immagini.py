"""Crea i PNG di un carosello.  Uso: python crea_immagini.py <cartella con slide.html>
Serve Chrome o Edge e internet (carattere Montserrat da Google Fonts)."""
import re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
BROWSER = [r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
           "/usr/bin/google-chrome", "/usr/bin/chromium"]
exe = next(b for b in BROWSER if Path(b).exists())
d = Path(sys.argv[1]).resolve()
classi = re.findall(r'<section class="(slide[^"]*)"', (d / "slide.html").read_text(encoding="utf-8"))
def crea(n):
    storia = "storia" in classi[n - 1]
    h = 1920 if storia else 1350
    out = d / ("storia.png" if storia else f"{n:02d}.png")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        tmp = Path(t) / "s.png"
        subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", f"--user-data-dir={t}/p",
                        f"--window-size=1080,{h + 250}", "--virtual-time-budget=8000", f"--screenshot={tmp}", f"{(d / 'slide.html').as_uri()}?s={n}"],
                       check=True, capture_output=True, timeout=50)
        Image.open(tmp).convert("RGB").crop((0, 0, 1080, h)).save(out)
    return out.name
with ThreadPoolExecutor(3) as ex:
    print(*ex.map(crea, range(1, len(classi) + 1)))
