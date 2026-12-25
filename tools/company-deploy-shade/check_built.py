"""組み立てた西日対策LPを、送る前にブラウザで確かめる。1つでも落ちたら終了コード1。"""
import functools
import http.server
import pathlib
import re
import sys
import threading
from playwright.sync_api import sync_playwright

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'dist/shade').resolve()
shots = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
html = (root / 'index.html').read_text(encoding='utf-8')
bad = []
LINE = 'https://f-kenzai.com/official-line/?line_from=shade_lp'

for pat, name in [
    (r'content="index, follow', '検索に出す設定'), (r'rel="canonical" href="https://f-kenzai\.com/shade/"', '正式なURL'),
    (r'GTM-KSK62JN', 'タグマネージャー'), (r'AW-819123164', 'Google広告のタグ'), (r'ytag\(', 'Yahoo!広告のタグ'), (r'mierucajs', 'ミエルカのタグ'),
]:
    if not re.search(pat, html):
        bad.append('見つからない: ' + name)
if 'lin.ee' in html:
    bad.append('LINEの直通リンクが残っている')
for f in (root / 'images').iterdir():
    if f.suffix == '.jpg' and b'Exif\x00\x00' in f.read_bytes()[:4096]:
        bad.append(f'写真に撮影情報（位置など）が残っている: {f.name}')


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(root)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{srv.server_port}/'
with sync_playwright() as p:
    b = p.chromium.launch()
    for w in (360, 390, 768, 1366):
        pg = b.new_page(viewport={'width': w, 'height': 844})
        # 試験の記録を本番の数字に混ぜないよう、外への通信は文字の読み込み以外すべて止める
        pg.route('**/*', lambda r: r.continue_() if r.request.url.startswith((base, 'https://fonts.g')) else r.abort())
        pg.on('pageerror', lambda e, w=w: bad.append(f'[{w}] 画面のエラー: {e}'))
        pg.goto(base, wait_until='load')
        pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo({top:y,behavior:'instant'});await new Promise(r=>setTimeout(r,60))}scrollTo({top:0,behavior:'instant'})}")
        pg.wait_for_timeout(700)
        r = pg.evaluate("""()=>{
          const vis=e=>e.getClientRects().length>0;
          const a=[...document.querySelectorAll('a')].filter(vis);
          const H=document.body.scrollHeight;
          const first=[...document.querySelectorAll('.inline-cta')][0].getBoundingClientRect().top+scrollY;
          return {broken:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),
            over:document.documentElement.scrollWidth>innerWidth || document.body.scrollWidth>innerWidth,
            line:a.filter(x=>x.classList.contains('js_gtm_line_click')).map(x=>x.href),
            tel:a.filter(x=>x.classList.contains('js_gtm_tel_click')).map(x=>x.getAttribute('href')),
            anchors:[...document.querySelectorAll('a[href^="#"]')].filter(x=>!document.getElementById(x.getAttribute('href').slice(1))).length,
            untagged:a.filter(x=>/official-line|^tel:/.test(x.getAttribute('href'))&&!/js_gtm_/.test(x.className)).length,
            pos:Math.round(first/H*100),screens:(H/innerHeight).toFixed(1)}}""")
        if r['broken']: bad.append(f"[{w}] 出ない画像: {r['broken']}")
        if r['over']: bad.append(f'[{w}] 横にはみ出している')
        if len(r['line']) != 4 or set(r['line']) != {LINE}: bad.append(f"[{w}] LINEのリンクが違う: {r['line']}")
        if len(r['tel']) != (4 if w <= 600 else 3) or set(r['tel']) != {'tel:0120914180'}: bad.append(f"[{w}] 電話のリンクが違う: {r['tel']}")
        if r['anchors']: bad.append(f'[{w}] 目次の行き先が無い')
        if r['untagged']: bad.append(f'[{w}] 計測の印が無いボタンがある')
        print(f"幅{w}: LINE {len(r['line'])} 電話 {len(r['tel'])} 最初の本文ボタン {r['pos']}% 長さ {r['screens']}画面")
        if shots and w in (390, 1366):
            shots.mkdir(parents=True, exist_ok=True)
            pg.screenshot(path=str(shots / f'top_{w}.png'))
            pg.screenshot(path=str(shots / f'full_{w}.png'), full_page=True)
        pg.close()
    b.close()
if bad:
    sys.exit('本番へ送らずに止めます:\n- ' + '\n- '.join(bad))
print('確認OK')
