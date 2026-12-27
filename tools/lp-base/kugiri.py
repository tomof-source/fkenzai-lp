"""改行の仕組みを入れる。改行は句点だけ。1行に入らない文は右端まで続け、語の途中と読点の後ろでは折らない。

使い方  python -X utf8 tools/lp-base/kugiri.py lp/フォルダ名/index.html [守る言葉 ...]
・<span class="copy">1文</span> の中だけに働く。語の切れ目に <wbr> を入れ、読点の前後の語を <span class="nb"> でまとめる
・何度かけても同じ結果になる。文を直したら、もう一度かける
・守る言葉には、途中で折りたくない商品名や言い回しを足す（例 エコ引違い雨戸）
・janome が要る。無いときは pip install --target 作業用フォルダ janome で入れ、PYTHONPATH にそのフォルダを指定する
"""
import pathlib
import re
import sys
from janome.tokenizer import Tokenizer

sys.stdout.reconfigure(encoding='utf-8')
T = Tokenizer()
MAMORU = ('内窓 九州No.1 九州唯一 こういった 3か所ずつ こげ茶のような フクシマ建材 聞き比べ 1ミリ単位 1枚ガラス 防音ガラス 管理会社さん 管理会社 管理規約 '
          '今までどおり 体感ボックス ペアガラス （Low-E）を 給気口 耳栓 パッキン 日中 No.1 マドラボ®で のような 42秒 5分半 ありません しれません なりました （金属類）等、 '
          '（音が出ます） 下がりそうか ドンドン 工事できます しにくく 6.8ミリ 12.8ミリ 12ミリ').split() + sys.argv[2:]
COPY = '<span class="copy">'
LONG = 18  # 読点でまとめる長さの上限（文字）。これより長いと、狭い画面で箱からはみ出す


def tango(t):
    """文字の間のうち、行の右端で折れてよい位置"""
    toks = [(x.surface, x.part_of_speech.split(',')) for x in T.tokenize(t)]
    g, mae = [], None
    for w, p in toks:
        a = g[-1] if g else ''
        tsugu = (p[0] in ('助動詞', '助詞', '記号') or p[1] in ('接尾', '非自立', '接続助詞')) and len(a) + len(w) <= 4
        kazu = re.search(r'[\d.〜約]$', a) and re.match(r'[\d.〜%°A-Za-zミ万円件年分秒時か枚回つ色社]', w)  # 数字と単位
        tame = re.match(r'(まし|ませ|でし|ので)', w) and len(a) + len(w) <= 9  # 選ばれました、小さめなので
        atama = mae and mae[1][0] == '接頭詞'  # お返事、ご相談
        nobi = re.match(r'(ない|なく|たい|たく|にくく|にくい|やすい|きら|めな|どおり)', w) and p[0] != '名詞' and len(a) + len(w) <= 8  # 届けたくない
        if g and p[0] != '接頭詞' and (tsugu or w == a or kazu or atama or nobi or tame or re.fullmatch('[、。！？」）】]', w)
                                    or (re.fullmatch('[ぁ-ん]', w) and p[0] != '動詞')):
            g[-1] += w
        else:
            g.append(w)
        mae = (w, p)
    while len(g) > 1 and len(g[-1]) < 4:  # 最後の行が1〜3文字だけにならないように
        g[-2:] = [g[-2] + g[-1]]
    out, n = set(), 0
    for w in g[:-1]:
        n += len(w)
        out.add(n)
    for w in MAMORU:
        for k in re.finditer(re.escape(w), t):
            out -= set(range(k.start() + 1, k.end()))
    return {n for n in out if t[n - 1] not in '（【' and t[n] not in '）】®'}


def kugiri(html, left):
    if '<img' in html:
        return html
    html = html.replace('<wbr>', '')
    t = re.sub('<[^>]+>', '', html)
    if len(t) < 8:
        return html
    cuts = tango(t) | {k.end() for k in re.finditer('、', t) if k.end() < len(t)}
    toks = re.findall(r'<[^>]+>|.', html, re.S)
    tagpos, nbs, stack, k = set(), [], [], 0
    for tok in toks:
        if tok[0] == '<' and len(tok) > 1:
            tagpos.add(k)
            if tok.startswith('<span'):
                stack.append((k, 'class="nb"' in tok))
            elif tok == '</span>':
                a, is_nb = stack.pop()
                if is_nb:
                    nbs.append((a, k))
        else:
            k += 1
    naka = lambda c: any(a < c < b for a, b in nbs)  # もうまとまっている所は、そのまま
    pts = [0] + sorted(cuts) + [len(t)]
    start, end, i = {}, set(), 1
    while i < len(pts) - 1:
        c = pts[i]
        if t[c - 1] == '、' and not naka(c):
            a, j = pts[i - 1], i + 1
            while j < len(pts) - 1 and t[pts[j] - 1] == '、' and pts[j + 1] - a <= LONG:
                j += 1
            b = pts[j]
            if b - a > LONG or any(a < x < b for x in tagpos):
                left.append(t[a:b])
            else:
                start[a] = b
                end.add(b)
                cuts -= set(range(a + 1, b))
                i = j + 1
                continue
        i += 1
    cuts = {c for c in cuts if not naka(c)}
    o, n = '', 0
    for tok in toks:
        if tok[0] == '<' and len(tok) > 1:
            if tok.startswith('<span class="nb"') and n in cuts:
                o += '<wbr>'
                cuts.discard(n)
            o += tok
            continue
        if n in cuts:
            o += '<wbr>'
        if n in start:
            o += '<span class="nb">'
        o += tok
        n += 1
        if n in end:
            o += '</span>'
    return o


def page(html):
    o, i, left = '', 0, []
    while (k := html.find(COPY, i)) >= 0:
        o += html[i:k + len(COPY)]
        d, q, p = 1, k + len(COPY), k + len(COPY)
        while d:
            t = re.compile(r'<span|</span>').search(html, q)
            d += 1 if t[0] == '<span' else -1
            q = t.end()
        o += kugiri(html[p:q - 7], left) + '</span>'
        i = q
    return o + html[i:], left


if __name__ == '__main__':
    f = pathlib.Path(sys.argv[1])
    s = f.read_text(encoding='utf-8')
    if COPY not in s:
        sys.exit('<span class="copy"> が1つも無い。先に、文を1つずつ囲む')
    n, left = page(s)
    plain = lambda x: re.sub(r'<wbr>|</?span[^>]*>', '', x)
    if plain(n) != plain(s):
        sys.exit('文が変わってしまうので、何も書かずに止めた')
    f.write_text(n, encoding='utf-8', newline='\n')
    print(f'改行の仕組みを入れた：{s.count(COPY)}文')
    if left:
        print('読点の後ろで折れることがある所（手で <span class="nb"> を付けて、check_page.py で確かめる）：', *left, sep='\n・')
