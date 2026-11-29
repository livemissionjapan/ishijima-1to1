# 指定したセクションをPC幅とスマホ幅で撮る（確認用）
import sys
from playwright.sync_api import sync_playwright
from PIL import Image
url, out, sels = sys.argv[1], sys.argv[2], sys.argv[3:]
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    for name, w in [('pc', 1280), ('sp', 390)]:
        pg = b.new_page(viewport={'width': w, 'height': 900})
        pg.goto(url, wait_until='networkidle')
        pg.add_style_tag(content='.top{position:static!important}')
        pg.evaluate("document.querySelectorAll('.rv,.up').forEach(e=>e.classList.add('in'));document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
        pg.wait_for_timeout(1500)
        print(name, 'scrollWidth', pg.evaluate('document.documentElement.scrollWidth'))
        for s in sels:
            f = f'{out}/{s.strip("#")}_{name}.png'
            pg.locator(s).screenshot(path=f)
            im = Image.open(f); im.thumbnail((900, 6000)); im.convert('RGB').save(f.replace('.png', '.jpg'), quality=70)
    b.close()
