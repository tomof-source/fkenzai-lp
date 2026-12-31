LPの置き場所と、会社サーバーへの自動反映

決まりの正本は、共有ドライブ「AI業務スペース」の 00_はじめに/LP作業のルール.md（TAS ARTさんのルールと、打ち合わせの内容）。

置き場所
・LPは1本ごとに lp/フォルダ名/ に分ける。フォルダ名は半角英小文字・数字・ハイフンだけ
・CSS、JS、画像も、そのLPのフォルダの中に置く
・確認用　https://tomof-source.github.io/fkenzai-lp/lp/フォルダ名/ （検索に出ない。計測もしない）
・本番　　https://f-kenzai.com/lp/フォルダ名/

LPを1本足すとき
1．lp/フォルダ名/index.html を作る。track.js は lp/bouon/ から写す（lp/shade/ の物は写さない。いまの /shade/ と同じ広告と解析のタグが入っているため）
2．head に、検索に出さない設定（noindex, nofollow）、正式なURL、track.js を入れる
3．電話のリンクに js_gtm_tel_click、LINEのリンクに js_gtm_line_click の印（class）を付ける
4．LINEは https://f-kenzai.com/official-line/?line_from=◯◯_lp を使う。◯◯は、フォルダ名のハイフンを下線に替えた物（例 train-noise なら train_noise_lp）
5．いまのLP・ホームページ・内窓プラスト専用サイトと、内容が重ならないかを確かめる
6．lp/publish.json に、publish も index も false で足す

本番に出すとき（1本ずつ、智和さんの了承を取ってから）
・lp/publish.json の publish を true にする。検索にも出すときは index も true にする
・lp/shade は、公開中の /shade/ をどうするか決まるまで index を true にしない（同じ内容が2つ検索に出て競合するため）
・はじめの1回だけ、リポジトリの Settings → Secrets and variables → Actions → Variables に LP_DEPLOY_ENABLED を true で作る
・接続の設定は玄関見積ページと同じ Secrets を使う。鍵やパスワードはファイルに書かない

仕組みが守ること
・送り先は public_html/lp/ だけ。サーバー側のファイルを消す設定は使わない
・サーバーに、この仕組みが作ったものではない lp があれば、送らずに止まる
・ルールに合わない物（フォルダ名、LINEの直通リンク、計測の印の付け忘れ、写真の位置情報など）が1つでもあれば、送らずに止まる
・送ったあとに異常があれば、直しも戻しもせずに止まる。TAS ARTさんへ連絡する
・送る前の lp の中身は、Actions の実行結果に30日残る。このリポジトリは公開なので、見せられない物を lp に置かない
・はじめて送るとき、public_html に lp フォルダを1つ作る。WordPressの下書きに /lp/ のページがあるかは外から見えないので、はじめて送る前にTAS ARTさんへ確かめる

下げ方（お客様から載せないでほしいと言われた、商品をやめた、など。智和さんの了承を取ってから）
・publish を false に戻しても、サーバーのページは消えない。送る対象から外れるだけ
・検索から外すだけなら、publish は true のまま index を false にして送る
・ページも下げるなら、publish は true のまま、中身を、終わったことのお知らせと、電話、LINE、近いページへのリンクだけに替えて送る。そのあと田崎さんに、フォルダを消すか、近いページへ移す設定を頼む。消えたのを確かめてから publish を false にする
・外した写真も、サーバーとGitHubの古い版に残る。サーバーの分は田崎さんに頼む

中身の間違いの戻し方（金額の打ち間違いなど。智和さんの了承を取ってから）
・間違えた変更だけをGitHubで取り消し（revert）、main に入れて前の版を送る。ほかのLPの変更まで戻さない
・サーバーや、ほかのページがおかしいときは、戻さずに止めて、TAS ARTさんへ連絡する

タップ数の見方
GA4「公式」の tel_click と line_click を、ページのURL（/lp/フォルダ名/）で分けて見る
防犯診断の line_click は、相談文の画面にある「LINEの案内ページを開く」を押した数。最初の「LINEで相談する」は数えない

手元で確かめる
python tools/company-deploy-lp/build_lp.py --all
python tools/company-deploy-lp/check_lp.py 画面写真を置くフォルダ

触らないもの
公開中の玄関見積（genkan-mitsumori/、tools/company-deploy/、deploy-genkan-company.yml）
