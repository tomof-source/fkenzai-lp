"""LPの見た目と文章が、会社の決まりどおりかを確かめる。×（不合格）が1つでもあれば終了コード1。

使い方
  python -X utf8 tools/lp-base/check_page.py lp/フォルダ名/index.html
  python -X utf8 tools/lp-base/check_page.py https://f-kenzai.com/lp/フォルダ名/     公開中のページ
  うしろに --shots 置き場所 を付けると、390と1366の画面写真も撮る
  うしろに --quick を付けると、調べる幅を6つに減らす（作っている途中の確認用）

80通りの幅で2分ほどかかる。QRを読むには opencv-python（cv2）が要る。
× は直すまで進まない。△ は人の目で見て、直すか残すかを決める。
"""
import argparse
import collections
import datetime as dt
import hashlib
import pathlib
import re
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')
ap = argparse.ArgumentParser()
ap.add_argument('page')
ap.add_argument('--shots')
ap.add_argument('--quick', action='store_true')
A = ap.parse_args()
WEB = A.page.startswith('https://')
if WEB and not A.page.endswith('/'):
    A.page += '/'
FILE = None if WEB else pathlib.Path(A.page).resolve()
if not WEB and not FILE.is_file():
    sys.exit(f'ページのファイルが見つからない：{A.page}（リポジトリのいちばん上のフォルダで動かす）')
URL = A.page if WEB else FILE.as_uri()
SLUG = URL.rstrip('/').split('/')[-1 if WEB else -2]
WIDTHS = (360, 390, 430, 768, 1024, 1366) if A.quick else sorted({*range(320, 1000, 10), 375, 393, 412, 768, 1024, 1100, 1200, 1280, 1366, 1440, 1536, 1920})
ng, warn = collections.OrderedDict(), collections.OrderedDict()


def add(box, what, w=None):
    box.setdefault(what, [])
    if w: box[what].append(w)


