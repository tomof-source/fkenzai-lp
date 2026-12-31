"""原稿とページを、1文ずつ突き合わせる。抜けた文も、足された文も、×にする。

使い方  python -X utf8 tools/lp-base/check_genko.py 原稿.md lp/フォルダ名/index.html
        python -X utf8 tools/lp-base/check_genko.py 原稿.md　（原稿だけを見る。LP共通の作り方.md の手順4と5）
        うしろに --otehon フォルダ を付けると、文体お手本と12文字以上同じ所を△で出す

原稿の書き方（記事LPスキルのひな形と同じ）
・ページに載せる文だけを、そのまま書く。1行に1文
・載せない行は、頭に ※ を付けるか、行の全部を【 】で囲む（章の名前、写真の指定、出どころ、覚え書き）
・見出し： 声： のような目印は、下の MEJIRUSHI にある言葉だけを使う。目印は載らず、後ろの文が載る
・図の中の言葉は「図の言葉：風／飛んでくる物／ガラス」のように ／ で区切る
・同じ言葉がページに2回出るなら、原稿にも2回書く（ボタン、電話番号、施工前と施工後の札など）
・ページに見えない題名と説明は、検索の題： 検索の説明： 共有の題： 共有の説明： に書く。この4つは必ず要る
・リンクの行き先は、文のうしろに「　→ #hiyo」のように書く
・出どころが企画の質問だけの文には、返事が来るまで ※要確認： も付ける。返事をもらったら印を外し、出どころに返事の日付を書く（例　企画の質問2｜返事 1/5）
"""
import difflib
import html as H
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
otehon = None
if '--otehon' in sys.argv[:-1]:
    k = sys.argv.index('--otehon')
    otehon = sorted(pathlib.Path(sys.argv[k + 1]).glob('*.md'))
    if not otehon: sys.exit(f'お手本の .md が見つからない：{sys.argv[k + 1]}')
    del sys.argv[k:k + 2]
if len(sys.argv) not in (2, 3):
    sys.exit(__doc__)
MEJIRUSHI = '小見出し|見出し|題|本文|ボタン|注記|困りごと|声|お名前|その後|工事|リンク|質問|答え|写真の説明|写真の札|図の注記'
HEAD = {'検索の題': r'<title>([^<]*)', '検索の説明': r'<meta name="description" content="([^"]*)', '共有の題': r'<meta property="og:title" content="([^"]*)',
        '共有の説明': r'<meta property="og:description" content="([^"]*)'}
n = lambda t: re.sub(r'[\s　／|｜（）()・]', '', t)
for f in sys.argv[1:]:
    if not pathlib.Path(f).is_file():
        sys.exit(f'ファイルが見つからない：{f}（リポジトリのいちばん上のフォルダで動かす）')
genko = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8-sig')
nokori = [(i, l.strip()) for i, l in enumerate(genko.split('\n'), 1) if re.match(r'\s*※(?:要確認|材料なし)', l)]
for i, l in nokori:
    print(f'× まだ決まっていない（原稿の{i}行目）：{l}')


def basho(l):
    """※出どころ： の行から、場所だけを取り出す。写した元の文と、（　）の中は外す"""
    a, _, b = l.split('：', 1)[1].partition('｜')
    a += '、' + (b if b.lstrip()[:1] in ('「', '（') else ' '.join(re.findall(r'https?://\S+', b)))
    a = re.sub('「(?!企画)[^」]*」|（[^）]*）', '', a)
    return [x for x in (y.strip(' 　と「」') for y in re.split(r'、|。|｜|／|と(?=\s*(?:https?:|社内|FAQ))', a)) if x]


MACHI = r'(?:答え|返事)[をはが]?待|おすすめの(?:とおり|案)'  # まだ返事の無い覚え書き。出どころに数えない
HENJI = r'(?:返事|答え|決定|了承|智和さん(?!への))'
HIZUKE = r'(?:\d{4}-\d\d-\d\d|\d{1,2}\s*[/月]\s*\d{1,2})'


def moratta(l):
    """※出どころ： の行に、返事をもらった日付があるか。日付だけでは、企画を書いた日と見分けられない"""
    l = re.sub(rf'[^、。｜]*(?:{MACHI})[^、。｜]*', '', re.sub(r'https?://\S+', '', l))
    return re.search(rf'{HENJI}[^、。｜]{{0,12}}?{HIZUKE}|{HIZUKE}日?[^、。｜\d]{{0,12}}{HENJI}', l)


# 出どころを、文のすぐ下の ※ の行のまとまりごとに見る
gyo, mienai = [l.strip() for l in genko.split('\n')], 0
for i, l in enumerate(gyo):
    if not l.startswith('※') or i and gyo[i - 1].startswith('※'):
        continue
    kata = gyo[i:next((j for j in range(i, len(gyo)) if not gyo[j].startswith('※')), len(gyo))]
    de = [x for x in kata if x.startswith('※出どころ：')]
    moto = [x for y in de for x in basho(y)]
    situmon = [x for x in moto if re.search(rf'(?:企画|写し|への).{{0,8}}質問|^質問\s*\d|{MACHI}', x)]
    if not moto or any(x.startswith('※要確認') for x in kata) or any(x not in situmon and '台本' not in x for x in moto):
        continue
    if not situmon:
        print(f'△ 出どころが台本だけ。要確認の印を付け、答えが来るまで載せない（原稿の{i + 1}行目）：{de[0][:60]}')
    elif not any(moratta(x) for x in de):
        mienai += 1
        print(f'× 出どころが企画の質問だけで、要確認の印も返事の日付も無い（原稿の{i + 1}行目）：{de[0][:60]}')
