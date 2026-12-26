# フクシマ建材のLP共通部品

台風・床シート・防犯・猫・西日用には同じ階層に index.html を複製する。
head のページ情報とリンク先は各LPの指定に合わせる。公開前の noindex, nofollow と track.js の読み込みを保つ。
CSSには要素名を使った指定もある。class と一緒に表中の要素と親子関係を写す。

## 章の並び

冒頭 .opening → #iriguchi → #oto → #jirei（事例1〜3）→ #plast（物語、#tsukuri）→ #hiyo（他社との違い、動画、表、相談）→ #jirei2（事例4〜6）→ #fit → #taiken → #nagare → #faq → #closing → footer の順に置く。

- 淡青の .tint は #iriguchi、#plast、#fit、#closing に使う。白い章が続く #jirei、#jirei2、#nagare、#faq は .ruled で区切る。代表の言葉は白い章の中で .owner の背景を淡青にする。
- 390px幅で写真とFAQの details をすべて閉じ、ヘッダーからフッターまで **11,500px以内** を目安とする。防音LPだけは動画2本と物語があるため **13,000px以内** とする。1文ごとの改行と写真の大きさを保ち、余白と配置で調整する。
- 画像は index.html と同じ階層の images/、track.js も同じ階層に置く。

## 色・文字・余白

|用途|変数と値|使い方|
|---|---|---|
|基本の青|--blue #0071bc、--deep #015591|社名・見出し線、リンク・電話ボタン|
|背景と見出し|--sky #e1eff5、--navy #003b51|章背景と声、見出しとフッター|
|アクセント|--green #31a887|見出し線、音漏れ案内の左線|
|専用色|--line #2bac38、--price #ed1c24|前者はLINEだけ、後者は金額だけ|
|文章|--ink #333、--sub #555|本文、注記|
|面と区切り|--white 白、--pale #f2f2f2、--gray #ccc|白地・濃色面の文字、表の行見出し、罫線|
|書体|Montserrat、Noto Sans JP|欧数字、日本語の順。見出しは700|
|文字|--fs16、--fs13、--fs14|本文16px以上、注記13〜14px|
|見出し|--fs23〜--fs34、--fs18〜--fs24|章23〜34px、小見出し18〜24px|
|操作|--tap 44px、--radius 6px|操作の最小高とボタンの角丸。LINEは白の太字18px以上|
|横幅|--edge 4vw、700px以上は5vw|左右の余白。内容は最大1040px、通常章は広い画面で最大900px|
|章の上下|--s14、--s58|700px未満は基本14px、以上は58px。見出し下は8px、16px。罫線や相談枠が接する所は余白を調整する|
|部品内|--s8、--s12、--s16、--s20|8〜20pxで関連する要素をまとめる。数値は冒頭の :root で管理|

## 部品の使い方

