"""パソコンの札に使う、公式LINEのQRを作る。見た目は「QRコード作成ルール.md」の決まり（誤り訂正H、真ん中にLINEのロゴ、余白4マス）。

使い方  python -X utf8 tools/lp-base/make_qr.py フォルダ名 年_月 名前 LINEのロゴ画像 置き場所
例      python -X utf8 tools/lp-base/make_qr.py demado 2027_03 出窓LP QRロゴ_LINE.png 作業用フォルダ
・年_月は、本番に出す予定の月。飛び先は official-line の案内ページで、印は フォルダ名_lp（ハイフンはアンダーバーに替わる）
・できる物：line-qr.png（LPの images に入れる）、QR_名前_公式LINE.png と .svg と QRリンク先メモ.txt（共有ドライブの QRコード/「QRコード 名前」に置く。svg はロゴなし）
・segno、Pillow、opencv-python が要る。無いときは pip install --target 作業用フォルダ で入れ、PYTHONPATH に指定する
"""
import io
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
if len(sys.argv) != 6 or not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', sys.argv[1]) or not re.fullmatch(r'20\d\d_(0[1-9]|1[0-2])', sys.argv[2]):
    sys.exit(__doc__)
try:
    import cv2
    import numpy as np
    import segno
    from PIL import Image
except ImportError as e:
    sys.exit(f'部品が足りない：{e.name}。この道具の頭の説明のとおりに入れる')
slug, ym, name, logo, out = *sys.argv[1:4], pathlib.Path(sys.argv[4]), pathlib.Path(sys.argv[5])
if not logo.is_file():
    sys.exit(f'ロゴの画像が無い：{logo}（共有ドライブの 02_成果物/QRコード/_ロゴ素材 にある）')
url = f"https://f-kenzai.com/official-line/?utm_source={slug.replace('-', '_')}_lp&utm_medium=qr&utm_campaign={ym}"
q, b = segno.make(url, error='h', boost_error=False), io.BytesIO()
q.save(b, kind='png', scale=20, border=4)
im, n = Image.open(b).convert('RGB'), q.symbol_size()[0]
box = int(n * .30) * 20
if (box // 20 - n) % 2:
    box += 20
c = (im.width - box) // 2
im.paste((255, 255, 255), (c, c, c + box, c + box))
lg = Image.open(logo).convert('RGBA')
s = int(box * .86)
lg = lg.resize((s, round(s * lg.height / lg.width)), Image.LANCZOS)
im.paste(lg, ((im.width - lg.width) // 2, (im.height - lg.height) // 2), lg)
out.mkdir(parents=True, exist_ok=True)
big, small = out / f'QR_{name}_公式LINE.png', out / 'line-qr.png'
im.save(big)
im.resize((480, 480), Image.LANCZOS).quantize(64).save(small, optimize=True)
q.save(str(out / f'QR_{name}_公式LINE.svg'), scale=10, border=4)
for f in (big, small):
    a = cv2.cvtColor(np.array(Image.open(f).convert('RGB')), cv2.COLOR_RGB2BGR)
    if not any(cv2.QRCodeDetector().detectAndDecode(cv2.resize(a, (w, w), interpolation=cv2.INTER_AREA))[0] == url for w in (a.shape[0], 480, 240)):
        sys.exit(f'読み取れないQRができた：{f}')
(out / 'QRリンク先メモ.txt').write_text(f'''{name}の公式LINE用QRコード
使う所：{name}（https://f-kenzai.com/lp/{slug}/）のパソコン画面の右下の札

飛び先（QR-　　　台帳の番号を書く）
{url}
LINEカンタン見積りのページが開き、「友だち追加」ボタンからLINEに進む

・LPに載せている images/line-qr.png は、同じ絵を小さくした物。QRを替えるときは、両方を替える
・{slug.replace('-', '_')}_lp は、このLPから来たという印。紙やほかのページには使い回さない
・読み取り機では確かめた。実際のスマホでは、まだ確かめていない
''', encoding='utf-8', newline='\r\n')
print(f'QRを作り、読み取って確かめた。飛び先：{url}\n次に、QRアクセス台帳に1行足す')
