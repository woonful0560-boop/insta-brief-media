"""Render low-poly mystery scenes offline (no network): headless Chromium + three.js (vendored) + PIL post (bloom, grade, vignette, grain).
usage: python3 tools/lowpoly/render.py <scene.json | dir of scene*.json> [out dir]
Each scene.json -> same name .png (1080x1350 by default). Scene format: tools/lowpoly/README.md"""
import sys, os, json, glob, asyncio
from PIL import Image, ImageFilter, ImageChops, ImageEnhance
import numpy as np
from playwright.async_api import async_playwright

KIT = os.path.dirname(os.path.abspath(__file__))
PAGE = """<!doctype html><html><head><style>html,body{margin:0;background:#000;overflow:hidden}</style>
<script type="importmap">{"imports":{"three":"http://kit.local/three.module.min.js"}}</script></head>
<body><script type="module" src="http://kit.local/kit.js"></script></body></html>"""

def post(png, out, grade):
    im = Image.open(png).convert('RGB')
    w, h = im.size[0] // 2, im.size[1] // 2
    im = im.resize((w, h), Image.LANCZOS)                       # 2x supersampling -> clean edges
    a = np.asarray(im).astype(np.float32) / 255
    lum = a.mean(axis=2, keepdims=True)
    bright = np.clip((lum - .55) / .45, 0, 1) * a               # bloom from bright areas
    b = Image.fromarray((bright * 255).astype(np.uint8))
    bloom = (np.asarray(b.filter(ImageFilter.GaussianBlur(18))).astype(np.float32) / 255 * .9
             + np.asarray(b.filter(ImageFilter.GaussianBlur(60))).astype(np.float32) / 255 * .7)
    a = a + bloom * grade.get('bloom', 1.0)
    sh = np.array([.06, .16, .18]) * grade.get('teal', 1.0)    # teal shadows / warm highlights split-tone
    a = a + (1 - lum) ** 3 * sh * .35
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    a = a * (1 - np.clip(r - .55, 0, 1) ** 1.6 * grade.get('vignette', .75))[..., None]
    a = a + np.random.default_rng(3).normal(0, .018, a.shape) * grade.get('grain', 1.0)
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(out)

async def main(files, outdir):
    async with async_playwright() as p:
        br = await p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for f in files:
            sc = json.load(open(f)); W, H = sc.get('width', 1080), sc.get('height', 1350)
            ctx = await br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2)
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
            async def route(r):
                name = r.request.url.split('kit.local/')[-1]
                if name == 'index.html': await r.fulfill(body=PAGE, content_type='text/html')
                else: await r.fulfill(path=os.path.join(KIT, os.path.basename(name)), content_type='application/javascript')
            await pg.route('http://kit.local/**', route)
            await pg.add_init_script(f'window.SCENE = {json.dumps(sc)};')
            await pg.goto('http://kit.local/index.html')
            try: await pg.wait_for_function('window.DONE === true', timeout=180000)
            except Exception: sys.exit(f'render failed for {f}: {errs}')
            raw = os.path.join(outdir, os.path.splitext(os.path.basename(f))[0] + '_raw.png')
            await pg.locator('canvas').screenshot(path=raw)
            out = raw.replace('_raw.png', '.png'); post(raw, out, sc.get('grade', {})); os.remove(raw)
            print('rendered', out, errs or ''); await ctx.close()
        await br.close()

if __name__ == '__main__':
    src = sys.argv[1]
    files = sorted(glob.glob(os.path.join(src, 'scene*.json'))) if os.path.isdir(src) else [src]
    out = sys.argv[2] if len(sys.argv) > 2 else (src if os.path.isdir(src) else os.path.dirname(os.path.abspath(src)))
    asyncio.run(main(files, out))