|class|使いどころ|変えてよい所|保つ所|
|---|---|---|---|
|.wrap / .mast|本文幅、先頭のheader|章リンクの文言と行き先|社名、リンクと章IDの一致|
|.opening / .hero / .lead / .intro|最初の写真と導入|地域・題・写真・本文|.hero 内の .lead に小見出しを含む h1 を1つ、拡大できる figure、.intro を置く。スマホは写真を画面幅いっぱいに表示する。写真直下の青地の figcaption に声とお名前をまとめ、全体を #jirei へのリンクにする。PCは写真と声を右列に置く|
|.unit / .copy / .nb / .ending|文節、本文の1行|原稿に応じた区切り|見出しは .unit と wbr で文節に分ける。本文・お客様の声・相談・手順・注記は句点ごとに .copy を分け、全幅で display:block にする。途中で切りたくない語句は .nb、文末は .ending を使い、どちらも white-space:nowrap とする|
|.result / .proof|数字の説明、実績の札|根拠のある数字・説明|数字に条件を添える。札は3つ|
|.actions / .consult|冒頭・末尾の連絡先、途中のaside|誘導文と注記|冒頭は.hero内の.lead直後に.actions.wrapを1組置く。700px以上は説明文の下、未満は実績の下に表示。末尾は #closing 内に.actionsを置く|
|.js_gtm_line_click|LINEの全リンク|各LPのline_from|計測class、公式LINEのURL、緑地に白文字|
|.js_gtm_tel_click|電話の全リンク|受付時間の表記|計測class、tel:0120914180|
|.sticky|画面下のnav|各LPのLINEリンク|700px未満で表示。最後のボタンが見えたら隠すJSと下端の安全余白|
|.chapter / .tint / .ruled|section、淡青背景、境界線|章ID、見出し、背景の有無|直下の.wrapとh2、二色線と余白|
|.case / .minor|articleの主事例と小事例|写真・相談内容・声・工事情報|施工前から後の順（.minorは700px以上で上から下、矢印も下向き）、声はblockquoteに原文で掲載|
|.photos / .viewer|写真の比較と拡大|画像パス、alt、実寸|縦横比、buttonのaria-haspopup、dialogと閉じる操作|
|.story|体感の案内など、本文に写真を1枚添える場合|本文・写真|700px以上で左に本文、右に写真|
|#plast .full-story|導入秘話の全文|文言・記事URL|.journey 直後に .more と併用し、全文へのリンクはここに1つだけ置く|
|#plast .journey / .scene|導入秘話の3場面|h3・本文・写真|.journey直下に.sceneを3つ置く。番号と広い画面の縦線はCSSで表示。最初は濃紺に文字のみ、次は.trial、最後は白地の.accepted|
|#plast .catalog / .feature|写真で特長を説明する一覧|h3・各項目のh4・本文・写真|.catalog内に見出し、.feature。出典は写真ごとのfigcaptionに書く。番号はCSSで表示|
|.more|関連記事・公式サイト|表示名とURL|リンク先が分かる文言と矢印|
|.price|費用表|金額、仕様、単位|caption に単位、th に scope。大きさ、推奨仕様、他社仕様の3列。見出しは .nb と wbr で区切り、価格の赤は推奨列だけに使う|
|.limits|注意点のdl|項目と理由|dtとddの組|
|.owner / .award|代表紹介・実績|写真と確認済みの情報|本人の言葉、受賞年|
|.steps / .ic|工事までのol、絵|項目数・順序・自作SVG|番号と手順の一致、装飾用SVGのaria-hidden|
|.question|よくある質問|質問と回答、件数|1問ごとにdetailsとsummaryを組にする|
|.consult|章内の相談|見出し・案内・ボタン・注記|aside の直下に h3、LINE用と電話用の div、small を置く。各 div に案内と関連するリンクを入れ、700px未満では縦に並べる|
|.movie / .cover|動画の入口|動画URL、表紙、題、注記|a 内に .cover と題を置く。再生印はCSS。注記は直後の small。表紙は960×540。箱は最大幅680px、左右の margin は0で本文左端にそろえる|
|.frames / .difference|価格差の説明|製品名と相違点|h3 と本文のあとに .frames 内の p を2つ置く。製品名は strong。他社の商品の図は、つくりの裏が取れるまで描かない|
|.spec|旧仕様への注記|当時と現在の仕様|工事内容の small 直後に small.spec を置く。声に関する補足は blockquote 直後の本文サイズの p にする|
|.minor details|事例の写真を開く|写真2枚と説明|summary に写真の絵、文言、開閉印を並べる。高さ44px以上。中身は .photos だけ。声、補足、工事内容は外に置く|
|.foot|footerの会社情報|確認済みの所在地・受付時間|濃紺地に白文字、電話番号の下線と計測class|

## 相談、計測、写真と動画

- LINE は class="js_gtm_line_click"、電話は class="js_gtm_tel_click" と href="tel:0120914180" を保つ。防音のLINEは https://f-kenzai.com/official-line/?line_from=bouon_lp を使う。全リンクに data-place を付ける。冒頭 hero、音の相談 oto、概算 hiyo、末尾 closing、追従 bar、フッター footer。防音LPではLINEが5本、電話が6本。
- 相談枠は電話の案内を電話番号の直前に置く。最初の相談枠と #closing の .actions の直後には返信時期と住所についての説明を置く。費用の相談枠には現地確認についての注記を置く。
- #hiyo は .difference、.frames、厚いガラスの説明、.movie、推奨仕様と費用の範囲、.price の順。3列目は「他社の内窓＋断熱のペアガラス」。諸経費と窓の使い分けは表直後の p、他社仕様の条件は small にする。
- .movie の a は https://www.youtube.com/watch?v=動画ID、target="_blank"、rel="noopener"。JavaScriptなしでもリンクで開く。防音の動画は movie-oto.jpg と 9N9CLlM-CzM、movie-hikaku.jpg と 7o4YZfyc-o0 の組み合わせ。
- 通常のクリック時だけ .viewer に iframe を作り、https://www.youtube-nocookie.com/embed/動画ID?autoplay=1&rel=0 を読み込む。iframe の referrerPolicy は strict-origin-when-cross-origin にする（無いとエラー153で再生できないことがある）。手元のファイルを直接開いたときは再生できないので、サーバー経由で確かめる。表紙は手元の画像を使い、事前接続しない。閉じるボタン、背景、Esc で閉じたらメディアを取り除く。写真の button は同じ dialog に img を複製する。
- #jirei は写真を常時表示し、本文の上に施工前後を左右に並べる。スマホは左右の余白まで広げ、PCは左に写真、右に文を並べる。#jirei2 の工事内容では施設名と敬称をまとめて .nb で囲む。#jirei2 の子どもの声は article に id="otomore"。#oto の .out から移動した際は写真を閉じたままでも見出しと声が読める。

