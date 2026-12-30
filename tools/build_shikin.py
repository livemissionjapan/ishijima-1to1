# 1to1シート本番（index.html・資金繰り版）を組み立てる。2026-11-29 に資金繰り版を本番へ乗せ替え。
# 頭（CSS）・フッター・スクリプトは旧シート old.html から取り、本文は tools/shikin_body.html、1to1シート・GAINSは tools/shikin_sheets.html。
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(R, 'old.html'), encoding='utf-8').read()
body = open(os.path.join(R, 'tools', 'shikin_body.html'), encoding='utf-8').read()
css = open(os.path.join(R, 'tools', 'shikin_extra.css'), encoding='utf-8').read()
head = src[:src.index('</style>')] + css + src[src.index('</style>'):src.index('<header class="top">')]
head = head.replace('<title>石島 亮太｜飲食店専門の経理代行（BNI Trust）1to1シート</title>', '<title>石島 亮太｜キリモリ・飲食店専門の経理代行（BNI Trust）1to1シート</title>')
sheets = open(os.path.join(R, 'tools', 'shikin_sheets.html'), encoding='utf-8').read()  # 資金繰り版専用（index.html の 1to1シートを元に編集）
story2 = src[src.index('<!-- STORY 2 -->'):src.index('<footer>')]
tail = src[src.index('<footer>'):]
out = head + body + '\n' + sheets + tail  # マイストーリー（story2）は 2026-12-05 石島指定で外した
import sys; sys.path.insert(0, os.path.join(R, 'tools'))
from tabify import tabify  # 6つのタブに組み替え（2026-12-04）
out = tabify(out, open(os.path.join(R, 'tools', 'shikin_deep.html'), encoding='utf-8').read())
TABJS = open(os.path.join(R, 'tools', 'tabs.js'), encoding='utf-8').read()
assert out.count('</body>') == 1
out = out.replace('</body>', '<script>\n' + TABJS + '</script>\n</body>')
GA = open(os.path.join(R, 'tools', 'ga_snippet.html'), encoding='utf-8').read()  # アクセス解析
assert out.count('</body>') == 1
out = out.replace('</body>', GA)
open(os.path.join(R, 'index.html'), 'w', encoding='utf-8').write(out)
print('index.html', len(out))
