LPを、防音LP（lp/bouon）と同じ作り方で作るための道具

作り方の正本は、共有ドライブ「AI業務スペース」の 00_はじめに/LP共通の作り方.md。ここには道具の使い方だけを書く。
どれも、このリポジトリのいちばん上のフォルダで動かす。Python と playwright が要る。

使う順番
1．start_lp.py　土台を写す
　python -X utf8 tools/lp-base/start_lp.py フォルダ名 作業用の置き場所
2．kugiri.py　改行の仕組みを入れる（Codexの見た目ができたあと。文を直したら、もう一度）
　python -X utf8 tools/lp-base/kugiri.py lp/フォルダ名/index.html 守る言葉
　守る言葉には、途中で折りたくない商品名などを、空白で区切って並べる。janome が要る
3．check_genko.py　原稿とページを1文ずつ突き合わせる
　python -X utf8 tools/lp-base/check_genko.py 原稿.md lp/フォルダ名/index.html
4．check_page.py　見た目と文章の決まりを、80通りの幅で確かめる
　python -X utf8 tools/lp-base/check_page.py lp/フォルダ名/index.html --shots 画面写真を置くフォルダ
　作っている途中は、うしろに --quick を付けると6通りの幅だけで早く終わる
　本番に出したあとは、https://f-kenzai.com/lp/フォルダ名/ を渡すと、公開中のページを確かめられる
5．リンク、計測、検索の設定、写真の位置情報は ../company-deploy-lp/ の build_lp.py と check_lp.py

結果の見方
・× は不合格。直して、× が0件になるまで進まない
・△ は人の目で見る所。残すなら、わけを検品担当と智和さんへの報告に書く

智和さんから新しい指摘をもらったら
・同じ指摘を次のLPで受けないように、機械で見つけられる物は check_page.py に足す
・足したら、指摘を受けた版で × が出て、直した版で出ないことを確かめる

ほかの物
・parts.md　部品の使い方。Codexに渡す
