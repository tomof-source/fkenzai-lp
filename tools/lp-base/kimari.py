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
    ('見積もり|御見積|お見積(?!り|書)', '「お見積り」にそろえる', '×'),
    ('[（(]写真なし', 'ボタンの中に括弧を使わない', '×'),
    (r'\d\s*(?:か月|カ月|ヵ月|ケ月|箇月)', '期間は「約1ヶ月」の「ヶ月」と書く', '×'),
    (r'補助金[^。]{0,25}(?:\d+\s*万|半額|必ず|もらえ|最大)', '補助金は金額や対象を言い切らない', '×'),
    ('作った画像です|タッカー', '画像の断り書きか、工事の道具の説明', '△'),
]
NAIMADO = [  # 内窓のLPだけで見る
    (r'2\s*[〜～~-]\s*4時間', '内窓プラストの工事は「半日〜1日で完了します」。ほかの内窓は、智和さんに確かめた時間を書く', '△'),
    ('設置ができなかったことはありません|管理組合への申請が必要なことが多い', 'マンションの答えは、ひな形の原稿.md の文にそろえる', '×'),
]


def kotoba(bun, naimado):
    """文の中の、使わない言葉を探す"""
    for kata, wake, mark in KOTOBA + (NAIMADO if naimado else []):
        for m in re.finditer(kata, bun):
            yield mark, f'{wake}：{bun[max(0, m.start() - 10):m.end() + 6].strip()}'


def page(s):
    """できたページを見る。s はHTMLの全部"""
    i = max(s.find('<body'), 0)
    atama, body = s[:i] or s, s[i:]
    body = re.sub(r'<(script|style)\b[\s\S]*?</\1>|<!--[\s\S]*?-->|<wbr>', '', body)
    own = re.sub(r'<blockquote[\s\S]*?</blockquote>', '', body)  # お客様の声は原文のまま
    own = re.sub(r'</?(?:span|b|strong|em)\b[^>]*>', '', own)
    bun = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', own)))
    yield from kotoba(bun, '内窓' in ''.join(re.findall(r'<title>[^<]*|name="description" content="[^"]*', atama)))
    if (h := re.search(r'<header[\s\S]*?</header>', body)) and '<a ' in h[0]: yield '×', '右上にリンクがある。目次にまとめる'
    moku = re.search(r'class="mokuji"[\s\S]*?</div>\s*</div>', body)
    if not moku: yield '×', '目次（.mokuji）が無い'
    else:
        if moku.start() < body.find('js_gtm_line_click'): yield '×', '目次が、最初のLINEのボタンより前にある'
        koumoku = [re.sub(r'<[^>]+>', '', x) for x in re.findall(r'<a [^>]*>([\s\S]*?)</a>', moku[0])]
        for x in koumoku:
            if len(x) > 7: yield '×', f'目次が7文字を超えている：{x}'
        if len(koumoku) > 10: yield '△', f'目次が{len(koumoku)}項目ある（10項目まで）'
    for u in re.findall(r'<a [^>]*class="movie"[^>]*href="([^"]*)|<div class="movie"><a [^>]*href="([^"]*)', body):
        if not re.match(r'https://www\.youtube\.com/watch\?v=[\w-]{11}(?:&|$)', u := ''.join(u)): yield '×', f'動画のURLが watch?v= の形ではない：{u}'
    if 'id="closing"' not in body: yield '△', 'おわりの章の id が closing ではない。下のバーが、最後のボタンの所で隠れるかを見る'
