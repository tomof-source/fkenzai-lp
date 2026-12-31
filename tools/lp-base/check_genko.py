"""原稿とページを、1文ずつ突き合わせる。抜けた文も、足された文も、×にする。

使い方  python -X utf8 tools/lp-base/check_genko.py 原稿.md lp/フォルダ名/index.html
        python -X utf8 tools/lp-base/check_genko.py 原稿.md　（原稿だけを見る。手順4と5）

原稿の書き方（記事LPスキルのひな形と同じ）
・ページに載せる文だけを、そのまま書く。1行に1文
・載せない行は、頭に ※ を付けるか、行の全部を【 】で囲む（章の名前、写真の指定、出どころ、覚え書き）
・見出し： 声： のような目印は、下の MEJIRUSHI にある言葉だけを使う。目印は載らず、後ろの文が載る
・図の中の言葉は「図の言葉：風／飛んでくる物／ガラス」のように ／ で区切る
・同じ言葉がページに2回出るなら、原稿にも2回書く（ボタン、電話番号、施工前と施工後の札など）
・ページに見えない題名と説明は、検索の題： 検索の説明： 共有の題： 共有の説明： に書く。この4つは必ず要る
・時間外だけ替わる言葉は、※時間外： に書く
・リンクの行き先は、文のうしろに「　→ #hiyo」のように書く
"""
import difflib
import html as H
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
if len(sys.argv) not in (2, 3):
    sys.exit(__doc__)
MEJIRUSHI = '小見出し|見出し|題|本文|ボタン|注記|困りごと|声|お名前|その後|工事|リンク|質問|答え|写真の説明|写真の札|図の注記'
n = lambda t: re.sub(r'[\s　／|｜（）()・]', '', t)
for f in sys.argv[1:]:
    if not pathlib.Path(f).is_file():
        sys.exit(f'ファイルが見つからない：{f}（リポジトリのいちばん上のフォルダで動かす）')
genko = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8-sig')
nokori = [(i, l.strip()) for i, l in enumerate(genko.split('\n'), 1) if re.match(r'\s*※(?:要確認|材料なし)', l)]
for i, l in nokori:
    print(f'× まだ決まっていない（原稿の{i}行目）：{l}')
if len(sys.argv) == 2:  # 原稿だけを見る（手順4と5）
    import kimari
    noru = [(i, l.strip()) for i, l in enumerate(genko.split('\n'), 1) if l.strip() and l.strip()[0] not in '※【']
    naimado = any('内窓' in l for _, l in noru if l.startswith(('検索の題：', '検索の説明：')))
    dame = [(m, i, x) for i, l in noru if not l.startswith('声：') for m, x in kimari.kotoba(l, naimado)]
    dame += [('×', i, f'ひな形のまま埋めていない：{l[:40]}') for i, l in noru if re.search('◯◯|（　', l)]
    for m, i, x in dame:
        print(f'{m} {x}（原稿の{i}行目）')
    print('\n智和さんに見てもらう、金額と約束の行')
    for i, l in noru:
        if not l.startswith(('ボタン：', '検索の')) and re.search(r'\d[\d,.〜]*\s*(?:万|円|件|年|か所|ヶ月|時間|分の|％|%|dB|位)|半日|無料|保証|唯一|No\.1|^\d[\d,.]*〜[\d,.]+$', l):
            print(f'{i}　{l}')
    print(f'\n決まっていない所{len(nokori)}件、使わない言葉{sum(m == "×" for m, _, _ in dame)}件')
    sys.exit(bool(nokori or any(m == '×' for m, _, _ in dame)))
page = pathlib.Path(sys.argv[2]).read_text(encoding='utf-8')
body = re.sub(r'<(script|style)\b[\s\S]*?</\1>|<dialog\b[\s\S]*?</dialog>|<!--[\s\S]*?-->|<wbr>', '', page[page.index('<body'):])
flat = n(H.unescape(re.sub(r'<[^>]+>', '', body)))
HEAD = {'検索の題': r'<title>([^<]*)', '検索の説明': r'<meta name="description" content="([^"]*)', '共有の題': r'<meta property="og:title" content="([^"]*)',
        '共有の説明': r'<meta property="og:description" content="([^"]*)'}
want, bad, head = [], len(nokori), {}
for i, l in enumerate(genko.split('\n'), 1):
    l = l.strip()
    if not l or l[0] == '※' or (l[0] == '【' and l[-1] == '】'):
        continue
    if (k := l.split('：', 1)[0]) in HEAD:
        head[k] = l.split('：', 1)[1].strip()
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
for k, r in HEAD.items():
    m = re.search(r, page)
    now = H.unescape(m[1]).strip() if m else '（無い）'
    if not head.get(k):
        bad += 1
        print(f'× 原稿に「{k}：」の行が無い。いまのページ：{now[:60]}')
    elif head[k] != now:
        bad += 1
        print(f'× {k}が原稿と違う。原稿：{head[k][:60]}　ページ：{now[:60]}')
# 短い言葉は、ほかの文の中にもあるので、出てくる回数も比べる
segs = {n(s) for s in H.unescape(re.sub(r'<[^>]+>', '', cut)).split('\n') if n(s)}
for k in sorted((segs | set(want)) - seen, key=len):
    a, b = src.count(k), flat.count(k)
    if a != b and b:
        bad += 1
        print(f'× 出てくる回数が違う：{k[:50]}（原稿{a}回、ページ{b}回）')
kane = lambda t: re.findall(r'約?\d[\d,.]*[万千]?[\d,.]*円|施工前|施工後', t)
if not bad and kane(src) != kane(flat):
    bad += 1
    a, b = kane(src), kane(flat)
    k = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    print(f'× 金額か、施工前と施工後の札の並びが違う：{k + 1}つ目が、原稿は {a[k:k + 3]}、ページは {b[k:k + 3]}')
suji = lambda L: [x for x in L if re.fullmatch(r'約?[\d,.]+(?:[〜~][\d,.]+)?(?:万?円|℃|ミリ|％|%|dB|時間|年|か所)?', x)]
a, b = suji(want), suji([n(s) for s in H.unescape(re.sub(r'<[^>]+>', '', cut)).split('\n') if n(s)])
if not bad and a != b and sorted(a) == sorted(b):
    bad += 1
    k = next(i for i, (x, y) in enumerate(zip(a, b)) if x != y)
    print(f'× 表などの数字の並びが違う：原稿は {a[max(0, k - 1):k + 3]}、ページは {b[max(0, k - 1):k + 3]}')
jun = 0
if not bad:
    for tag, a, b, c, d in difflib.SequenceMatcher(None, src, flat, autojunk=False).get_opcodes():
        if tag != 'equal':
            jun += 1
            print(f'△ 並びの順番が違う：原稿「{src[a:b][:30]}」　ページ「{flat[c:d][:30]}」の近く（{flat[max(0, c - 12):c]}のあと）')
print(f'\n原稿の{len(want)}個の文と言葉を照合。' + (f'食い違い{bad}件。ページを原稿に合わせるか、代表に確かめて原稿を直す。' if bad else '食い違いなし。' + (f'ただし、並びの違い（△）が{jun}か所。文の入れ替わりが無いか見る。' if jun else '')))
sys.exit(bool(bad))
