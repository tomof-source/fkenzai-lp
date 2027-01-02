"""決めた言葉と形を、LPの文字だけで見る。check_page.py と check_genko.py から呼ぶ。決まりの本体は LP共通の作り方.md の8
決まりが変わったら、正本を直してから、下の1行を直す。1行は、探す形、わけ、× か △"""
import html
import re

KOTOBA = [
    ('個人差', '断り書きは付けない', '×'),
    ('窓1か所(?:分|の目安)です|当時の(?:仕様|価格|値段)です|を入れた目安です|目安の図です|測った(?:大きさの)?図ではありません', '比べ方や仕様の注記は付けない', '×'),
    ('選んでいます。お客様の声は|抜き出しています', '事例の選び方の説明は付けない', '×'),
    ('タップすると、?LINE', 'ボタンの下に当たり前の説明を足さない', '×'),
    ('写真はなくても?大丈夫', 'ボタンのすぐ下なら消す', '△'),
    ('(?<![ぁ-んァ-ヶ一-龥])本当です。', '答えの頭の相づちは要らない', '×'),
    ('体感ボックス', 'いまは使っていない', '×'),
    ('残りそうな音(?:は|も|を)[^。]{0,20}(?:契約|先に|お伝え)|残りそうかも、?一緒に', '残りそうな音を契約の前に伝える約束は、どのLPにも書かない', '×'),
    ('見積もり|御見積|お見積(?!り|書)', '「お見積り」にそろえる', '×'),
    ('[（(]写真なし', 'ボタンの中に括弧を使わない', '×'),
    (r'\d\s*(?:か月|カ月|ヵ月|ケ月|箇月)', '期間は「約1ヶ月」の「ヶ月」と書く', '×'),
    (r'補助金[^。]{0,25}(?:\d[\d,]*\s*万?円|\d+\s*万|半額|必ず(?![^。]{0,12}とは限)|もらえ|最大)|(?:最大|\d[\d,]*\s*万?円|半額)[^。\s]{0,15}補助金', '補助金は金額や対象を言い切らない', '×'),
    ('作った画像です|タッカー', '画像の断り書きか、工事の道具の説明', '△'),
    ('無料診断|見立て|九州プラスト|結論です|ポイントは|いかがで(?:しょうか|したか)|ですね|…|・・・|圧倒的|なんです(?!か)', '使わない言葉', '×'),
    ('「', 'かぎ括弧は使わない', '△'),
]
NAIMADO = [  # 内窓のLPだけで見る
    (r'2\s*[〜～~-]\s*4時間', '内窓プラストの工事は「半日〜1日で完了します」。ほかの内窓は、智和さんに確かめた時間を書く', '△'),
    ('設置ができなかったことはありません|管理組合への申請が必要なことが多い', 'マンションの答えは、ひな形の原稿.md の文にそろえる', '×'),
    (r'[4４]\s*[〜～~、-]\s*[5５]\s*(?:センチ|cm|㎝)[^。]*|(?:部屋|室内)側に出|窓を[2２二][回度]|拭く(?:所|ところ)', '使うときの手間は書かないのが基本。手順3で聞いたか', '△'),
]


def kotoba(bun, naimado):
    """文の中の、使わない言葉を探す"""
    for kata, wake, mark in KOTOBA + (NAIMADO if naimado else []):
        for m in re.finditer(kata, bun):
            yield mark, f'{wake}：{bun[max(0, m.start() - 10):m.end() + 6].strip()}'


