"""送ったあと、公開ページのファイルが送ったものと同じかを外から確かめる。違えば終了コード1（直しも戻しもしない）。"""
import pathlib
import sys
import time
import urllib.request

root, bad = pathlib.Path('dist/lp'), []
files = sorted(f for f in root.rglob('*') if f.is_file())
for f in files:
    rel = f.relative_to(root).as_posix()
    url = 'https://f-kenzai.com/lp/' + (rel[:-len('index.html')] if rel.endswith('/index.html') else rel)
    for i in range(5):
        try:
            q = urllib.request.Request(f'{url}?check={time.time_ns()}', headers={'User-Agent': 'fkenzai-lp-deploy-check', 'Cache-Control': 'no-cache'})
            if urllib.request.urlopen(q, timeout=30).read() == f.read_bytes():
                break
        except Exception as e:
            print('取り直し:', url, e)
        time.sleep(8)
    else:
        bad.append(url)
if bad:
    sys.exit('公開ページが、送ったものと違います:\n- ' + '\n- '.join(bad))
print(f'公開ページの{len(files)}ファイルが、送ったものと一致')