# 画面に出ている文字を1つずつ測り、行の替わり目と、文の終わりを調べる
CHARS = r"""()=>{
const cs=[],w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT),r=document.createRange();
const vis=e=>e.checkVisibility?e.checkVisibility({visibilityProperty:true}):e.getClientRects().length;
while(w.nextNode()){const n=w.currentNode,e=n.parentElement;if(e.closest('script,style,svg,noscript,dialog')||!vis(e))continue;
 const b=e.closest('p,dd,dt,li,td,th,small,blockquote,figcaption,summary,h1,h2,h3,h4,a,button,div');
 for(let i=0;i<n.length;i++){if(!n.data[i].trim())continue;r.setStart(n,i);r.setEnd(n,i+1);const q=r.getBoundingClientRect();if(q.width)cs.push({c:n.data[i],t:q.top,b:q.bottom,l:q.left,r:q.right,n,e,k:b,s:i&&!n.data[i-1].trim()})}}
const say=i=>cs.slice(Math.max(0,i-9),i+1).map(x=>x.c).join('')+'｜'+cs.slice(i+1,i+9).map(x=>x.c).join('');
const o={ten:[],naka:[],go:[],bun:[],small:[],last:[],hon:[],kire:[],kie:[],foto:[]},main=document.querySelector('main')||document.body;
let len=0;
for(let i=0;i<cs.length-1;i++){const a=cs[i],b=cs[i+1],same=a.k===b.k;len++;
 const br=b.t>=a.b-3&&same;
 if(b.t>=a.b-3&&a.c=='、')o.ten.push(say(i));
 if(b.t>=a.b-3&&a.c=='・'&&!a.e.closest('.pc-line'))o.naka.push(say(i));
 if(br&&a.n===b.n&&!b.s&&!/[、。，．！？!?）」』】・\/／ー〜–℃％%㎡-]/.test(a.c)&&!/[（「『【]/.test(b.c))o.go.push(say(i));
 // 折れてよい印（wbr）の所でも、数字と単位の途中、小さい字や伸ばす棒の前では折らない
 else if(br&&a.e.closest('.copy,h1,h2,h3,h4')&&a.e.closest('.copy,h1,h2,h3,h4')===b.e.closest('.copy,h1,h2,h3,h4')&&(/\d/.test(a.c)&&/[\d,.万千億円％%a-zA-Zミセ年月日時分秒窓枚回件色社人階重畳台か倍割度つ℃°㎡㎥\/]/.test(b.c)||/[,.約]/.test(a.c)&&/\d/.test(b.c)||/[万千億]/.test(a.c)&&/[\d円]/.test(b.c)||/[ぁぃぅぇぉっゃゅょゎァィゥェォッャュョー]/.test(b.c)||/[A-Za-z0-9]/.test(a.c)&&/[-‐A-Za-z0-9]/.test(b.c)||/[-‐]/.test(a.c)&&/[A-Za-z0-9]/.test(b.c)||!/[、。！？!?）)・／/]/.test(a.c)&&/^(られ|れます|れた|れて|たら|たり|なかっ|なけれ|ます(?!ます)|まし|ませ|づら)/.test(cs.slice(i+1,i+5).map(x=>x.c).join(''))))o.go.push(say(i));
 if(!br&&same&&a.c=='。'&&!/[（）」]/.test(b.c)&&main.contains(a.e)&&Math.abs(b.t-a.t)<4)o.bun.push(say(i));
 if(br||!same){if(br&&!same)len=0}
}
// 最後の行が3文字以下
let g=[];const flush=()=>{if(g.length>1&&g[g.length-1].length<4)o.last.push(g.join('｜'));g=[]};
for(let i=0;i<cs.length;i++){const x=cs[i],y=cs[i-1],cp=x.e.closest('.copy');if(!cp){flush();continue}
 if(!y||y.e.closest('.copy')!==cp){flush();g=[x.c]}else if(x.t>=y.b-3)g.push(x.c);else g[g.length-1]+=x.c}
flush();
const fs=new Map();cs.forEach(x=>{const s=parseFloat(getComputedStyle(x.e).fontSize),lim=x.e.closest('nav')?12:13;if(s<lim-.05)fs.set(x.e,s)});
fs.forEach((s,e)=>o.small.push(s.toFixed(1)+'px '+e.textContent.trim().slice(0,20)));
cs.forEach(x=>{if(x.e.closest('main p,main dd')&&x.e.closest('.copy')&&!x.e.closest('small,blockquote,figure,figcaption')){const s=parseFloat(getComputedStyle(x.e).fontSize);if(s<15.95&&!fs.has(x.e)){fs.set(x.e,s);o.hon.push(s.toFixed(1)+'px '+x.e.textContent.trim().slice(0,20))}}});
document.querySelectorAll('svg text').forEach(e=>{if(!vis(e)||e.closest('dialog')||!e.textContent.trim())return;const m=e.getScreenCTM(),s=m?parseFloat(getComputedStyle(e).fontSize)*Math.hypot(m.a,m.b):99;if(s&&s<12.5)o.small.push('図の中 '+s.toFixed(1)+'px '+e.textContent.trim().slice(0,20))});
// 箱からはみ出して、切れて読めない文字
const lim=new Map(),W=innerWidth;const edge=e=>{if(lim.has(e))return lim.get(e);let m=W,p=e;while(p&&p!==document.documentElement){const o=getComputedStyle(p).overflowX;if(/auto|scroll/.test(o)&&p!==document.body){m=1e9;break}if(/hidden|clip/.test(o)&&p!==document.body)m=Math.min(m,p.getBoundingClientRect().right);p=p.parentElement}lim.set(e,m);return m};
const cut=new Set();cs.forEach((x,i)=>{if(!cut.has(x.e)&&x.r>edge(x.e)+2){cut.add(x.e);o.kire.push(say(i))}});
// 隠れていて見えない文字
const kw=document.createTreeWalker(document.querySelector('main')||document.body,NodeFilter.SHOW_TEXT);while(kw.nextNode()){const n=kw.currentNode,e=n.parentElement;if(n.data.trim().length<4||e.closest('script,style,noscript,dialog,template,svg title,svg desc'))continue;if(!e.checkVisibility({visibilityProperty:true,opacityProperty:true}))o.kie.push(n.data.trim().slice(0,30))}
o.foto=[...document.querySelectorAll('main figure img')].filter(i=>!i.closest('button,a')&&i.getBoundingClientRect().width>150).map(i=>i.getAttribute('src'));
o.flex=[...document.querySelectorAll('wbr')].filter(x=>/flex|grid/.test(getComputedStyle(x.parentElement).display)).map(x=>x.parentElement.textContent.trim().slice(0,20));
o.kigo=cs.length?(document.body.innerText.match(/&(?:amp|nbsp|lt|gt|quot|#\d+);/g)||[]):[];
const lines=e=>{const t=[];cs.filter(x=>e.contains(x.e)).forEach(x=>{if(!t.length||x.t>=t[t.length-1].b-3)t.push({b:x.b,s:x.c});else t[t.length-1].s+=x.c});return t.map(x=>x.s)};
o.heads=[];document.querySelectorAll('main :is(h1,h2,h3,h4)').forEach(h=>{const u=[...h.querySelectorAll('.unit')];if(u.length)u.forEach(x=>{const l=lines(x);if(l.length>1)o.heads.push(h.tagName+' '+l.join('｜'))});else if(h.tagName=='H1')o.heads.push('h1 の題に class="unit" が無いので、行数を調べられない');else{const br=h.querySelectorAll('br').length,l=lines(h);if(l.length>1+br)o.heads.push(h.tagName+' '+l.join('｜'))}});
o.tap=[...document.querySelectorAll('a[href],button,summary')].filter(e=>vis(e)&&!e.closest('dialog')).map(e=>[e,e.getBoundingClientRect()]).filter(([e,q])=>q.width&&q.height<43.5&&!(getComputedStyle(e).display=='inline')).map(([e,q])=>Math.round(q.height)+'px '+e.textContent.trim().slice(0,16));
o.sw=document.documentElement.scrollWidth;o.H=document.documentElement.scrollHeight;
o.img=[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.getAttribute('src')).map(i=>i.getAttribute('src'));
return o}"""

