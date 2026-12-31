LPを、防音LP（lp/bouon）と同じ作り方で作るための道具

作り方の正本は、共有ドライブ「AI業務スペース」の 00_はじめに/LP共通の作り方.md。ここには道具の使い方だけを書く。
どれも、このリポジトリのいちばん上のフォルダで動かす。Python と playwright が要る（無ければ pip install playwright のあと、python -m playwright install chromium）。
原稿の書き方の見本は、社内の 記事LP/lp-bouon-v3/原稿.md。

使う順番
1．start_lp.py　土台を写す
　python -X utf8 tools/lp-base/start_lp.py フォルダ名 作業用の置き場所
　images/line-qr.png と images/og.jpg は入らないので、次の2で作る。lp/フォルダ名/ に入れるのは index.html、track.js、images だけ（土台の部品.md を入れると build_lp.py が止まる）
2．make_qr.py　パソコンの札のQRを作り、読み取って確かめる。segno、Pillow、opencv-python が要る
　python -X utf8 tools/lp-base/make_qr.py フォルダ名 出す年_月 名前 LINEのロゴ画像 作業用の置き場所
　名前は、控えのファイルに付ける日本語（例 防音LP）
　共有の画像 og.jpg（横1200・縦630）は手で作る
3．kugiri.py　改行の仕組みを入れる（Codexの見た目ができたあと。文を直したら、もう一度）
　python -X utf8 tools/lp-base/kugiri.py lp/フォルダ名/index.html 守る言葉
　copy で囲んでいない写真の説明、表、小さい字にも切れ目を入れる。題と見出しは1行に収める物なので入れない（入らないときは言葉を短くする）
　a と button の中、span だけの文は触らない。残った長い文は、道具が最後に一覧で出す。× が出たら、手で <wbr> か <span class="nb"> を入れる
　守る言葉には、途中で折りたくない商品名などを、空白で区切って並べる。janome が要る
4．check_genko.py　原稿とページを1文ずつ突き合わせる。題名と説明、同じ言葉の出てくる回数も見る
　python -X utf8 tools/lp-base/check_genko.py 控えの原稿.md lp/フォルダ名/index.html
　原稿は、社内の控えの場所から、ドライブの名前で始まる場所（G:/…）で渡す
　うしろのページを書かずに原稿だけを渡すと、決まっていない印、使わない言葉、金額と約束の行を出す（手順4と5で使う）
5．check_page.py　見た目と文章の決まりを、80通りの幅で確かめる
　python -X utf8 tools/lp-base/check_page.py lp/フォルダ名/index.html --shots 画面写真を置くフォルダ
　80通りの幅で2分ほどかかる。動きは止めた状態（prefers-reduced-motion）で見る。作っている途中は、うしろに --quick を付けると6通りの幅だけで早く終わる
　本番に出したあとは、https://f-kenzai.com/lp/フォルダ名/ を渡すと、公開中のページを確かめられる
6．リンク、計測、検索の設定、写真の位置情報は ../company-deploy-lp/ の build_lp.py と check_lp.py

結果の見方
・× は不合格。直して、× が0件になるまで進まない
・△ は人の目で見る所。残すなら、わけを検品担当と代表への報告に書く

新しい指摘をもらったら
・言葉や形は、kimari.py に1行足す。大きさや並びは check_page.py に足す。納期や工事の時間のように商品で変わる物は、その商品のLPだけで見る
・足したら、指摘を受けた版で × が出て、直した版で出ないことを確かめ、全部のLPに1回かける

ほかの物
・parts.md　部品の使い方。Codexに渡す。parts_bouon.md　防音と内窓プラストだけの部品。そのLPのときだけ渡す
