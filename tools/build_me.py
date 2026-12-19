# Builds me/index.html (Obbamart's fixed page) from index.html + me/data.txt.
# Usage: python3 -I tools/build_me.py   (run from the repo root)
import re
h=open('index.html').read()
d=open('me/data.txt').read().strip()
assert re.fullmatch(r'[zp]=[A-Za-z0-9_-]+',d)
h=h.replace('<title>linkripple 免費連結頁產生器</title>','<title>Obbamart 我的韓國世界</title>',1)
h=h.replace('<script>\n{','<script>self.LR_DATA="%s";</script>\n<script>\n{'%d,1)
assert 'self.LR_DATA="' in h
open('me/index.html','w').write(h)
