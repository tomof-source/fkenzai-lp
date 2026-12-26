# フクシマ建材のLP共通部品

台風・床シート・防犯・猫・西日用には同じ階層に index.html を複製する。
head のページ情報とリンク先は各LPの指定に合わせる。公開前の noindex, nofollow と track.js の読み込みを保つ。
CSSには要素名を使った指定もある。class と一緒に表中の要素と親子関係を写す。

## 色・文字・余白

|用途|変数と値|使い方|
|---|---|---|
|基本の青|--blue #0071bc、--deep #015591|社名・見出し線、リンク・電話ボタン|
|背景と見出し|--sky #e1eff5、--navy #003b51|章背景と声、見出しとフッター|
|アクセント|--green #31a887|見出し線、試算の左線|
|専用色|--line #2bac38、--price #ed1c24|前者はLINEだけ、後者は金額だけ|
|文章|--ink #333、--sub #555|本文、注記|
|面と区切り|--white 白、--pale #f2f2f2、--gray #ccc|白地・濃色面の文字、表の行見出し、罫線|
|書体|Montserrat、Noto Sans JP|欧数字、日本語の順。見出しは700|
|文字|--fs16、--fs13、--fs14|本文16px以上、注記13〜14px|
|見出し|--fs23〜--fs34、--fs18〜--fs24|章23〜34px、小見出し18〜24px|
|操作|--tap 44px、--radius 6px|操作の最小高とボタンの角丸。LINEは白の太字18px以上|
|横幅|--edge 4vw、700px以上は5vw|左右の余白。内容は最大1040px、通常章は広い画面で最大900px|
|章の上下|--s26、--s58|700px未満は26px、以上は58px。見出し下は12px、16px|
|部品内|--s8、--s12、--s16、--s20|8〜20pxで関連する要素をまとめる。数値は冒頭の :root で管理|

## 部品の使い方

|class|使いどころ|変えてよい所|保つ所|
|---|---|---|---|
|.wrap / .mast|本文幅、先頭のheader|章リンクの文言と行き先|社名、リンクと章IDの一致|
|.opening / .hero / .lead / .intro|最初の写真、声、導入|地域・題・写真・声|冒頭全体を.openingで囲み、.hero内の.leadにh1（小見出し込みで1個）、figureとfigcaption、事例へのリンク|
|.unit / .copy / .ending|文節、本文の1行|原稿に応じた区切り|短い語群は.unitで囲み間にwbr。原稿の行ごとに.copyを分ける。スマホで語尾だけ残る場合は末尾の短い文節を.endingで囲む。.nbは全幅で改行しない|
|.result / .proof|数字の説明、実績の札|根拠のある数字・説明|数字に条件を添える。札は3つ|
|.actions / .consult|冒頭・末尾の連絡先、途中のaside|誘導文と注記|冒頭は.hero内の.lead直後に.actions.wrapを1組置く。700px以上は説明文の下、未満は実績の下に表示。末尾は #closing 内に.actionsを置く|
|.js_gtm_line_click|LINEの全リンク|各LPのline_from|計測class、公式LINEのURL、緑地に白文字|
|.js_gtm_tel_click|電話の全リンク|受付時間の表記|計測class、tel:0120914180|
|.sticky|画面下のnav|各LPのLINEリンク|700px未満で表示。最後のボタンが見えたら隠すJSと下端の安全余白|
|.chapter / .tint / .ruled|section、淡青背景、境界線|章ID、見出し、背景の有無|直下の.wrapとh2、二色線と余白|
|.case / .minor|articleの主事例と小事例|写真・相談内容・声・工事情報|施工前から後の順（.minorは700px以上で上から下、矢印も下向き）、声はblockquoteに原文で掲載|
|.photos / .viewer|写真の比較と拡大|画像パス、alt、実寸|縦横比、buttonのaria-haspopup、dialogと閉じる操作|
|.story|体感の案内など、本文に写真を1枚添える場合|本文・写真|700px以上で左に本文、右に写真|
|#plast .read-story / .full-story|導入秘話の入口と全文へのリンク|文言・記事URL|どちらも.moreを併用。前置き直下の青いボタンと物語の直後のリンクは同じ記事へ|
|#plast .journey / .scene|導入秘話の3場面|h3・本文・写真|.journey直下に.sceneを3つ置く。番号と縦線はCSSで表示。最初は濃紺に文字のみ、次は.trial、最後は白地の.accepted|
|#plast .catalog / .feature|写真で特長を説明する一覧|h3・各項目のh4・本文・写真|.catalog内に見出し、.feature、最後に出典のsmall。番号はCSSで表示|
|.more|関連記事・公式サイト|表示名とURL|リンク先が分かる文言と矢印|
|.price / .example|費用表と試算|項目・単位・価格・条件|窓の大きさ・推奨仕様・他社の3列。captionに単位、thにscope。見出しは.nbとwbrで語を保ち、試算を表と合わせる|
|.limits|注意点のdl|項目と理由|dtとddの組|
|.owner / .award|代表紹介・実績|写真と確認済みの情報|本人の言葉、受賞年|
|.steps / .ic|工事までのol、絵|項目数・順序・自作SVG|番号と手順の一致、装飾用SVGのaria-hidden|
|.question|よくある質問|質問と回答、件数|1問ごとにdetailsとsummaryを組にする|
|.foot|footerの会社情報|確認済みの所在地・受付時間|濃紺地に白文字、電話番号の下線と計測class|

## 導入秘話とカタログの組み方

- .scene は h3、p、写真がある場合は figure の順。電話の返答、再度のメール、現在の認定を strong で強調する。.trial の p は .copy を3つ並べる。スマホでは本文を全幅にし、その下に .home の写真と説明を横に並べる。.accepted の .award-day はスマホでは本文の下に置く。
- .feature の先頭は div に h4 と p を入れる。次に .plates の中に主・副の順で figure を置く。ガラスのように1枚の場合は .feature に .measure を足し、.plates の代わりに figure.glass を置く。元画像560×420の表示幅は最大420px。
- 両部品の figure は button（type="button"、aria-haspopup="dialog"）内の img と、直後の figcaption で構成する。画像は images/ から読み、alt と実寸の width・height を付けて全体を表示する。既存の .viewer で拡大し、本文と説明は常に表示する。
- 専用の指定は #plast と #hiyo の中に限定する。別の章へ移す場合は対応するCSSの章IDも合わせる。

## 防音だけの部分と確認方法

|class|使いどころ|変えてよい所|保つ所|
|---|---|---|---|
|.wave|数値横の波形|別のLPでは外せる|文字に重ねない|
|.sound|音別の一覧|別のLPでは分類と絵を差し替えるか外す|1項目につきliを1つ使い、絵と名称を横に並べる|

専用CSSは末尾にまとめる。外部素材の読み込みはGoogle Fontsのみ。動きを加える場合は prefers-reduced-motion で停止する。
360・390・768・1366pxで横幅、改行、拡大、FAQ、追従バーを確認する。390pxではFAQを閉じた高さを11,500px以内に収める（導入秘話の見せ場がある防音LPだけは12,500px以内）。