def iikiri(bun, zenbu):
    """言い切りと実績の言葉。bun はお客様の声を外した文、zenbu は声も入れた文"""
    # 必ず契約いただく必要はありません、マドリフォーム賞 全国1位、施工実績九州No.1 は、どのLPにも入る決まった形なので外す
    for x, kata in (('絶対', '絶対'), ('最高', '最高'), ('必ず', '必ず(?!契約いただく必要はありません)'), ('完全', '完全'), ('全国1位', r'(?<!賞)(?<!賞\s)全国1位'), ('No.1', r'(?<!施工実績九州)No\.1')):
        if n := len(re.findall(kata, bun)): yield '△', f'言い切りや決まりのある言葉：{x} が{n}か所（根拠と文脈を見る）'
    for m in re.finditer('九州唯一', zenbu):
        if not re.match('九州唯一の推奨施工店', zenbu[m.start():]) or '内窓プラスト' not in zenbu[max(0, m.start() - 30):m.start()]:
            yield '×', f'九州唯一 は「内窓プラスト」の「九州唯一の推奨施工店」の形だけで使う：{zenbu[max(0, m.start() - 12):m.end() + 8]}'
    for m in re.finditer(r'九州(?:\s*(?:No|NO|no)[.．]?\s*[1１]|ナンバー\s?(?:ワン|1)|で?の?\s*[1１一]位|(?:で|の)?(?:(?:いちばん|一番)(?![寒暑南北東西高低古雪雨早遅])|最多|随一)|一(?![円部帯律緒])|トップ)', zenbu):
        if '施工実績' not in zenbu[max(0, m.start() - 8):m.start()]:
            yield '×', f'九州No.1 の前に、施工実績 が無い：{" ".join(zenbu[max(0, m.start() - 12):m.end() + 4].split())}'


def koe_nuki(body):
    """お客様の声を外す。声は原文のまま載せるので、使わない言葉を探さない。最初の画面の声は、最初の写真の説明の枠（figcaption）の中にある"""
    body = re.sub(r'<blockquote[\s\S]*?</blockquote>', '', body)
    return re.sub(r'(<div class="(?:[^"]*\s)?lead(?:\s[^"]*)?"(?:(?!</figure>)[\s\S])*?)<figcaption[\s\S]*?</figcaption>', r'\1', body, count=1)


def page(s):
    """できたページを見る。s はHTMLの全部"""
    i = max(s.find('<body'), 0)
    atama, body = s[:i] or s, s[i:]
    body = re.sub(r'<(script|style)\b[\s\S]*?</\1>|<!--[\s\S]*?-->|<wbr>', '', body)
    own = re.sub(r'</?(?:span|b|strong|em)\b[^>]*>', '', koe_nuki(body))
    bun = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', own)))
    naimado = '内窓' in ''.join(re.findall(r'<title>[^<]*|name="description" content="[^"]*', atama))
    yield from kotoba(bun, naimado)
    for x in dict.fromkeys(re.findall(r'<title>([^<]*)|(?:name="description"|property="og:(?:title|description)") content="([^"]*)', atama) + [('', x) for x in re.findall(r'\b(?:alt|aria-label)="([^"]*)"', body)]):
        for m, y in kotoba(html.unescape(''.join(x)), naimado): yield m, f'題、説明、写真の説明の中。{y}'
    if (h := re.search(r'<header[\s\S]*?</header>', body)) and '<a ' in h[0]: yield '×', '右上にリンクがある。目次にまとめる'
    moku = re.search(r'class="(?:[^"]*\s)?mokuji(?:\s[^"]*)?"[\s\S]*?</div>\s*</div>', body)
    if not moku: yield '×', '目次（.mokuji）が無い'
    else:
        if moku.start() < body.find('js_gtm_line_click'): yield '×', '目次が、最初のLINEのボタンより前にある'
        koumoku = [re.sub(r'<[^>]+>', '', x) for x in re.findall(r'<a [^>]*>([\s\S]*?)</a>', moku[0])]
        for x in koumoku:
            if len(x) > 7: yield '×', f'目次が7文字を超えている：{x}'
        if len(koumoku) > 10: yield '△', f'目次が{len(koumoku)}項目ある（10項目まで）'
    na = r'class="(?:[^"]*\s)?movie(?:\s[^"]*)?"'
    for t in re.findall(rf'<a\b[^>]*{na}[^>]*>', body) + re.findall(rf'<div\b[^>]*{na}[^>]*>\s*(<a\b[^>]*>)', body):
        u = (re.search(r'href="([^"]*)', t) or ['', ''])[1]
        if not re.match(r'https://www\.youtube\.com/watch\?v=[\w-]{11}(?:&|$)', u): yield '×', f'動画のURLが watch?v= の形ではない：{u}'
    if 'id="closing"' not in body: yield '△', 'おわりの章の id が closing ではない。下のバーが、最後のボタンの所で隠れるかを見る'
