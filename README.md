# 石島亮太 1to1シート（Web版）

公開URL: https://livemissionjapan.github.io/ishijima-1to1/

- `index.html` … 本体＝資金繰り版（2026-11-29 本番化）。**直接編集しない**。`tools/shikin_body.html`（本文）・`tools/shikin_sheets.html`（1to1シート・GAINS）・`tools/shikin_extra.css` を直して `python3 tools/build_shikin.py` で組み立てる
- `old.html` … 旧シート（経理代行版）。build の土台（CSS・ストーリー・フッター・スクリプト）として読むので消さない
- `shikin.html` … 旧URL互換のリダイレクト
- `img/` … 写真（元はGoogleドキュメント版1to1シートから書き出し・JPEG最適化済み）
- `pdf/ishijima_1to1_sheet.pdf` … 略歴・GAINSシート（BNI公式書式）

## 更新手順
1. `tools/shikin_*.html` を編集 → `python3 tools/build_shikin.py`（お繋ぎ文は `<pre class="msg" id="m-…">` の中身）
2. `git commit` → `git push origin main` で数十秒後に公開反映
3. お繋ぎ文の正本は `aminde-consulting-dashboards/bni/data.php` と `.claude/skills/bni-matching/SKILL.md`。**そちらを先に直してからここへ**

## PDF版の作り方（2026-10-28 更新）

PDFは **Web版の「1to1シート・GAINS」部分をそのまま書き出す**（旧 `bni/tools/build_1to1_doc.py` 方式は廃止。Web版と中身がずれ続けたため）。

```bash
python3 -m http.server 8765   # このフォルダで起動
python3 tools/make_pdf.py http://localhost:8765/index.html pdf/ishijima_1to1_sheet.pdf
```

- Chrome（Playwright の channel='chrome'）で A4・4ページ前後に書き出す
- index.html を直したら、必ずPDFも作り直してから commit・push する

## 指示文集（howto.html）

「BNIで毎週使える、AIの指示文集」。ウィークリープレゼン・1to1の準備・お礼文・お繋ぎ文・金の卵・推薦の言葉・1to1シートづくり・アドバンスド1to1の10項目・コンタクトサークルの洗い出し・1to1の振り返り画像の10本（全部、AIが3回に分けて質問して深掘りしてから仕上げる）。各指示文にコピーボタン。目次の上に特別編「事業の設計図をつくる（ビジネスモデル設計・AIリョウタくん）」（正本＝`bni/ナレッジ/ビジネスモデル設計サポート_AIリョウタくん_プロンプト.md`）。指示文は冒頭だけ表示し「全文を表示する」で開く（コピーは常に全文）。1to1シート上部のバナーから開く。

## Googleドキュメント版

`build_1to1_doc.py` の末尾が Drive API で既存ドキュメントを上書きする。
**2026-09-22 時点で `~/.clasprc.json` のリフレッシュトークンが失効しており実行できない**（`python3 tools/gtoken.py` が 400 を返す）。
`clasp login` で再認証すれば復活する。トークンが無い間はスクリプトがHTML生成だけして正常終了するので、PDFは上記の手順で作れる。

## アクセス解析（howto.html）

GA4（アカウント「合同会社LMJ」／プロパティ「石島1to1シート」／測定ID G-V6GDSLFSZN・2026-11-29 開始）。`howto.html` は末尾のスクリプトの `GA_ID`、`index.html` は `tools/ga_snippet.html` を build で差し込む。index のイベント：copy_message（どのお繋ぎ文か）／line_click／go_howto。
イベント：copy_prompt（どの指示文をコピーしたか）／open_video／open_pdf／open_ai／go_sheet（1to1シートへ移った）／share／contact。where に番号や場所が入る。

## 振り返り画像の解説ページ（furikaeri/）

`furikaeri/index.html` … 面談の議事録から1枚の振り返り画像を作る手順（初心者向け）。指示文集の10本目から開く。元ファイルは `amindelacheve/dwave/11_2026年_次期セミナー企画/31_AI講座_受講生セッション/画像の作り方解説/`。`furikaeri-gazo-skill.zip` は Codex・Claude Code 用のスキル（元＝同じ場所の `振り返り画像スキル/`）。見本画像の山田さんは架空。
