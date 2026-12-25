"""西日対策LPを会社サーバー用に組み立てる。
shade/index.html は検索に出さない・計測なしの写し（GitHub Pages で確認するためのもの）。
会社サーバー版では、検索に出す設定に替え、計測タグを入れ、画像の参照に中身の指紋を付ける。
"""
import hashlib
import pathlib
import re
import shutil
import sys

SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'shade')
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else 'dist/shade')
HERE = pathlib.Path(__file__).parent
html = (SRC / 'index.html').read_text(encoding='utf-8')


def swap(old, new):
    global html
    if html.count(old) != 1:
        sys.exit(f'目印が1つだけあることを前提にしている（{html.count(old)}件）: {old}')
    html = html.replace(old, new)


swap('<meta name="robots" content="noindex, nofollow">', '<meta name="robots" content="index, follow, max-image-preview:large">')
swap('<!-- 計測タグの場所 -->', (HERE / 'tags_head.html').read_text(encoding='utf-8').strip())
swap('<!-- 計測タグの場所（本文の先頭） -->', (HERE / 'tags_body.html').read_text(encoding='utf-8').strip())

missing = []


def versioned(m):
    f = SRC / m.group(1)
    if not f.is_file():
        missing.append(m.group(1))
        return m.group(0)
    return f'src="{m.group(1)}?v={hashlib.sha1(f.read_bytes()).hexdigest()[:10]}"'


html = re.sub(r'src="(images/[^"?#]+)"', versioned, html)
if missing:
    sys.exit('画像が見つからない: ' + ', '.join(missing))
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
(OUT / 'index.html').write_text(html, encoding='utf-8', newline='\n')
shutil.copytree(SRC / 'images', OUT / 'images')
print(f'組み立て完了: {OUT}/index.html')
