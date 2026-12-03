# PROJECT MEGAMI（だいきのポートフォリオ）

- リポジトリ: roytaroo/project-megami（main を GitHub Pages で公開。URL: https://roytaroo.github.io/project-megami/）。プレビュー: https://claude.ai/artifact/3TenAh99JfYoFhMUhrVHXi
- `index.html` 1ファイル＋`assets/`。内容は script 先頭の `FEATURED`（上の3作）/ `WORKS`（その他）/ `YT_VIDEOS` / `TWITCH_CLIP` を直す。
- デザイン方針: だいきの既存サイト（BOWFLIT・FLASH PASS・まよナビ）に揃えた黒基調のスタジオ風。ポップ・お遊び要素（ルーレット、傾き、跳ねる飾り）はNGと言われた。
- 並び: BOWFLIT → 忘れ物センター → まよナビ が上。FLASH PASS と ASTER I は個人用なのでリンクを出さない。
- assets: BOWFLIT・まよナビは各サイトのスクショ（Playwright で撮影）、DIEMORT は gamemake/art/raw の夕焼け背景。忘れ物センターは素材が無いので CSS の遺失物札。
- YouTube: `YT_VIDEOS` は投稿動画（/videos タブの6本、配信アーカイブは載せない）、`YT_SHORTS` は再生数の多いショート4本。一覧は www.youtube.com/@roy_megami/videos と /shorts のHTMLの ytInitialData から取れる（環境 kouryaku で youtube/twitch を許可済み）。
- Twitch トップクリップは未設定（公開ページはJS描画でスラッグが取れない）。だいきにクリップURLをもらって `TWITCH_CLIP` に入れる。
- ロゴ: 忘れ物センター・FLASH PASS・VENUS PARTY（旧 megami MMG）・MYOZ は だいきから受け取った画像（assets/logo-*）。PROJECT MEGAMI のロゴ（logo-megami.webp、金属調）とエンブレム（emblem.png・favicon.png）、ASTER I のロゴ（logo-aster.webp）、まよナビのアイコン（icon-mayonavi.png、迷える羊＋矢印）も受け取り済み。
- 直したら main に commit・push すれば Pages に反映される。
- 起動演出: 光の輪→MEGAMI→作品名を読み込む表示→幕が上がる（1タブ1回、タップで飛ばせる、動きを減らす設定なら出さない）。
