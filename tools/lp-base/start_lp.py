"""新しいLPの作業用の土台を、防音LP（lp/bouon）から写して作る。

使い方  python -X utf8 tools/lp-base/start_lp.py フォルダ名 作業用の置き場所
・フォルダ名は半角英小文字・数字・ハイフンだけ。そのまま https://f-kenzai.com/lp/フォルダ名/ になる
・できる物は見た目の土台。文章は防音のままなので、そのまま載せない。原稿ができてから、Codexがこれをもとに作る
・正式なURLとLINEの印は、新しいLPの物に替わる。検索に出さない設定（noindex）は必ず入る
・防音の写真とパソコン用のQRは写さない（写真は悩みごとに変え、QRはLPごとに作る）
"""
import pathlib
import re
import shutil
import sys

sys.stdout.reconfigure(encoding='utf-8')
if len(sys.argv) != 3:
    sys.exit(__doc__)
slug, out = sys.argv[1], pathlib.Path(sys.argv[2]) / sys.argv[1]
root = pathlib.Path(__file__).resolve().parents[2]
if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug):
    sys.exit('フォルダ名は、半角英小文字・数字・ハイフンだけにする')
if (root / 'lp' / slug).exists():
    sys.exit(f'lp/{slug} は、もうある。同じLPを2つ作らない')
if out.exists():
    sys.exit(f'{out} は、もうある。上書きしない')
mark = slug.replace('-', '_') + '_lp'
s = (root / 'lp/bouon/index.html').read_text(encoding='utf-8')
s = s.replace('/lp/bouon/', f'/lp/{slug}/').replace('line_from=bouon_lp', f'line_from={mark}')
s, k = re.subn(r'<meta name="robots"[^>]*>', '<meta name="robots" content="noindex, nofollow">', s)
if k != 1:
    sys.exit('検索の設定（robots）が1つではない。防音LPの head を確かめる')
for a, b in ((r'(<title>)[^<]*', '（原稿の「検索の題」を入れる）'), (r'(<meta name="description" content=")[^"]*', '（原稿の「検索の説明」を入れる）'),
             (r'(<meta property="og:title" content=")[^"]*', '（原稿の「共有の題」を入れる）'), (r'(<meta property="og:description" content=")[^"]*', '（原稿の「共有の説明」を入れる）')):
    s, k = re.subn(a, lambda m: m[1] + b, s)
    if k != 1:
        sys.exit(f'題名か説明が1つではない：{a}')
(out / 'images').mkdir(parents=True)
(out / 'index.html').write_text(s, encoding='utf-8', newline='\n')
shutil.copy(root / 'lp/bouon/track.js', out / 'track.js')
shutil.copy(root / 'tools/lp-base/parts.md', out / '土台の部品.md')
print(f'土台を作った：{out}\nLINEの印：{mark}\n残っている防音の言葉：{len(re.findall("防音|内窓プラスト", s))}か所（文章は、原稿の文に全部替える）\n'
      'images/line-qr.png（パソコンの札のQR）と images/og.jpg（共有の画像、1200×630）は入っていない。点検の前に作る\n'
      'lp/ に入れるのは index.html、track.js、images だけ。土台の部品.md は入れない')
