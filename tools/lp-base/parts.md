# フクシマ建材のLP共通部品

新しいLPの土台は start_lp.py で写す。使い方と、ほかの点検の道具は README.md にある。
head のページ情報とリンク先は各LPの指定に合わせる。公開前の noindex, nofollow と track.js の読み込みを保つ。
CSSには要素名を使った指定もある。class と一緒に表中の要素と親子関係を写す。

## 章とid

- 章の並びは LP共通の作り方.md の4。ここには書かない。
- 章の id は、中身がどの商品でも、土台の名前のまま使う。1から順に、opening、iriguchi、oto、jirei、plast、hiyo、jirei2、fit、taiken、nagare、faq、closing（opening だけは class）。見た目の指定と下のバーの動きが、この名前を見ているため。外した章の id は使わない。closing は必ず残す。
- 地の色は、章の並びが変わっても、白と淡青（.tint）を交互にする。淡青は続けない。白が続く所は、あとの章に .ruled を付けて罫線で分ける。最後の #closing は淡青。.consult は淡青の箱なので、淡青の章に置くときは箱の背景を白にする。
- 代表の言葉は白い章の中で .owner の背景を淡青にする。
- 文章と順番は原稿.md を正本とする。編集用の目印や指示は出さない。
- 画像は index.html と同じ階層の images/、track.js も同じ階層に置く。

## 色・文字・余白

|用途|変数と値|使い方|
|---|---|---|
|基本の青|--blue #0071bc、--deep #015591|社名・見出し線、リンク・電話ボタン|
|背景と見出し|--sky #e1eff5、--navy #003b51|章背景と声、見出しとフッター|
|アクセント|--green #31a887|見出し線、音漏れ案内の左線|
|専用色|--line #2bac38、--price #ed1c24|LINEボタンは --line に黒を24%混ぜ、白文字の読みやすさを保ちながら緑を濁らせない。赤は費用だけ|
|文章|--ink #333、--sub #555|本文、注記|
|面と区切り|--white 白、--pale #f2f2f2、--gray #ccc|白地・濃色面の文字、表の行見出し、罫線|
|書体|Montserrat、Noto Sans JP|欧数字、日本語の順。見出しは700|
|文字|--fs16、--fs13、--fs14|本文16px以上、注記13〜14px|
|見出し|--fs23〜--fs34、--fs18〜--fs24|章23〜34px、小見出し18〜24px|
|操作|--tap 44px、--radius 6px|操作の最小高とボタンの角丸。LINEは白の太字。追従バーの2行目だけ12px以上|
|横幅|--edge 4vw、700px以上は5vw|左右の余白。内容はどの章も最大900pxで中央に置き、左端をそろえる。1280px以上は右下のQR札のぶん、両わきに合計452pxを空ける|
|章の上下|--s36、--s32、--s58|699px以下は上下36px、.ruled の上32px。700px以上は上下58px。本文の行高1.75、p+p は14px。h2 は行高1.4、下16px。h3、h4、dt は行高1.45|
|部品内|--s8、--s12、--s16、--s20|8〜20pxで関連する要素をまとめる。数値は冒頭の :root で管理|

## 部品の分け方

- どのLPでもそのまま使う：.wrap .mast .opening .hero .lead .intro .mokuji .copy .nb .unit .actions .invitation .consult .chapter .tint .ruled .case .photos .viewer .more .question .limits .owner .award .steps .ic .examples .foot .company .sticky .pc-line .pc_qr
- 枠は使い、中身と数を替える。要らなければ外す：.badge .result .proof .fork .options .price .cost .types .difference .catalog .plates .feature .mark .colors .iro .queries .movie .cover .story .minor .rei .vent
- 防音と内窓プラストだけ。ほかのLPでは外す（使い方は parts_bouon.md）：.wave .entry .answer .out .pitch .sound .survey .measure .journey .scene .home .award-day .full-story .makers .spec