## 導入秘話とカタログの組み方

- .scene は h3、p、写真があれば figure の順。断りの電話、自分で確かめたい気持ち、例外の内諾の3文をそれぞれ strong で強調する。3場面は常に表示する。スマホでは番号を見出しの左、本文の下に写真を置く。濃紺、淡青、白の順に背景を変える。.home は自宅の写真を約半幅にし、横に説明を添える。.award-day は認定時の写真を幅74%で中央に置き、その下に説明を添える。700px以上では番号を縦線でつなぎ、写真を本文の右に置く。
- .feature の先頭は div に h4 と必要な場合だけ p を入れる。最初の「すき間が小さい」は本文を置かず、見出しと写真2枚、各説明で伝える。次に .plates の中に主・副の順で figure を置く。ガラスのように1枚の場合は .feature に .measure を足し、.plates の代わりに figure.glass を置く。カタログと実物の写真は3対2で並べ、説明を各写真の下に置く。スマホの .glass は幅47%で本文の横に置く。元画像560×420の表示幅は最大420px。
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
360・390・768・1366pxで横幅、改行、拡大、FAQ、追従バー、ページ内リンク、動画の開閉を確認する。写真とFAQは閉じた状態と開いた状態を確認する。390pxの高さは、画像と書体の読み込み後にすべての details を閉じ、document.documentElement.scrollHeight で測る。

## 音の入り口の組み方

- #iriguchi の指定は head の style 内にまとめる。390px幅では章全体を900px以内に収める。.entry の本文と figure は700px未満で縦に、700px以上で左右に並べる。
- figure は figcaption とインラインSVGの順。role="img" と左右の違いが分かる aria-label を付ける。viewBox は 0 0 330 150、文字は --fs14。360px幅でも図の文字を13px以上に保つ。
- 左右の壁・引き違い窓・外から入る青い波は #entry-window を use で共用する。右だけ緑の内窓と空気の層を加える。内窓の先にも小さな波を残す。
- .answer は緑の左線を付けた h3、対策を説明する p、a.more の順。リンク先は #plast 内の .catalog に付けた #tsukuri。直後に .vent を置き、罫線の下に換気口の絵と2文を並べる。絵は role="img" と aria-label を持つインラインSVG、文は本文と同じ --ink、--fs16 とする。

## 音の高さと止めやすさの図

- .pitch 内の専用CSSは head の style 内に置き、#oto に限定する。図はインラインSVGにし、role="img" と内容を説明する aria-label を付ける。文字は --fs14 を使い、390px幅で表示寸法が13px以上になるようにする。
- viewBox は -6 0 356 194。横は100〜5000Hzの18点を左から等間隔に置く。左端を0番としたとき x = 72 + 16 × 番号。縦は下端15、上端55で y = 12 + (55 − 試験値) × 2.5。polyline で順に結び、平滑化しない。
- 防音ガラス12.8ミリの試験値は左から 23.5, 26.2, 28.6, 29.3, 32, 34.3, 35.6, 37.6, 38.5, 39.7, 40.7, 41, 40.3, 39.8, 41.9, 46.3, 49.2, 52.5。現場の低減量と混同しないよう数値・目盛りは描かず、注記を残す。
- 左から3点目にトラック、9点目に話し声、11点目に踏切を置く。横軸の下にガラスを通る大きな波とガラスで止まる細かい波を並べる。飛行機は横軸の両端に合わせた帯で示す。

## 共有画像

- 下絵のHTML（og.html。公開はしない）は固定の1200×630px。左に地域、題、社名、右に images/train-after.jpg を配置する。ページと同じ色変数と Montserrat、Noto Sans JP を使う。
- 画像を書き出すときは表示倍率100%、ピクセル比1で、画像と書体の読み込み完了後に1200×630pxの範囲を切り出す。公開用の画像は images/og.jpg。下絵のHTMLと公開用JPEGを区別する。
- head に og:image の絶対URL、og:image:width 1200、og:image:height 630、twitter:card summary_large_image を設定する。複製時はcanonicalと共有先のページ情報をそろえる。