MIERU = """()=>{const t=[];document.querySelectorAll('details').forEach(d=>d.open=true);const w=document.createTreeWalker(document.querySelector('main'),NodeFilter.SHOW_TEXT);while(w.nextNode()){const e=w.currentNode.parentElement;if(!e.closest('script,style,noscript,dialog')&&e.checkVisibility({visibilityProperty:true,opacityProperty:true}))t.push(w.currentNode.data.trim())}return t}"""


def block(route):
    u = route.request.url
    if u.startswith(('file:', 'data:', 'https://fonts.g', 'https://f-kenzai.com/lp/')): return route.continue_()
    return route.abort()  # 点検の記録を、本番の数字に混ぜない


with sync_playwright() as p:
    b = p.chromium.launch()

    def page(w, **kw):
        c = b.new_context(reduced_motion='reduce', viewport={'width': w, 'height': 844 if w < 700 else 768}, **kw)
        c.route('**/*', block)
        g = c.new_page()
        g.on('pageerror', lambda e: add(ng, f'画面のエラー：{e}', w))
        return c, g

    c, g = page(390)
    g.goto(URL); g.wait_for_timeout(500)
    html = g.content() if WEB else FILE.read_text(encoding='utf-8')
    c.close()
    if '<main' not in html: sys.exit('ページに <main> が無い。アドレスか、ファイルを確かめる')

    for w in WIDTHS:
        c, g = page(w)
        g.goto(URL)
        try: g.evaluate('document.fonts.ready.then(()=>1)')
        except Exception: pass
        g.wait_for_timeout(350)
        if w in (390, 1366): print(f'幅{w} の長さ {g.evaluate("document.documentElement.scrollHeight"):,}px（上限は無い。前の版と比べる目安）')
        g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true);document.querySelectorAll('img').forEach(i=>i.loading='eager')")
        g.wait_for_timeout(120)
        r = g.evaluate(CHARS)
        if r['sw'] > w: add(ng, '横にはみ出している', w)
        for x in r['ten']: add(ng, f'読点で行が終わっている：{x}', w)
        for x in r['go']: add(ng, f'語の途中で折れている：{x}', w)
        for x in r['bun']: add(ng, f'句点のあとで改行していない：{x}', w)
        for x in r['img']: add(ng, f'出ない画像：{x}', w)
        for x in r['kire']: add(ng, f'文字が箱からはみ出して切れている：{x}', w)
        for x in r['kie']: add(ng, f'隠れていて見えない文がある：{x}', w)
        for x in set(r['kigo']): add(ng, f'記号が文字のまま出ている：{x}', w)
        for x in r['flex']: add(ng, f'横並びの箱（flex）の中に、じかに wbr がある。span で囲む：{x}', w)
        for x in r['naka']: add(warn, f'中黒で行が終わっている：{x}', w)
        if w >= 360:
            for x in r['heads']: add(ng, f'題や見出しが1行に収まっていない：{x}', w)
            for x in r['small']: add(ng, f'文字が小さい（13px未満。下のバーは12px未満）：{x}', w)
            for x in r['hon']: add(warn, f'本文が16px未満（お客様の声は15pxまでよい）：{x}', w)
            for x in r['tap']: add(ng, f'押す所の高さが44px未満：{x}', w)
            for x in r['last']: add(warn, f'最後の行が3文字以下：{x}', w)
        if w == 390:
            n = g.locator('button[aria-haspopup]').count(); dead = 0
            for i in range(n):
                t = g.locator('button[aria-haspopup]').nth(i)
                try:
                    t.scroll_into_view_if_needed(timeout=2000); t.click(position={'x': 40, 'y': 60}, timeout=2000); g.wait_for_timeout(60)
                    if not g.evaluate("()=>{const d=document.querySelector('dialog[open]'),i=d&&d.querySelector('img');return !!i&&i.naturalWidth>0}"): dead += 1
                    g.keyboard.press('Escape'); g.wait_for_timeout(40)
                except Exception: dead += 1
            print(f'写真の拡大 {n}枚')
            for x in r['foto']: add(warn, f'押しても大きくならない写真：{x}', w)
            if dead: add(ng, f'押しても大きくならない写真が{dead}枚ある', w)
        if A.shots and w in (390, 1366):
            pathlib.Path(A.shots).mkdir(parents=True, exist_ok=True)
            g.evaluate("scrollTo(0,0)")
            g.screenshot(path=str(pathlib.Path(A.shots) / f'{SLUG}_{w}_zenbu.png'), full_page=True)
        c.close()

    # JavaScript が動かなくても、本文が読めるか
    c, g = page(390); g.goto(URL); on = g.evaluate(MIERU); c.close()
    c, g = page(390, java_script_enabled=False); g.goto(URL); off = g.evaluate(MIERU); c.close()
    for x in sorted({x for x in on if len(x) > 3} - set(off)): add(ng, f'JavaScriptが動かないと見えない文：{x[:40]}')

    # 下のバーの時間外の表示（月〜土 8〜17時が受付。見る人の端末の時刻帯に引きずられないか）
    if 'id="bar-tel-note"' in html:
        jst = dt.timezone(dt.timedelta(hours=9))
        for tz in ('Asia/Tokyo', 'America/New_York'):
            for name, t, night in (('月7:59', (2026, 12, 28, 7, 59), 1), ('月8:00', (2026, 12, 28, 8, 0), 0), ('月16:59', (2026, 12, 28, 16, 59), 0),
                                   ('月17:00', (2026, 12, 28, 17, 0), 1), ('土10:00', (2026, 12, 26, 10, 0), 0), ('日10:00', (2026, 12, 27, 10, 0), 1)):
                c, g = page(390, timezone_id=tz)
                g.clock.install(time=dt.datetime(*t, tzinfo=jst)); g.goto(URL); g.wait_for_timeout(80)
                if ('時間外' in g.inner_text('#bar-tel-note')) != bool(night): add(ng, f'受付時間外の表示が違う：{name}（端末の時刻帯 {tz}）')
                c.close()
    else: add(warn, '下のバーに、受付時間外の表示が無い')
    b.close()