## 部品の使い方
|class|使いどころ|変えてよい所|保つ所|
|---|---|---|---|
|.wrap / .mast|ヘッダー|社名|右上に章へのリンクは置かない。章へのリンクは .mokuji にまとめる。nav は追従バー専用|
|.mokuji|目次|章の短い名前とリンク|最初の画面のLINEと電話のボタンのすぐ下。h3 の「目次」と、a を並べた div。899px以下は2列、900px以上は5列。10項目まで、1項目は7文字まで（320pxで1行に収めるため）。リンク高44px以上|
|.opening / .hero / .lead / .intro|最初の写真と導入|地域・題・写真・本文|.hero 内の .lead に小見出しを含む h1 を1つ、拡大できる figure、.intro を置く。スマホは写真を画面幅いっぱいに表示する。写真直下の青地の figcaption に声とお名前をまとめ、全体を #jirei へのリンクにする。PCは写真と声を右列に置く|
|.copy / .nb / .unit|改行|原稿に合わせた区切り|決まりは依頼文の「改行」。1文を .copy で囲む。離したくない語（読点の前後、12.8ミリ、10〜15dB）は .nb でまとめる。語の切れ目の wbr は、あとで kugiri.py が入れる。word-break:keep-all と、本文の palt を保つ。.unit は h1 だけに使う|
|.result / .proof|大きな数字、実績の札|その商品で確かめた数字|数字の無い商品は .result と .badge を外す。札の数は原稿に合わせる|
|.actions / .invitation|冒頭と末尾の連絡先|案内と注記|冒頭は題、左上に .badge を重ねた写真と声、本文、LINEと電話、.mokuji、.result、.proof、.fork の順。700px以上はボタンを横に2つ並べる。電話は白地に濃青枠|
|.fork|目次だけでは見つけにくい方への入口|章へのリンク|2つまで。要らなければ外す。699px以下は縦に1列、700px以上は2列|
|.js_gtm_line_click|LINEの全リンク|各LPのline_from|計測class、案内ページのURL、緑地に白文字|
|.js_gtm_tel_click|電話の全リンク|受付時間の表記|計測class、tel:0120914180|
|.sticky|画面下のnav|各LPのLINEリンク|700px未満で表示。最後のボタンが見えたら隠すJSと下端の安全余白|
|.chapter / .tint / .ruled|section、淡青背景、境界線|章ID、見出し、背景の有無|直下の.wrapとh2、二色線と余白|
|.case / .minor|articleの主事例と小事例|写真・相談内容・声・工事情報|施工前から後の順、声はblockquoteに原文で掲載|
|.photos / .viewer|写真の比較と拡大|画像パス、alt、実寸|縦横比、buttonのaria-haspopup、dialogと閉じる操作|
|.story|本文に写真を1枚添える場合|本文・写真|700px以上で左に本文、右に写真|
|.catalog / .feature|写真で特長を説明する一覧|各項目のh3・本文・写真・数|出典は写真ごとのfigcaptionに書く。番号はCSSで表示|
|.more|関連記事・公式サイト|表示名とURL|リンク先が分かる文言と矢印|
|.price|費用表|列の数と名前、金額、仕様、単位|caption に単位、th に scope。見出しは br で区切り、価格の赤は推奨列だけに使う。比べた仕様は列の名前に書く|
|.limits|注意点のdl|項目と理由|dtとddの組|
|.owner / .award|代表紹介・実績|写真と確認済みの情報|本人の言葉、受賞年|
|.steps / .ic|工事までのol、絵|項目数・順序・自作SVG|番号と手順の一致、装飾用SVGのaria-hidden|
|.options / .cost|ほかの対策との比べ|対策の数、名前、費用|3つまで。すすめる対策を青枠で強調し、金額は .cost に入れる。青枠は最後の箱に付く。下の文は、金額に何が入るかの1行だけ|
|.vent|その商品では直らない別の原因|写真と文|罫線の下に写真（4:3）と文。スマホは写真、文の順、700px以上は横に並べる。写真の下に注記は付けない|
|.plates|.feature の中の写真の並び|写真と説明の数|スマホは各1枚を本文幅いっぱいに示す。押すと .viewer で拡大する|
|.queries|検討中の質問|質問の数|details.question を並べる|
|.question|よくある質問|質問と回答、件数|1問ごとにdetailsとsummaryを組にする|
|.consult|章内の相談|案内と注記|aside 直下に h3、案内の p、.actions、small。スマホはLINE、電話の順に縦積み|
|.movie / .cover|動画の入口|動画URL、表紙、題、注記|a 内に .cover と題を置く。再生印はCSS。注記は直後の small。表紙は960×540。青枠と淡青地で最大幅760px、左端は本文にそろえる。スマホは全幅1列。表紙の alt で動画の内容を説明する|
|.difference|価格差の説明|製品名と相違点|h3 のあとに断熱と防音、枠、対応ガラスの違いを段落で示す|
|.minor .photos|事例4〜6|写真2枚と説明|見出し直後に常時表示。スマホは各写真を画面幅に広げて縦に並べる。矢印は並び方向に合わせる|
|.foot|footerの会社情報|確認済みの所在地・受付時間|濃紺地に白文字、電話番号の下線と計測class|

## 相談、計測、写真と動画

- LINEと電話は組で、原稿に書いた所だけに置く。計測の class と行き先は、依頼文の「守ること」のとおり（決まりの正本は LP作業のルール.md の10）。全部の相談リンクに data-place を付ける。名前は hero、oto、hiyo、closing、bar、footer（電話だけ）、pc_qr（LINEだけ）から選び、同じ名前を2回使わない。HTMLに直通URLやQRの行き先を書かない。
- nav.sticky は1つだけ。699px以下で電話とLINEを並べる。各2行で small のIDは bar-tel-note と bar-line-note。updateHours() は日本時間の日曜と17時以上・8時未満を時間外とし、初回、30秒ごと、表示復帰時に見直す。updateBar() は #closing .actions が見えたらバーを隠す。
- 祝日と会社の休みの日も、時間外の言葉にする。日は script の YASUMI に、始まりと終わりで書く（1日だけなら1つ）。日は会社の休みを確かめて入れ、年末年始とお盆の前に足す。写した土台に YASUMI が無いときは、次の形で足す。入れるのはClaude（記事LPスキルの手順6）で、Codexは触らない。

