"""原稿とページを、1文ずつ突き合わせる。抜けた文も、足された文も、×にする。

使い方  python -X utf8 tools/lp-base/check_genko.py 原稿.md lp/フォルダ名/index.html

原稿の書き方（記事LPスキルのひな形と同じ）
・ページに載せる文だけを、そのまま書く。1行に1文
・載せない行は、頭に ※ を付けるか、行の全部を【 】で囲む（章の名前、写真の指定、出どころ、覚え書き）
・見出し： 声： のような目印は、下の MEJIRUSHI にある言葉だけを使う。目印は載らず、後ろの文が載る
・図の中の言葉は「図の言葉：風／飛んでくる物／ガラス」のように ／ で区切る
・リンクの行き先は、文のうしろに「　→ #hiyo」のように書く
"""
import html as H
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
if len(sys.argv) != 3:
    sys.exit(__doc__)
MEJIRUSHI = '小見出し|見出し|題|本文|ボタン|注記|困りごと|声|お名前|その後|工事|リンク|質問|答え|写真の説明|写真の札|図の注記'
n = lambda t: re.sub(r'[\s　／|｜（）()・]', '', t)
genko = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8-sig')
page = pathlib.Path(sys.argv[2]).read_text(encoding='utf-8')
body = re.sub(r'<(script|style)\b[\s\S]*?</\1>|<!--[\s\S]*?-->|<wbr>', '', page[page.index('<body'):])
flat = n(H.unescape(re.sub(r'<[^>]+>', '', body)))
want, bad = [], 0
for i, l in enumerate(genko.split('\n'), 1):
    l = l.strip()
    if not l or l[0] == '※' or (l[0] == '【' and l[-1] == '】'):
        continue
    l = re.sub(r'\s*→\s*(#[\w-]+|https?://\S+|tel:\S+)$', '', l)
    parts = l.split('：', 1)[1].split('／') if l.startswith('図の言葉：') else [re.sub(rf'^({MEJIRUSHI})：', '', l)]
    for x in parts:
        if not n(x):
            continue
        want.append(n(x))
        if n(x) not in flat:
            bad += 1
            print(f'× ページに無い（原稿の{i}行目）：{x}')
if len(want) < 10:
    sys.exit('原稿から載せる文が読み取れない。原稿の書き方を、この道具の頭の説明に合わせる')
src, seen = ''.join(want), set()
cut = re.sub(r'</(?:p|h\d|li|small|td|th|dt|dd|summary|figcaption|a|strong|b|caption|text|tspan|div|blockquote|button)>|<br\s*/?>|<span class="copy">', '\n', body)
for s in H.unescape(re.sub(r'<[^>]+>', '', cut)).split('\n'):
    k = n(s)
    if k and k not in src and k not in seen:
        seen.add(k)
        bad += 1
        print(f'× 原稿に無い文がページにある：{s.strip()[:80]}')
print(f'\n原稿の{len(want)}個の文と言葉を照合。' + (f'食い違い{bad}件。ページを原稿に合わせるか、智和さんに確かめて原稿を直す。' if bad else '食い違いなし。'))
sys.exit(bool(bad))
