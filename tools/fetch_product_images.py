"""Download one picture per product into docs/assets/products/<slug>.jpg (white background, 400 px wide).

Runs in GitHub Actions, which can reach the vendors' sites. For each line of product-images.txt:
a Shopify product page -> its .json -> first image; any other page -> og:image; an image URL -> itself.
Prints one RESULT line per product so a failed one is easy to spot and replace.
"""
import io, json, re, sys, urllib.request
from pathlib import Path
from PIL import Image

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
OUT = Path("docs/assets/products"); OUT.mkdir(parents=True, exist_ok=True)

def get(url, accept="*/*"):
    ua = "homelab-docs-product-images/1.0 (GitHub Actions; one request per product)" if "wikimedia.org" in url else UA
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": accept, "Accept-Language": "en-US,en"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read(), r.headers.get("Content-Type", ""), r.geturl()

def commons(query):
    """The first Wikimedia Commons picture matching the words, 600 px wide."""
    q = urllib.parse.urlencode({"action": "query", "generator": "search", "gsrnamespace": 6, "gsrsearch": query + " filetype:bitmap", "gsrlimit": 1,
                                "prop": "imageinfo", "iiprop": "url", "iiurlwidth": 600, "format": "json"})
    body, _, _ = get("https://commons.wikimedia.org/w/api.php?" + q, "application/json")
    pages = json.loads(body).get("query", {}).get("pages", {})
    for pg in pages.values():
        return pg["imageinfo"][0].get("thumburl") or pg["imageinfo"][0]["url"]
    raise ValueError("nothing on Commons")


def image_url(src):
    if src.startswith("commons:"):
        return commons(src[len("commons:"):].strip())
    if re.search(r"\.(jpe?g|png|webp|gif|avif)(\?|$)", src, re.I):
        return src
    if "/products/" in src:
        try:
            body, ctype, _ = get(src.split("?")[0].rstrip("/") + ".json", "application/json")
            imgs = json.loads(body)["product"]["images"]
            if imgs:
                return imgs[0]["src"]
        except Exception:
            pass
    body, _, final = get(src, "text/html")
    html = body.decode("utf-8", "replace")
    for pat in (r'<meta[^>]+property=["\']og:image(?::secure_url)?["\'][^>]+content=["\']([^"\']+)',
                r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image',
                r'<meta[^>]+name=["\']twitter:image["\'][^>]+content=["\']([^"\']+)'):
        m = re.search(pat, html, re.I)
        if m:
            return urllib.parse.urljoin(final, m.group(1).replace("&amp;", "&"))
    raise ValueError("no og:image")

import urllib.parse
ok = bad = 0
for line in Path("tools/product-images.txt").read_text().splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    slug, src = line.split(None, 1)
    try:
        u = image_url(src.strip())
        if u.startswith("//"):
            u = "https:" + u
        data, ctype, _ = get(u, "image/avif,image/webp,image/png,image/jpeg,*/*")
        im = Image.open(io.BytesIO(data))
        im.load()
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[-1]); im = bg
        im = im.convert("RGB")
        im.thumbnail((600, 600))
        im.save(OUT / f"{slug}.jpg", "JPEG", quality=85, optimize=True)
        print(f"RESULT ok   {slug:18} {im.size[0]}x{im.size[1]}  {u}")
        ok += 1
    except Exception as e:
        print(f"RESULT FAIL {slug:18} {type(e).__name__}: {e}  ({src})")
        bad += 1
print(f"{ok} ok, {bad} failed")
