# フクシマ建材のLP共通部品

新しいLPの土台は start_lp.py で写す。使い方と、ほかの点検の道具は README.md にある。
head のページ情報とリンク先は各LPの指定に合わせる。公開前の noindex, nofollow と track.js の読み込みを保つ。
CSSには要素名を使った指定もある。class と一緒に表中の要素と親子関係を写す。

## 章の並び

ヘッダー → .opening → #iriguchi → #oto → #jirei（事例1〜3）→ #plast（#tsukuri、検討中の質問3つ、導入秘話）→ #hiyo（他社との違い、動画、費用表、#glass、概算相談）→ #jirei2（事例4〜6）→ #fit → #taiken → #nagare → #faq → #closing → footer の順に置く。

- 淡青の .tint は #iriguchi、#plast、#fit、#closing に使う。白い章が続く #jirei、#jirei2、#nagare、#faq は .ruled で区切る。代表の言葉は白い章の中で .owner の背景を淡青にする。
- ページの長さに上限を設けず、長さより読みやすさを優先する。同じ説明を2回書かない。防音LPの文章・順序は原稿.mdを正本とする。編集用の目印や指示は出さない。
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

## 部品の使い方

|class|使いどころ|変えてよい所|保つ所|
|---|---|---|---|
|.wrap / .mast|ヘッダー|社名|右上に章へのリンクは置かない。章へのリンクは .mokuji にまとめる。nav は追従バー専用|
|.mokuji|目次|章の短い名前とリンク|最初の画面のLINEと電話のボタンのすぐ下。h3 の「目次」と、a を並べた div。899px以下は2列、900px以上は5列。1項目は7文字まで（320pxで1行に収めるため）。リンク高44px以上|
|.opening / .hero / .lead / .intro|最初の写真と導入|地域・題・写真・本文|.hero 内の .lead に小見出しを含む h1 を1つ、拡大できる figure、.intro を置く。スマホは写真を画面幅いっぱいに表示する。写真直下の青地の figcaption に声とお名前をまとめ、全体を #jirei へのリンクにする。PCは写真と声を右列に置く|
|.copy / .nb / .unit|改行|原稿に合わせた区切り|改行は句点だけ。1文を .copy で囲み、どの幅でも1文ごとに行を改める。読点では折らない。1行に入らない文は右端まで続ける。そのとき読点が行の終わりに来ないように、読点の前後の語を .nb でひとまとまりにする。word-break:keep-all と wbr で、語の途中（ガラ｜ス、お｜返事、12.8｜ミリ）では切らない。最後の行は4文字以上残す。text-wrap の balance や pretty は使わない（行が短くなる）。本文は palt で字間を詰める。題と見出しは1行に収める。10〜15dB のような数の範囲は .nb。.unit は h1 だけに使う|
|.result / .proof|数字の説明、実績の札|根拠のある数字・説明|数字に条件を添える。札は3つ|
|.actions / .invitation|冒頭と末尾の連絡先|案内と注記|冒頭は題、左上に .badge を重ねた写真と声、本文、LINEと電話、.mokuji、.result、.proof、.fork の順。700px以上はボタンを横に2つ並べる。電話は白地に濃青枠|
|.fork|読者別の入口|章へのリンク|699px以下は縦に1列、700px以上は2列。初めての方は #oto、比較中の方は #plast|
|.js_gtm_line_click|LINEの全リンク|各LPのline_from|計測class、案内ページのURL、緑地に白文字|
|.js_gtm_tel_click|電話の全リンク|受付時間の表記|計測class、tel:0120914180|
|.sticky|画面下のnav|各LPのLINEリンク|700px未満で表示。最後のボタンが見えたら隠すJSと下端の安全余白|
|.chapter / .tint / .ruled|section、淡青背景、境界線|章ID、見出し、背景の有無|直下の.wrapとh2、二色線と余白|
|.case / .minor|articleの主事例と小事例|写真・相談内容・声・工事情報|施工前から後の順、声はblockquoteに原文で掲載|
|.photos / .viewer|写真の比較と拡大|画像パス、alt、実寸|縦横比、buttonのaria-haspopup、dialogと閉じる操作|
|.story|体感の案内など、本文に写真を1枚添える場合|本文・写真|700px以上で左に本文、右に写真|
|#plast .full-story|導入秘話の全文|文言・記事URL|.journey 直後に .more と併用し、全文へのリンクはここに1つだけ置く|
|#plast .journey / .scene|導入秘話|h4・本文・写真|番号付きの3場面をすべて白地と左の青線でつなぐ|
|#plast .catalog / .feature|写真で特長を説明する一覧|各項目のh3・本文・写真|.catalog内に3つの.feature。出典は写真ごとのfigcaptionに書く。番号はCSSで表示|
|.more|関連記事・公式サイト|表示名とURL|リンク先が分かる文言と矢印|
|.price|費用表|金額、仕様、単位|caption に単位、th に scope。大きさ、推奨仕様、他社仕様の3列。見出しは br で区切り、価格の赤は推奨列だけに使う|
|.limits|注意点のdl|項目と理由|dtとddの組|
|.owner / .award|代表紹介・実績|写真と確認済みの情報|本人の言葉、受賞年|
|.steps / .ic|工事までのol、絵|項目数・順序・自作SVG|番号と手順の一致、装飾用SVGのaria-hidden|
|.question|よくある質問|質問と回答、件数|1問ごとにdetailsとsummaryを組にする|
|.consult|章内の相談|案内と注記|aside 直下に h3、案内の p、.actions、small。スマホはLINE、電話の順に縦積み|
|.movie / .cover|動画の入口|動画URL、表紙、題、注記|a 内に .cover と題を置く。再生印はCSS。注記は直後の small。表紙は960×540。青枠と淡青地で最大幅760px、左端は本文にそろえる。スマホは全幅1列。表紙の alt で動画の内容を説明する|
|.difference|価格差の説明|製品名と相違点|h3 のあとに断熱と防音、枠、対応ガラスの違いを段落で示す|
|.spec|旧仕様への注記|当時と現在の仕様|工事内容の small 直後に small.spec を置く。声に関する補足は blockquote 直後の本文サイズの p にする|
|.minor .photos|事例4〜6|写真2枚と説明|見出し直後に常時表示。スマホは各写真を画面幅に広げて縦に並べる。矢印は並び方向に合わせる|
|.foot|footerの会社情報|確認済みの所在地・受付時間|濃紺地に白文字、電話番号の下線と計測class|

