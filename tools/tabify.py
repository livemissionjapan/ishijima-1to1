# 1to1シートを「共通の上部（hero・実績・30秒）＋6つのタブ」に組み替える（2026-12-04 石島指定・Codexと設計相談）。
# 既存のセクションidはそのまま残し、#goose などで来たら所属タブを開いてから移動する。
import re

TABS = [  # (パネルid, タブ名, 入れるセクション)
    # 2026-12-13 石島指定：なぜ？を紹介するに統合（なぜを先頭に）
    ('refer',    'なぜ？・紹介する',  ['origin', 'help', 'goose', 'referral', 'not']),
    ('profile',  '1to1＋GAINS',       ['sheets']),
    # 2026-12-13 石島指定：サービスは キリモリ → 資金繰り表 → 経理代行 の順
    ('service',  'サービス',          ['kiri-why', 'kiri-value', 'kiri-save', 'academy', 'kiri-admin', 'kiri-reward', 'cash', 'what', 'case']),
    # 2026-12-13 石島指定：アドバンスド1to1・レベル2・マンダラを1ページに
    ('deep',     '1to1研修シート',    ['adv1to1', 'lv2', 'mandala']),
]

DEEP = ('adv1to1', 'lv2', 'mandala')  # tools/shikin_deep.html から入れるセクション

SERVICE_TOC = '''<nav class="ptoc rv" aria-label="サービスの目次"><a href="#kiri-why">キリモリ<small>店長の育成アプリ</small></a><a href="#cash">資金繰り表<small>相談は無料</small></a><a href="#case">経理代行<small>7店舗の会社の事例</small></a></nav>'''
DEEP_TOC = '''<nav class="ptoc rv" aria-label="1to1研修シートの目次"><a href="#adv1to1">アドバンスド1to1<small>10の質問</small></a><a href="#lv2">1to1レベル2<small>個別ミーティングシート</small></a><a href="#mandala">マンダラチャート<small>コンタクトサークル</small></a></nav>'''
REFER_TOC = '''<nav class="ptoc rv" aria-label="紹介するの目次"><a href="#origin">なぜ？<small>この仕事をする理由</small></a><a href="#help">金の卵<small>紹介したい社長</small></a><a href="#goose">金のガチョウ<small>紹介元になる方</small></a><a href="#referral">お繋ぎ文<small>そのまま送れます</small></a><a href="#not">望ましくない紹介<small>先にご確認を</small></a></nav>'''

def tabify(out, deep):
    blocks = {}
    def cut(sid):
        nonlocal out
        m = re.search(r'(?:<!-- [^>]*-->\s*)?<section id="%s"[^>]*>.*?</section>\s*' % sid, out, re.S)
        assert m, sid
        blocks[sid] = m.group(0).strip()
        out = out[:m.start()] + out[m.end():]
    for _, _, ids in TABS:
        for sid in ids:
            if sid in DEEP:
                continue
            cut(sid)
    for sid in DEEP:
        m = re.search(r'(?:<!-- [^>]*-->\s*)?<section id="%s"[^>]*>.*?</section>' % sid, deep, re.S)
        assert m, sid
        blocks[sid] = m.group(0).strip()

    def retint(html, on):  # パネル内で背景を交互にする（濃紺のシートはそのまま）
        def f(m):
            cls = [c for c in (m.group(2) or '').split() if c != 'tint']
            if on and 'dark' not in cls:
                cls.append('tint')
            return '<section id="%s"%s>' % (m.group(1), (' class="%s"' % ' '.join(cls)) if cls else '')
        return re.sub(r'<section id="([^"]+)"(?: class="([^"]*)")?\s*>', f, html, count=1)

    bar = ''.join('<a class="mt" role="tab" href="#%s" id="mt-%s" aria-controls="%s" aria-selected="%s">%s</a>'
                  % (pid, pid, pid, 'true' if i == 0 else 'false', name) for i, (pid, name, _) in enumerate(TABS))
    panels = []
    for i, (pid, name, ids) in enumerate(TABS):
        inner = '\n'.join(blocks[s] for s in ids)  # 背景色は元のセクションのまま（交互になっている）
        if pid == 'refer':
            # 先頭＝なぜ？は2列のレイアウトなので、目次はその上に1段で置く（2026-12-18 石島「バグってる」）
            inner = inner.replace('<div class="narrow">', '<div class="wrap ptoc-top">' + REFER_TOC + '</div>\n  <div class="narrow">', 1)
        elif pid == 'service':
            inner = inner.replace('<div class="wrap">', '<div class="wrap">' + SERVICE_TOC, 1)
        elif pid == 'deep':
            inner = inner.replace('<div class="narrow">', '<div class="narrow">' + DEEP_TOC, 1)
        panels.append('<div class="mpanel%s" id="%s" role="tabpanel" aria-labelledby="mt-%s">\n%s\n</div>'
                      % (' on' if i == 0 else '', pid, pid, inner))
    # メニューは一番上（ヘッダーの直下）。中身はヒーローと数字の下（2026-12-05 石島指定）
    menu = '\n<!-- MAIN TABS -->\n<div class="mtabs" id="tabs"><div class="mtabs-in" role="tablist" aria-label="ページの切り替え">%s</div></div>\n' % bar
    h = out.index('</header>') + len('</header>')
    out = out[:h] + menu + out[h:]
    assert out.count('<!-- PANELS -->') == 1
    out = out.replace('<!-- PANELS -->', '<div id="tabs-anchor" aria-hidden="true"></div>\n' + '\n'.join(panels))

    # ヘッダーのナビをタブへ
    out = re.sub(r'<nav class="nav" aria-label="ページ内ナビゲーション">.*?</nav>',
                 '<nav class="nav" aria-label="ページ内ナビゲーション">' +
                 ''.join('<a href="#%s">%s</a>' % (pid, name) for pid, name, _ in TABS) + '</nav>', out, count=1, flags=re.S)
    return out