if otehon:  # 文体お手本の文を、そのまま写していないか。お客様の声、ボタン、決まり文、社名、電話番号は外す
    KIMARI = '必ず契約いただく必要はありません|条件により異なりますので調査の際にご提案します|フクシマ建材株式会社|フクシマ建材|代表取締役|福嶋智和|熊本県菊池市|内窓プラスト|0120-914-180'
    nk = lambda t: re.sub('[、。：]', '', n(t))
    hon = {f.stem: nk(f.read_text(encoding='utf-8-sig')) for f in otehon}
    for i, l in enumerate(gyo, 1):
        if not l or l[0] == '※' or l[0] == '【' and l[-1] == '】' or l.startswith(('声：', 'ボタン：')):
            continue
        for x in re.split(KIMARI, nk(re.sub(r'\s*→\s*\S+$', '', re.sub(rf'^({MEJIRUSHI})：', '', l)))):
            a = 0
            while a + 12 <= len(x):
                b = max((k for t in hon.values() for k in range(a + 12, len(x) + 1) if x[a:k] in t), default=0)
                if b:
                    print(f'△ お手本と同じ文字が{b - a}つ続く（原稿の{i}行目）：{x[a:b]}（{"、".join(f for f, t in hon.items() if x[a:b] in t)}）')
                a = b or a + 1
if len(sys.argv) == 2:  # 原稿だけを見る（手順4と5）
    import kimari
    # ひな形の（　）の中の、書き方の説明。ふつうの文の括弧に当たらないように、ひな形の言葉のまま探す
    UMERU = (r'[◯〇○]{2}|[◯〇○](?=[市様分])|（　|（(?:できること|確かめること|分かること|見て分かること)）|（[^）]*(?:文字くらい|字くらいまで|文字まで|の1文。|1〜[23]文|書いた章|置いた章の分|'
             r'元の文から抜き出す|この行を消す|フクシマ建材を入れる|確かめた物|伝える文）|送ったときに出る題|出る短い説明|分かる題。|聞く問いかけ|3つほど。|2〜4つ）|例を2つ。|だけの見せ場|'
             r'当てはまるか、分からないとき|付けた物を全部。|列の名前に入れる|早い商品だけ。|4つ以上書く)')
    noru = [(i, l.strip()) for i, l in enumerate(genko.split('\n'), 1) if l.strip() and l.strip()[0] != '※' and not (l.strip()[0] == '【' and l.strip()[-1] == '】')]
    if len(noru) < 10: sys.exit('原稿から載せる文が読み取れない。原稿の書き方を、この道具の頭の説明に合わせる')
    naimado = any('内窓' in l for _, l in noru if l.startswith(('検索の題：', '検索の説明：')))
    dame = [(m, i, x) for i, l in noru if not l.startswith('声：') for m, x in kimari.kotoba(l, naimado)]
    dame += [(m, i, x) for i, l in noru if not l.startswith('声：') for m, x in kimari.iikiri(l, '')]
    dame += [(m, 0, x) for m, x in kimari.iikiri('', ' '.join(l for _, l in noru))]
    dame += [('×', i, f'ひな形のまま埋めていない：{l[:40]}') for i, l in noru if re.search(UMERU, l)]
    dame += [('×', i, f'ひな形のまま埋めていない：{l[:60]}') for i, l in enumerate(gyo, 1) if re.match('※(?:写真|動画)：', l) and re.search('（　|◯|（動画ID）|（名前）|（写っている場面）', l)]
    dame += [('×', 0, f'「{k}：」の行が無い') for k in HEAD if not any(re.match(f'{k}：.', l) for _, l in noru)]
    for m, i, x in dame:
        print(f'{m} {x}' + (f'（原稿の{i}行目）' if i else ''))
    print('\n智和さんに見てもらう、金額と約束の行')
    YAKUSOKU = (r'\d[\d,.〜～]*\s*(?:万|円|件|年|か所|ヶ月|時間|日(?!本)|分[のでほ]|割|％|%|dB|位|センチ|ミリ|cm|㎝|mm)|[一二三四五六七八九十]\s*(?:万|割(?![れる]))|半額|半日|その日|当日|即日|翌日|明日|翌営業日|夕方|'
                r'納期|別途|別にかかります|無料|保証|唯一|No\.1|^\d[\d,.]*〜[\d,.]+$')
    han = str.maketrans('０１２３４５６７８９．，', '0123456789.,')
    for i, l in noru:
        l = re.sub(r'\s*→.*$', '', l)
        # ガラスの呼び名（防音ガラス12.8ミリ など）は、約束ではないので外す
        if not l.startswith(('ボタン：', '検索の')) and re.search(YAKUSOKU, re.sub(r'ガラス\s*[\d.]+\s*ミリ|12\.8\s*ミリ', '', l.translate(han))):
            print(f'{i}　{l}')
    print(f'\n決まっていない所{len(nokori) + mienai}件、直す所{sum(m == "×" for m, _, _ in dame)}件')
    sys.exit(bool(nokori or mienai or any(m == '×' for m, _, _ in dame)))
page = pathlib.Path(sys.argv[2]).read_text(encoding='utf-8')
body = re.sub(r'<(script|style)\b[\s\S]*?</\1>|<dialog\b[\s\S]*?</dialog>|<!--[\s\S]*?-->|<wbr>', '', page[page.index('<body'):])
flat = n(H.unescape(re.sub(r'<[^>]+>', '', body)))
want, bad, head = [], len(nokori) + mienai, {}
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
