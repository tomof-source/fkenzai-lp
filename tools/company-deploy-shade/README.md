西日対策LP 会社サーバーへの自動反映

何をするか
shade/ を直して main に入れると、https://f-kenzai.com/shade/ が新しい版に替わる。送る先は /shade/ だけ。
GitHub Pages に出る写しは確認用で、検索に出さない設定・計測なし。会社サーバー版だけ、検索に出す設定と計測タグを組み立てのときに入れる。

はじめて動かす前に（この順で）
1．TASARTさんに、/shade/ をこちらで更新してよいか、TASARTさん側の作業で上書きされないかを確かめる
2．代表の了承を取る
3．リポジトリの Settings → Secrets and variables → Actions → Variables に SHADE_DEPLOY_ENABLED を true で作る
4．Actions の「西日対策LPを会社サーバーへ反映」を main で Run workflow
SHADE_DEPLOY_ENABLED が true でないあいだは、組み立てと確認だけで、送らない。
接続の設定は玄関見積ページと同じ Secrets を使う。新しい鍵は要らない。

流れ
組み立て → ブラウザで確認 → サーバーの今の版が想定どおりか確認 → 控え（~/lp_backup/shade_日時.tgz） → 送信 → 公開ページで確認 → 失敗したら控えから戻す

止まるとき
・サーバーのページは、送るたびに記録した指紋（~/lp_backup/shade_last.sha256）と比べる。はじめて送るときは、2026-12-25時点の公開版と比べる。それより後にTASARTさんがページを直していると、初回でも止まる
・「こちら以外で変えられています」… TASARTさんなどがページを直している。中身を見て、必要なら shade/ に取り込んでから、overwrite を選んで Run workflow
・「置き場所の違いの疑い」… 公開ページと別のフォルダを見ている。TASARTさんに置き場所を確かめる

止め方と戻し方
・止める … SHADE_DEPLOY_ENABLED を false にする
・戻す … GitHub で直前の変更を取り消して main に入れる。最初の版は ~/lp_backup/shade_original.tgz に残る

気をつけること
・写真は、位置情報などの撮影情報を消してから images/ に入れる（残っていると確認で止まる）
・計測タグは tags_head.html と tags_body.html
・この道具を直しても、玄関見積ページの反映は動かない