# HTMLの中身
body = re.sub(r'<(script|style)\b[\s\S]*?</\1>|<!--[\s\S]*?-->', '', html[html.index('<body'):])
text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', body))
own = re.sub(r'<[^>]+>', '', re.sub(r'<blockquote[\s\S]*?</blockquote>', '', body))  # お客様の声は、原文のままなので外す
if len(re.findall(r'<h1\b', body)) != 1: add(ng, 'h1 が1つではない')
if html.count('name="robots"') != 1: add(ng, '検索の設定（robots）が1つではない')
for t in re.findall(r'<img\b[^>]*>', body):
    if not re.search(r'\balt="', t): add(ng, f'写真に説明（alt）が無い：{t[:80]}')
for x in ('無料診断', '見立て', '九州プラスト', '結論です', 'ポイントは', 'いかがでしょうか', 'いかがでしたか', 'ですね', '…', '・・・', '圧倒的'):
    if x in own: add(ng, f'使わない言葉：{x}')
for m in re.finditer('九州唯一', text):
    if not re.match('九州唯一の推奨施工店', text[m.start():]) or '内窓プラスト' not in text[max(0, m.start() - 30):m.start()]: add(ng, f'九州唯一 は「内窓プラスト」の「九州唯一の推奨施工店」の形だけで使う：{text[max(0, m.start() - 12):m.end() + 8]}')