## 相談、計測、写真と動画

- LINEは6本、電話は6本。すべての相談リンクに data-place を付ける。LINEは js_gtm_line_click と案内ページの href="https://f-kenzai.com/official-line/?line_from=bouon_lp"、電話は js_gtm_tel_click と href="tel:0120914180" を使う。HTMLに直通URLやQRの行き先を書かない。案内ページのURLはLINEリンクの href だけに置く。

|種類|data-place の一覧|
|---|---|
|LINE|hero、oto、hiyo、closing、bar、pc_qr|
|電話|hero、oto、hiyo、closing、bar、footer|

- nav.sticky は1つだけ。699px以下で電話とLINEを 1fr 2.1fr に並べる。各2行で small のIDは bar-tel-note と bar-line-note。updateHours() は日本時間の日曜と17時以上・8時未満を時間外とし、初回、30秒ごと、表示復帰時に見直す。updateBar() は #closing .actions が見えたらバーを隠す。
- .pc-line.js_gtm_line_click.pc_qr は700px以上で右下に固定。1280px以上は幅200pxの札に images/line-qr.png を164px角で載せ、本文の右の余白に収める。700〜1279pxはQRを出さず、画面の下端に付けた高さ44pxの1行の札にして、本文に重なる面を小さくする。QRは150px角より小さくすると読めないことがある。updateBar() で #closing が見えたら hidden にする。
- #oto では1行の相談と返信時期、#hiyo では概算と現地確認の条件を伝える。#closing は .examples に「LINEの書き方の例」の見出しと2つの吹き出しを置き、すぐ下に .actions を続ける。実際の声には blockquote を使い、記入例と区別する。
- #hiyo の費用表の直後に諸経費と1か所の工事の説明、他社仕様の注記を置く。#glass では .types にガラス3種を並べ、狭い画面では縦にする。試験の数字を比べる表は載せない。補助金の条件は、よくあるご質問で、調査の際にご提案すると伝える。
- #hiyo の違いの説明のあとに .makers。h4、.spec（行が商品、列が防音効果・12.8ミリの防音ガラス・質感。自社の行に .me）、.radar（商品ごとの6角形の図。スマホは2列、900px以上は4列。インラインSVGで、段は3つ、aria-label に段の数字を書く）、図の読み方の small の順。他社の評価は自社から見た目安だと書く。画像の貼り付けにしない。
- #nagare の1には .rei。送ってもらう写真の撮り方の例を2枚（窓の全体、窓枠の奥行き）横に並べ、奥行きは .mark の矢印で示す。作った画像なので、そのことを small で書く。
- .movie の a は https://www.youtube.com/watch?v=動画ID、target="_blank"、rel="noopener"。JavaScriptなしでもリンクで開く。防音の動画は movie-oto.jpg と 9N9CLlM-CzM、movie-hikaku.jpg と 7o4YZfyc-o0 の組み合わせ。
- 通常のクリック時だけ .viewer に iframe を作り、https://www.youtube-nocookie.com/embed/動画ID?autoplay=1&rel=0 を読み込む。iframe の referrerPolicy は strict-origin-when-cross-origin にする（無いとエラー153で再生できないことがある）。手元のファイルを直接開いたときは再生できないので、サーバー経由で確かめる。表紙は手元の画像を使い、事前接続しない。閉じるボタン、背景、Esc で閉じたらメディアを取り除く。写真の button は同じ dialog に img を複製する。
- #jirei は写真を常時表示し、本文の上に施工前後を左右に並べる。スマホは左右の余白まで広げ、PCは左に写真、右に文を並べる。#jirei2 の工事内容では施設名と敬称をまとめて .nb で囲む。#jirei2 の子どもの声は article に id="otomore"。#oto の .out から移動した際は見出し、写真、声を順に読める。.photos button::before だけで左上に施工前（半透明の濃灰）と施工後（--blue）を表示。右下は拡大の＋、矢印は2枚の間に置く。

