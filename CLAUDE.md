# PROJECT MEGAMI（だいきのポートフォリオ）

- リポジトリ: roytaroo/project-megami（main を GitHub Pages で公開。URL: https://roytaroo.github.io/project-megami/）。プレビュー: https://claude.ai/artifact/3TenAh99JfYoFhMUhrVHXi
- `index.html` 1ファイル＋`assets/`。内容は script 先頭の `FEATURED`（上の3作）/ `WORKS`（その他）/ `YT_VIDEOS` / `TWITCH_CLIP` を直す。
- デザイン方針: だいきの既存サイト（BOWFLIT・FLASH PASS・まよナビ）に揃えた黒基調のスタジオ風。ポップ・お遊び要素（ルーレット、傾き、跳ねる飾り）はNGと言われた。
- 並び: BOWFLIT → 忘れ物センター → まよナビ が上。FLASH PASS と ASTER I は個人用なのでリンクを出さない。
- assets: BOWFLIT・まよナビは各サイトのスクショ（Playwright で撮影）、DIEMORT は gamemake/art/raw の夕焼け背景。忘れ物センターは素材が無いので CSS の遺失物札。
- YouTube: `YT_VIDEOS` に @roy_megami の動画7本（RSS https://www.youtube.com/feeds/videos.xml?channel_id=UCqy-m6FZAu7RJ1dx6oh2R7w から。縦型の (Portrait) 版は除外）。環境 kouryaku に www.youtube.com / www.twitch.tv / gql.twitch.tv を許可済み。
- Twitch トップクリップは未設定（公開ページはJS描画でスラッグが取れない）。だいきにクリップURLをもらって `TWITCH_CLIP` に入れる。
- ロゴ: 忘れ物センター・FLASH PASS・VENUS PARTY（旧 megami MMG）・MYOZ は だいきから受け取った画像（assets/logo-*）。PROJECT MEGAMI のロゴはChatGPTに依頼中。
- 直したら main に commit・push すれば Pages に反映される。
