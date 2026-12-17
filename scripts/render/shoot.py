import sys
# Usage: serve this folder (python3 -m http.server 8765), then: python3 shoot.py <chrome path> <output dir>
from playwright.sync_api import sync_playwright
views = {
 'hero':  'cam=-620,360,620&tgt=0,-30,190',
 'cut':   'cam=-600,40,105&tgt=0,20,105&cut=1&fov=28',
 'close': 'cam=-300,190,390&tgt=0,10,170',
}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=sys.argv[1], args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width':1600,'height':1000})
    pg.on('console', lambda m: print('console:', m.text))
    pg.on('pageerror', lambda e: print('err:', e))
    for k,q in views.items():
        pg.goto(f'http://localhost:8765/render.html?{q}')
        pg.wait_for_function("document.title==='done'", timeout=120000)
        pg.screenshot(path=f'{sys.argv[2]}/rev5_{k}.jpg', type='jpeg', quality=90)
        print('ok',k)
    b.close()