## 導入秘話とカタログの組み方

- #plast の最初は #tsukuri.catalog。面の密着、ガラスと膜、採寸の順に .feature を置く。最初の .plates は catalog-waku、plast-uewaku、plast-shitawaku、次は glass-128、catalog-rail。スマホは各1枚を本文幅いっぱいに示す。説明は太字の題と文。理由2の末尾は a.more で #glass へつなぐ。
- 上下枠の .mark は写真と同じ 1000×750 の座標系を持つインラインSVG。上の白いクッション材2か所、下の溝の気密材4か所を丸と線で指す。写真の切り抜きはしない。.measure は窓1つに幅の上・中・下、高さの左・中・右を示す。数字や余分な部品は描かない。各図に role="img" と aria-label を付ける。
- 採寸の次は .colors。枠の色は質問にせず、商品の案内としていつも見せる。h3、.iro（カタログの色見本3枚と色の名前）、選べない色の1文の順。写真の下に注記は付けない。その次が .queries で、details.question 2つ。そのあとに導入秘話の h3、本文、.journey。断りの電話、自宅で試したい気持ち、例外の内諾をそれぞれ strong で強調する。.scene は白地、左の青い線、番号付きの h4、本文、必要なら figure の順。自宅と認定時の写真はスマホで本文の下、700px以上は右側に置く。
- 両部品の figure は button（type="button"、aria-haspopup="dialog"）内の img と、直後の figcaption で構成する。画像は images/ から読み、alt と実寸の width・height を付けて全体を表示する。既存の .viewer で拡大し、本文と説明は常に表示する。
- 専用の指定は #plast と #hiyo の中に限定する。別の章へ移す場合は対応するCSSの章IDも合わせる。

## 防音だけの部分と確認方法

