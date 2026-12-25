"""lp/ の中のLPを、会社サーバー用に dist/lp/ へ組み立てる。
使い方: build_lp.py [--all]
  --all なし … lp/publish.json で publish が true のLPだけ（本番へ送る分）
  --all あり … 全部（点検用。サーバーへは送らない）
index が true のLPだけ、検索に出す設定に替える。ルールに合わない物が1つでもあれば、組み立てずに止める。
"""
import hashlib
import json
import pathlib
import re
import shutil
import sys

SRC, OUT = pathlib.Path('lp'), pathlib.Path('dist/lp')
ALL = '--all' in sys.argv
OK_EXT = {'.html', '.css', '.js', '.jpg', '.jpeg', '.png', '.webp', '.svg', '.gif', '.woff2'}
NOINDEX = '<meta name="robots" content="noindex, nofollow">'
INDEX = '<meta name="robots" content="index, follow, max-image-preview:large">'
conf = json.loads((SRC / 'publish.json').read_text(encoding='utf-8'))
bad = []

dirs = {p.name for p in SRC.iterdir() if p.is_dir()}
if extra := [p.name for p in SRC.iterdir() if not p.is_dir() and p.name != 'publish.json']:
    bad.append(f'lp/ の直下に、フォルダ以外の物がある: {extra}')
if dirs != set(conf):
    bad.append(f'lp/ のフォルダと publish.json が合わない: {sorted(dirs ^ set(conf))}')
for slug in sorted(dirs):
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug):
        bad.append(f'フォルダ名は半角英小文字・数字・ハイフンだけ: {slug}')
    if not (SRC / slug / 'index.html').is_file():
        bad.append(f'index.html が無い: {slug}')
    for f in (SRC / slug).rglob('*'):
        if f.is_symlink() or (f.is_file() and (f.suffix.lower() not in OK_EXT or not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9._-]*', f.name))):
            bad.append(f'置いてよい種類・名前ではない: {f.as_posix()}')
for slug, c in conf.items():
    if set(c) != {'publish', 'index'} or not all(isinstance(v, bool) for v in c.values()):
        bad.append(f'publish.json の {slug} は publish と index を true か false で書く')
if bad:
    sys.exit('ルールに合わないので止めます:\n- ' + '\n- '.join(bad))

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
for slug, c in conf.items():
    if not (ALL or c['publish']):
        continue
    src, out = SRC / slug, OUT / slug
    shutil.copytree(src, out)
    html = (src / 'index.html').read_text(encoding='utf-8')
    if html.count(NOINDEX) != 1:
        sys.exit(f'{slug}: 検索に出さない設定の行が1つだけあることを前提にしている')
    if c['index']:
        html = html.replace(NOINDEX, INDEX)

    # 会社サーバーは画像を長く覚えさせるので、中身が変わったら別の名前に見えるよう指紋を付ける
    def versioned(m):
        f = src / m.group(2)
        if not f.is_file():
            sys.exit(f'{slug}: ファイルが無い: {m.group(2)}')
        return f'{m.group(1)}"{m.group(2)}?v={hashlib.sha1(f.read_bytes()).hexdigest()[:10]}"'
    html = re.sub(r'((?:src|href)=)"((?:images/[^"?#]+|[A-Za-z0-9._-]+\.(?:js|css)))"', versioned, html)
    (out / 'index.html').write_text(html, encoding='utf-8', newline='\n')
    print(f'組み立て: {slug}（検索に{"出す" if c["index"] else "出さない"}）')
print('送る対象:', ' '.join(s for s, c in conf.items() if c['publish']) or 'なし')