```js
const YASUMI=[['2026-12-30','2027-01-04'],['2027-01-11']];
// updateHours() の中。closed の式のうしろに、休みの日の判定を足す
const day=japan.toISOString().slice(0,10);
const closed=japan.getUTCDay()===0||hour<8||hour>=17||YASUMI.some(([from,to=from])=>from<=day&&day<=to);
```

- .pc-line.js_gtm_line_click.pc_qr は700px以上で右下に固定。1280px以上は幅200pxの札に images/line-qr.png を164px角で載せ、本文の右の余白に収める。700〜1279pxはQRを出さず、画面の下端に付けた高さ44pxの1行の札にして、本文に重なる面を小さくする。QRは150px角より小さくすると読めないことがある。line-qr.png には loading="lazy" を付けない（狭い幅で隠れていて、読み込まれないため）。updateBar() で #closing が見えたら hidden にする。
- 費用表の直後は、金額に何が入るかの文だけを置く。#closing は .examples に「LINEの書き方の例」の見出しと2つの吹き出しを置き、すぐ下に .actions を続ける。実際の声には blockquote を使い、記入例と区別する。
- .types は、選べる仕様を並べる。狭い画面では縦にする。
- #nagare の1には .rei。送ってもらう写真の撮り方の例を2枚（窓の全体、窓枠の奥行き）横に並べ、奥行きは .mark の矢印で示す。補足の文は付けない。
- .movie の a は https://www.youtube.com/watch?v=動画ID、target="_blank"、rel="noopener"。JavaScriptなしでもリンクで開く。
- 通常のクリック時だけ .viewer に iframe を作り、https://www.youtube-nocookie.com/embed/動画ID?autoplay=1&rel=0 を読み込む。iframe の referrerPolicy は strict-origin-when-cross-origin にする（無いとエラー153で再生できないことがある）。手元のファイルを直接開いたときは再生できないので、サーバー経由で確かめる。表紙は手元の画像を使い、事前接続しない。閉じるボタン、背景、Esc で閉じたらメディアを取り除く。写真の button は同じ dialog に img を複製する。
- 施工前後は常時表示し、本文の上に左右に並べる。.photos button::before だけで左上に施工前（半透明の濃灰）と施工後（--blue）を表示。右下は拡大の＋、矢印は2枚の間に置く。縦長の写真も .case でそのまま使える。
- .colors は h3、.iro（色見本と色の名前。数は商品に合わせる）の順。写真の下に注記は付けない。
- .mark は写真と同じ座標系を持つインラインSVG。写真の切り抜きはしない。

## 数や形が土台と違うとき

- 縦長の写真を最初の画面に置く：土台は写真の高さに上限が無い。幅390pxで、横長（4:3）は高さ約290px、縦長（3:4）は520pxになり、LINEのボタンがその差の約230pxだけ下がる。写真は切り抜かない。縮め方と高さの上限は、デザイン担当が決める。
- 実績の札が1つ：そのままだと左と下に線が残り、700px以上で幅が4割になる。.proof div:only-child{width:100%;border:0;padding:0} を、style のいちばん最後に足す（途中に置くと、あとに来る700px以上の指定に負ける）。
- 費用の表が2列（見出しと金額1つ）：そのまま使える。幅はほぼ半分ずつになり、金額の列が赤と濃青の見出しになる。
- 図：新しく作る図は、幅960px未満では1列にする。文と横に並べると図の中の字が縮む。13px以上に見えるかを check_page.py で確かめる。札の余白の数値は、デザイン担当が決める。

## 確認方法

専用CSSと共通CSSは head の style にまとめる。通常の外部素材は Google Fonts のみ。動画は選択したときだけ読み込む。動きを追加する場合は prefers-reduced-motion に対応する。
題と見出しが1行に収まらないときは fitTitles() が14pxまで文字を小さくする。端末が文字を勝手に広げるのを防ぐ text-size-adjust は、全要素に付ける。
横幅、改行、文字の大きさ、拡大、時間外の表示は check_page.py で調べる。360・390・768・1366pxでFAQ、追従バー、ページ内リンク、動画の開閉を確認する。1024pxも加え、QR札と本文の重なり、時間外の表示、JSなしの文章と図を確認する。390pxと1366pxの高さは、画像と書体の読み込み後にすべての details を閉じ、document.documentElement.scrollHeight で測る。

## 共有画像

- 下絵のHTML（og.html。公開はしない）は固定の1200×630px。そのLPの施工後の写真に、地域、共有の題、社名を大きく重ねる。ページと同じ色変数と Montserrat、Noto Sans JP を使う。
- 画像を書き出すときは表示倍率100%、ピクセル比1で、画像と書体の読み込み完了後に1200×630pxの範囲を切り出す。公開用の画像は images/og.jpg。下絵のHTMLと公開用JPEGを区別する。
- head に og:image の絶対URL、og:image:width 1200、og:image:height 630、twitter:card summary_large_image を設定する。複製時はcanonicalと共有先のページ情報をそろえる。