|class|使いどころ|変えてよい所|保つ所|
|---|---|---|---|
|.wave|数値横の波形|別のLPでは外せる|スマホでも数字の右に表示し、文字に重ねない|
|#iriguchi .entry / .answer|音の入り口と内窓の役割|原稿に合わせた改行|.openingと#otoの間に.chapter.tintを置く。壁と窓の違い、すき間、ガラスの薄さ、比較図、対策の順を保つ|
|#oto .pitch|音の高さと止めやすさの説明と図|試験値に合わせた折れ線・絵の位置|音漏れの案内 .out の直後に説明とfigureを置き、図題・SVG・注記の順に並べる。700px以上で左右に並べる|
|.sound|音別の一覧|別のLPでは分類と絵を差し替えるか外す|よく下がる8項目は .clear の二重丸、残る6項目は .partial の半円、難しい2項目は .hard の交差線。1項目につきliを1つ使い、絵と名称を横に並べる|

専用CSSと共通CSSは head の style にまとめる。通常の外部素材は Google Fonts のみ。動画は選択したときだけ読み込む。動きを追加する場合は prefers-reduced-motion に対応する。
題と見出しが1行に収まらないときは fitTitles() が14pxまで文字を小さくする。端末が文字を勝手に広げるのを防ぐ text-size-adjust は、全要素に付ける。
横幅、改行、文字の大きさ、拡大、時間外の表示は check_page.py で調べる。360・390・768・1366pxでFAQ、追従バー、ページ内リンク、動画の開閉を確認する。1024pxも加え、QR札と本文の重なり、時間外の表示、JSなしの文章と図を確認する。390pxと1366pxの高さは、画像と書体の読み込み後にすべての details を閉じ、document.documentElement.scrollHeight で測る。

## 音の入り口の組み方

- #iriguchi の指定は head の style 内にまとめる。.entry の本文と figure は700px未満で縦に、700px以上で左右に並べる。
- figure は figcaption とインラインSVGの順。role="img" と左右の違いが分かる aria-label を付ける。viewBox は 0 0 330 150、文字は --fs14。360px幅でも図の文字を13px以上に保つ。
- 左右の壁・引き違い窓・外から入る青い波は #entry-window を use で共用する。右だけ緑の内窓と空気の層を加える。内窓の先にも小さな波を残す。
- .answer は緑の左線を付けた h3、対策を説明する p、a.more の順。リンク先は #plast 内の .catalog に付けた #tsukuri。そのあとに .options で3つの対策と費用を比較し、3つ目を青枠で強調する。注記の次に .vent を置き、罫線の下に換気口の絵と2文を並べる。絵は role="img" と aria-label を持つインラインSVG、文は本文と同じ --ink、--fs16 とする。

## 音の高さと止めやすさの図

- .pitch 内の専用CSSは head の style 内に置き、#oto に限定する。図はインラインSVGにし、role="img" と内容を説明する aria-label を付ける。文字は --fs14 を使い、390px幅で表示寸法が13px以上になるようにする。
- viewBox は -6 0 356 194。横は100〜5000Hzの18点を左から等間隔に置く。左端を0番としたとき x = 72 + 16 × 番号。縦は下端15、上端55で y = 12 + (55 − 試験値) × 2.5。polyline で順に結び、平滑化しない。
- 防音ガラス12.8ミリの試験値は左から 26.6, 29.4, 29.2, 30.9, 34.6, 35.6, 37.0, 37.5, 38.5, 39.1, 39.9, 40.6, 40.3, 40.7, 43.5, 47.7, 50.9, 54.2（日本板硝子の技術資料 2024年 82ページ）。現場の低減量と混同しないよう数値・目盛りは描かず、注記を残す。
- 大型トラックの絵と文字は折れ線より上に置き、線と縦軸から離す。左から3点目にトラック、9点目に話し声、11点目に踏切を置く。横軸の下にガラスを通る大きな波とガラスで止まる細かい波を並べる。飛行機は横軸の両端に合わせた帯で示す。

## 共有画像

- 下絵のHTML（og.html。公開はしない）は固定の1200×630px。左に地域、題、社名、右に images/train-after.jpg を配置する。ページと同じ色変数と Montserrat、Noto Sans JP を使う。
- 画像を書き出すときは表示倍率100%、ピクセル比1で、画像と書体の読み込み完了後に1200×630pxの範囲を切り出す。公開用の画像は images/og.jpg。下絵のHTMLと公開用JPEGを区別する。
- head に og:image の絶対URL、og:image:width 1200、og:image:height 630、twitter:card summary_large_image を設定する。複製時はcanonicalと共有先のページ情報をそろえる。
