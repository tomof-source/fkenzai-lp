"""組み立てた dist/lp/ を、送る前にルールとブラウザで確かめる。1つでも落ちたら終了コード1。
使い方: check_lp.py [画面写真を置くフォルダ]
"""
import json
import mimetypes
import pathlib
import re
import sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path('dist/lp').resolve()
SHOTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
conf = json.loads(pathlib.Path('lp/publish.json').read_text(encoding='utf-8'))
slugs = sorted(p.name for p in ROOT.iterdir())
bad, froms = [], {}

for slug in slugs:
    html = (ROOT / slug / 'index.html').read_text(encoding='utf-8')
    url = f'https://f-kenzai.com/lp/{slug}/'
    def ng(x): bad.append(f'{slug}: {x}')
    if f'<link rel="canonical" href="{url}">' not in html: ng('正式なURLの宣言が無い')
    if (conf[slug]['index'] is True) != ('content="index, follow' in html): ng('検索の設定が publish.json と違う')
    if re.search(r'lin\.ee|line\.me/', html): ng('LINEの直通リンクが残っている')
    if 'github.io' in html: ng('確認用サイトのURLが残っている')
    if 'track.js?v=' not in html: ng('計測の部品（track.js）が入っていない')
    fr = set(re.findall(r'official-line/\?line_from=([a-z0-9_]+)', html))
    if len(fr) != 1 or len(re.findall('official-line/', html)) != len(re.findall(r'official-line/\?line_from=', html)):
        ng(f'LINEの印（line_from）は1つに決めて全部に付ける: {sorted(fr)}')
    want = slug.replace('-', '_') + '_lp'
    if fr != {want}: ng(f'LINEの印がフォルダ名と合わない: {sorted(fr)}（正は {want}）')
    for x in fr:
        if x in froms: ng(f'LINEの印が {froms[x]} と同じ: {x}')
        froms[x] = slug
    for t in re.findall(r'<a [^>]*js_gtm_line_click[^>]*>', html):
        if 'href="https://f-kenzai.com/official-line/?line_from=' not in t: ng(f'LINEの印が付いたボタンの行き先が違う: {t[:120]}')
    for t in re.findall(r'<a [^>]*official-line/[^>]*>', html):
        if 'js_gtm_line_click' not in t: ng(f'LINEのボタンに計測の印が無い: {t[:120]}')
    if ext := re.findall(r'<(?:img|script|link rel="stylesheet")[^>]+(?:src|href)="(https?://(?!fonts\.g)[^"]+)', html):
        ng(f'CSS・JS・画像がLPのフォルダの外にある: {ext[:3]}')
    for f in (ROOT / slug).rglob('*'):
        sirusi = {'.jpg': b'Exif\x00\x00', '.jpeg': b'Exif\x00\x00', '.png': b'eXIf', '.webp': b'EXIF'}.get(f.suffix.lower())
        if sirusi and sirusi in (f.read_bytes()[:65536] if f.suffix.lower() in ('.jpg', '.jpeg') else f.read_bytes()):
            ng(f'写真に撮影情報（位置など）が残っている: {f.name}')


def route(r, sent):
    u = r.request.url.split('?')[0]
    if u.startswith('https://f-kenzai.com/lp/'):
        f = ROOT / (u[len('https://f-kenzai.com/lp/'):] + ('index.html' if u.endswith('/') else ''))
        if f.is_file():
            return r.fulfill(body=f.read_bytes(), content_type=mimetypes.guess_type(f.name)[0] or 'application/octet-stream')
        sent.append('無いファイル ' + u)
        return r.fulfill(status=404)
    if u.startswith('https://fonts.g'):
        return r.continue_()
    sent.append(r.request.url)
    return r.abort()  # 試験の記録を本番の数字に混ぜない


with sync_playwright() as p:
    b = p.chromium.launch()
    for slug in slugs:
        for w in (360, 390, 768, 1366):
            pg, sent = b.new_page(viewport={'width': w, 'height': 844}), []
            pg.route('**/*', lambda r: route(r, sent))
            pg.on('pageerror', lambda e: bad.append(f'{slug} 幅{w}: 画面のエラー {e}'))
            pg.goto(f'https://f-kenzai.com/lp/{slug}/', wait_until='load')
            pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo({top:y,behavior:'instant'});await new Promise(r=>setTimeout(r,50))}scrollTo({top:0,behavior:'instant'})}")
            pg.wait_for_timeout(500)
            r = pg.evaluate("""()=>{const a=[...document.querySelectorAll('a[href]')],k=x=>x.getAttribute('href');return {
              broken:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src.slice(0,90)),
              over:document.documentElement.scrollWidth>innerWidth,
              line:a.filter(x=>x.classList.contains('js_gtm_line_click')).length,
              tel:a.filter(x=>x.classList.contains('js_gtm_tel_click')).length,
              untagged:a.filter(x=>/official-line|^tel:/.test(k(x))&&!/js_gtm_/.test(x.className)).map(k),
              anchors:a.filter(x=>k(x).length>1&&k(x)[0]=='#'&&!document.getElementById(k(x).slice(1))).map(k)}}""")
            def ng(x): bad.append(f'{slug} 幅{w}: {x}')
            if r['broken']: ng(f"出ない画像 {r['broken']}")
            if r['over']: ng('横にはみ出している')
            if r['untagged']: ng(f"計測の印が無いボタン {r['untagged']}")
            if r['anchors']: ng(f"ページ内リンクの行き先が無い {r['anchors']}")
            if not r['tel']: ng('電話のボタンが無い')
            if not any('GTM-KSK62JN' in x for x in sent): ng('会社サイトで開いても計測が動かない')
            if miss := [x for x in sent if x.startswith('無い')]: ng(str(miss))
            print(f"{slug} 幅{w}: LINE {r['line']} 電話 {r['tel']}")
            if SHOTS and w in (390, 1366):
                SHOTS.mkdir(parents=True, exist_ok=True)
                pg.screenshot(path=str(SHOTS / f'{slug}_{w}.png'), full_page=True)
            pg.close()
    b.close()
if bad:
    sys.exit('送らずに止めます:\n- ' + '\n- '.join(bad))
print(f'確認OK（{len(slugs)}本）')