for k, x in (('class="[^"]*pc_qr', 'パソコンの札（pc_qr）'), ('<nav\\b[^>]*sticky', '下のバー（nav.sticky）')):
    if not re.search(k, body): add(ng, f'{x}が無い')
if re.search('なんです(?!か)', own): add(ng, '使わない言葉：なんです')
for m in re.finditer(r'九州(?:\s*(?:No|NO|no)[.．]?\s*[1１]|ナンバー\s?(?:ワン|1)|で?の?\s*[1１一]位|(?:で|の)?(?:(?:いちばん|一番)(?![寒暑南北東西高低古雪雨早遅])|最多|随一)|一(?![円部帯律緒])|トップ)', text):
    if '施工実績' not in text[max(0, m.start() - 8):m.start()]: add(ng, f'九州No.1 の前に、施工実績 が無い：{' '.join(text[max(0, m.start() - 12):m.end() + 4].split())}')
import kimari
for m, x in kimari.page(html): add(ng if m == '×' else warn, x)
osoi = [t for t in re.findall(r'<img\b[^>]*>', body)[1:] if 'loading="lazy"' not in t]
if osoi: add(warn, f'後から読み込む印（loading="lazy"）の無い写真が{len(osoi)}枚ある（最初の写真だけは付けない）')
if not WEB:
    try:
        import cv2
        import numpy as np
        for x in sorted(set(re.findall(r'<img\b[^>]*src="(images/[^"?]+)', body))):
            f = FILE.parent / x
            pic = cv2.imdecode(np.frombuffer(f.read_bytes(), np.uint8), cv2.IMREAD_GRAYSCALE) if f.is_file() and 'line-qr' not in x else None
            if pic is not None and np.bincount(pic.ravel()).max() >= pic.size * .9: add(ng, f'仮の写真（1色）のまま：{x}')
    except ImportError: add(warn, '仮の写真を調べられなかった（opencv-python が無い）')
for x in ('絶対', '最高', '必ず', '完全', '「', '全国1位', 'No.1'):
    if n := own.count(x): add(warn, f'言い切りや決まりのある言葉：{x} が{n}か所（根拠と文脈を見る）')
place = lambda k: [re.search(r'data-place="([^"]+)"', t) for t in re.findall(rf'<a\b[^>]*{k}[^>]*>', body)]
for name, k in (('LINE', 'js_gtm_line_click'), ('電話', 'js_gtm_tel_click')):
    q = place(k); d = [x[1] for x in q if x]
    print(name, len(q), '本', d)
    if len(d) != len(q): add(warn, f'{name}のボタンに、場所の印（data-place）の無い物がある')
    if len(set(d)) != len(d): add(ng, f'{name}のボタンの場所の印が重なっている：{d}')
line, tel = ({x[1] for x in place(k) if x} for k in ('js_gtm_line_click', 'js_gtm_tel_click'))
for x in sorted(line - tel - {'pc_qr'}): add(ng, f'LINEのボタンの隣に、同じ場所の印の電話が無い：{x}')
for x in sorted(set(re.findall(r'href="(tel:[^"]*)', body)) - {'tel:0120914180'}): add(ng, f'電話の行き先が違う：{x}')
for x in sorted(set(re.findall(r'0120[-‐−ー–]?\d{2,4}[-‐−ー–]?\d{2,4}', text)) - {'0120-914-180'}): add(ng, f'電話番号の書き方が違う：{x}')
seen = collections.Counter(s.strip() for s in re.split(r'[。\n]', re.sub(r'<(?!/?(?:span|b|em|strong|wbr|a)\b)[^>]+>', '\n', body).replace('<wbr>', '')) if s.strip())
seen = collections.Counter({re.sub(r'<[^>]+>', '', k): v for k, v in seen.items()})
for s, n in seen.items():
    if n > 1 and len(s) >= 15 and not s.startswith('（月〜土'): add(warn, f'同じ文が{n}回ある：{s[:50]}')

