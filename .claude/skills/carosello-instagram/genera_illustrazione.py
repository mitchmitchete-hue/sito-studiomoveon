"""Crea con Gemini un'illustrazione 16:9 per una slide.
Uso: python genera_illustrazione.py <cartella del carosello> <nome> "<soggetto in inglese>"
Chiave in GEMINI_API_KEY (solo ambiente cloud). Uscite: 0 ok, 2 chiave mancante, 3 errore API, 4 nessuna immagine."""
import base64, os, sys
from io import BytesIO
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "articolo-blog" / "scripts"))
from genera_immagine import chiama_api, trova_immagine

STILE = ("Modern flat editorial illustration for a physiotherapy clinic. Clean shapes, soft gradients, calm and friendly mood. "
         "Palette: sage green #a5bda3, dusty blue #80a3b7, cream #f2ece0, dark navy #1b2540, one small accent of burnt orange #d2470f. "
         "Plain cream background. Stylised, non-photorealistic people, anatomically plausible bodies and hands. "
         "No text, no letters, no numbers, no logos, no blood, no needles, no surgery. Wide 16:9 composition, subject centred.")

if len(sys.argv) != 4:
    sys.exit(__doc__)
chiave = os.environ.get("GEMINI_API_KEY", "").strip()
if not chiave:
    print("GEMINI_API_KEY non impostata: usa un disegno SVG e segnalalo nel riepilogo.", file=sys.stderr)
    sys.exit(2)
trovato = trova_immagine(chiama_api(f"{sys.argv[3].strip()}\n\nStyle: {STILE}", chiave))
if not trovato:
    print("Nessuna immagine nella risposta.", file=sys.stderr)
    sys.exit(4)
from PIL import Image
out = Path(sys.argv[1]) / f"{sys.argv[2]}.webp"
im = Image.open(BytesIO(base64.b64decode(trovato[0]))).convert("RGB")
im.thumbnail((1400, 1400))
im.save(out, "WEBP", quality=85)
print("OK", out, im.size)
