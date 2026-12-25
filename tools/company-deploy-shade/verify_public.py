"""送ったあと、公開ページが送ったものと同じか、画像が全部読めるかを外から確かめる。"""
import hashlib
import re
import sys
import time
import urllib.request

path, url = sys.argv[1], sys.argv[2]
body = open(path, 'rb').read()


def get(u):
    q = urllib.request.Request(u, headers={'User-Agent': 'fkenzai-lp-deploy-check', 'Cache-Control': 'no-cache'})
    with urllib.request.urlopen(q, timeout=30) as r:
        return r.read()


def retry(fn):
    for i in range(6):
        try:
            if fn():
                return True
        except Exception as e:
            print('取り直し:', e)
        time.sleep(10)
    return False


if not retry(lambda: hashlib.sha256(get(f'{url}?check={time.time_ns()}')).digest() == hashlib.sha256(body).digest()):
    sys.exit('公開ページが、送ったものと一致しません')
refs = sorted(set(re.findall(r'images/[^"\s]+\?v=[0-9a-f]{10}', body.decode('utf-8'))))
if not refs:
    sys.exit('画像の参照が見つかりません')
for ref in refs:
    local = path.rsplit('/', 1)[0] + '/' + ref.split('?')[0]
    want = open(local, 'rb').read()
    if not retry(lambda: get(url + ref) == want):
        sys.exit('公開ページの画像が、送ったものと違います: ' + ref)
print(f'公開ページと画像{len(refs)}枚が、送ったものと一致')