# ページに見えない題名と、共有したときの画像、パソコンの札のQR
if '（原稿の「' in html: add(ng, '題名か説明が、土台を写したときの仮の文のまま')
og = re.search(r'<meta property="og:image" content="([^"]*)', html)
if not og or og[1] != f'https://f-kenzai.com/lp/{SLUG}/images/' + og[1].split('/')[-1]: add(ng, f'共有の画像（og:image）の場所が、このLPの物ではない：{og and og[1]}')
elif not WEB and not (FILE.parent / 'images' / og[1].split('/')[-1]).is_file(): add(ng, f'共有の画像が無い：images/{og[1].split("/")[-1]}（1200×630で作る）')
fuda = re.search(r'<a\b[^>]*pc_qr[\s\S]*?</a>', body)
qr = fuda and re.search(r'<img[^>]*src="([^"]+)"', fuda[0])
if fuda and not qr: add(ng, 'パソコンの札に、QRの画像が無い')
if qr:
    try:
        import cv2
        import numpy as np
        import urllib.parse
        import urllib.request
        if not WEB and og and (o := FILE.parent / 'images' / og[1].split('/')[-1]).is_file():
            big = cv2.imdecode(np.frombuffer(o.read_bytes(), np.uint8), cv2.IMREAD_COLOR)
            if big is None or big.shape[:2] != (630, 1200): add(ng, f'共有の画像が、横1200・縦630ではない：{"読めない" if big is None else big.shape[1::-1]}')
        raw = urllib.request.urlopen(urllib.parse.urljoin(URL, qr[1])).read()
        pic = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)
        to = next((t for z in (1, .5, 2) if (t := cv2.QRCodeDetector().detectAndDecode(cv2.resize(pic, None, fx=z, fy=z))[0])), '') if pic is not None else ''
        mark = SLUG.replace('-', '_') + '_lp'
        print('札のQRの飛び先', to or '（読み取れない）')
        if not re.fullmatch(rf'https://f-kenzai\.com/official-line/\?utm_source={mark}&utm_medium=qr&utm_campaign=\d{{4}}_\d\d', to): add(ng, f'札のQRの飛び先が、このLPの物ではない：{to or "読み取れない"}')
    except ImportError: add(warn, '札のQRを読めなかった（opencv-python が無い）。スマホで読んで確かめる')
    except OSError: add(ng, f'札のQRの画像が無い：{qr[1]}（make_qr.py で作る）')

# 防音LPを写して作ったときの、書き換え忘れ
if SLUG != 'bouon':
    for x in re.findall(r'(?:content|alt|aria-label)="([^"]*)"', html) + re.findall(r'<title>([^<]+)', html):
        if re.search('防音|内窓プラスト', x): add(warn, f'題名・説明・写真の説明に、防音の言葉がある（このLPの話ならよい）：{x[:50]}')
    top = pathlib.Path(__file__).resolve().parents[2] / 'lp/bouon/index.html'
    if top.is_file():
        atr = lambda h: {x for x in re.findall(r'(?:content|alt|aria-label)="([^"]{9,})"', h) + re.findall(r'<title>([^<]+)', h) if re.search('[ぁ-ん一-龥]', x)}
        same = {'電話とLINEの相談', 'LINE相談用QRコード'}
        for x in sorted(atr(html) & atr(top.read_text(encoding='utf-8')) - same): add(ng if x in html[:html.index('<body')] else warn, f'防音LPと同じ題名・説明・写真の説明：{x[:50]}')
    for x in ('line_from=bouon_lp', 'utm_source=bouon_lp'):
        if x in html: add(ng, f'防音LPの印が残っている：{x}')
    if '/lp/bouon/' in html[:html.index('<body')]: add(ng, 'head に、防音LPのアドレスが残っている')
    for x in ('/lp/bouon/', '9N9CLlM-CzM', '7o4YZfyc-o0'):
        if x in body: add(warn, f'防音LPへのリンクか、同じ動画がある（わざとならよい）：{x}')
    base = pathlib.Path(__file__).resolve().parents[2] / 'lp/bouon/images'
    if not WEB and base.is_dir():
        h = lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
        old = {h(f): f.name for f in base.iterdir() if f.is_file()}
        for f in sorted((FILE.parent / 'images').glob('*')):
            if f.is_file() and h(f) in old:
                add(ng if f.name in ('line-qr.png', 'og.jpg') else warn, f'防音LPと同じ画像：{f.name}')


def show(mark, box):
    for what, w in box.items():
        w = sorted(set(w))
        print(mark, what, f'（幅 {w[0]}〜{w[-1]} の{len(w)}通り）' if len(w) > 1 else f'（幅 {w[0]}）' if w else '')


show('△', warn); show('×', ng)
print(f'\n{SLUG}：{len(WIDTHS)}通りの幅を調べた。×{len(ng)}件、△{len(warn)}件。' + ('× を直してから、もう一度。' if ng else '合格。△ は人の目で見る。'))
sys.exit(bool(ng))
