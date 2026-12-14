"""玄関見積LPを会社サーバー用に組み立てる。

GitHub Pages では index.html が data.json を読みに行くが、会社サーバーには
index.html と img/ だけを置く。data.json の中身は window.__DATA として
index.html に埋め込む（ページはもともと __DATA があればそれを使う作り）。

会社サーバーは画像を7日間キャッシュさせる（Cache-Control: max-age=604800）。
同じ名前の写真を差し替えても閲覧者に古い写真が残らないよう、
画像の参照に中身の指紋（?v=ハッシュ先頭10桁）を付ける。
"""
import hashlib
import json
import pathlib
import re
import shutil
import sys

SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'genkan-mitsumori')
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else 'dist/genkan-mitsumori')
MARKER = 'if (window.__DATA) start(window.__DATA);'

html = (SRC / 'index.html').read_text(encoding='utf-8')
# 会社サーバーには HTML と img/ のみ転送する。
html = html.replace('<link rel="stylesheet" href="v2.css">', '<style>\n' + (SRC / 'v2.css').read_text(encoding='utf-8') + '\n</style>')
data = json.loads((SRC / 'data.json').read_text(encoding='utf-8'))

if html.count(MARKER) != 1:
    sys.exit('index.html に window.__DATA を読む行が1つだけあることを前提にしている。見つからないので止める')

missing = set()
versions = {}


def versioned(ref):
    """img/... の参照に ?v=指紋 を付ける。ファイルが無ければ記録して止める材料にする"""
    if ref not in versions:
        f = SRC / ref
        if not f.is_file():
            missing.add(ref)
            return ref
        versions[ref] = ref + '?v=' + hashlib.sha1(f.read_bytes()).hexdigest()[:10]
    return versions[ref]


def walk(v):
    if isinstance(v, str) and v.startswith('img/'):
        return versioned(v)
    if isinstance(v, dict):
        return {k: walk(x) for k, x in v.items()}
    if isinstance(v, list):
        return [walk(x) for x in v]
    return v


data = walk(data)
# 画面に直接書いてある画像（ロゴ・代表写真・マドラボなど）
html = re.sub(r'((?:src|href)=")(img/[^"?#]+)"', lambda m: m.group(1) + versioned(m.group(2)) + '"', html)

# 参照している画像が1枚でも無ければ、本番へ送る前に止める
if missing:
    sys.exit('画像が見つからない: ' + ', '.join(sorted(missing)[:20]))

# </script> や <!-- がデータ中にあってもページが壊れないようにする
js = (json.dumps(data, ensure_ascii=False, separators=(',', ':'))
      .replace('</', r'<\/').replace('<!--', r'<\!--'))
pos = html.rfind('<script', 0, html.index(MARKER))
html = html[:pos] + '<script>window.__DATA=' + js + ';</script>\n' + html[pos:]

# アクセス解析（GA4「公式」）。会社サーバー版にだけ入れ、GitHub Pages の試験用の写しには入れない
GA_ID = 'G-9WQ5XXEYR8'
# 社員のブラウザ（?staff=1 で印を付けたもの）は、ページを開いた記録から traffic_type=internal を付ける。
# GA4 のテスト中フィルタ「Internal Traffic」がこれを見分け、週次の数からは外す（analytics.js も同じ印を見る）
# ページの変数と重ならないよう、即時関数の中で設定を作って渡す
GA_CONFIG = ("(function(){var c={};try{var s=location.search,k='fk_genkan_staff';"
             "if(/[?&]staff=1(&|$)/.test(s))localStorage.setItem(k,'1');"
             "if(/[?&]staff=0(&|$)/.test(s))localStorage.removeItem(k);"
             "if(localStorage.getItem(k)==='1')c.traffic_type='internal';}catch(e){}"
             "gtag('config','" + GA_ID + "',c);})();")
GA_HEAD = ('<script async src="https://www.googletagmanager.com/gtag/js?id=' + GA_ID + '"></script>\n'
           '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
           "gtag('js',new Date());" + GA_CONFIG + "</script>\n")
analytics = (pathlib.Path(__file__).parent / 'analytics.js').read_text(encoding='utf-8')
if '</script' in analytics.lower():
    sys.exit('analytics.js に </script が含まれていて、ページに埋め込めない')
if html.count('</head>') != 1 or html.count('</body>') != 1:
    sys.exit('index.html の </head> か </body> が1つではないので、計測を差し込めない')
html = html.replace('</head>', GA_HEAD + '</head>', 1)
html = html.replace('</body>', '<script>\n' + analytics + '</script>\n</body>', 1)

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
(OUT / 'index.html').write_text(html, encoding='utf-8', newline='\n')
shutil.copytree(SRC / 'img', OUT / 'img')
print(f'built {OUT}/index.html ({len(html.encode("utf-8")):,} bytes), images referenced: {len(versions)}')
