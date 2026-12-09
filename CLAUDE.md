# DAYPIRATES サイト(旧 PROJECT MEGAMI)引き継ぎメモ

ユーザーは「だいき」。日本語のタメ口で、関西弁は使わない(標準語)。使用量に厳しい(大きいファイルを丸ごと読まない、画像は1回だけ確認、大きい作業の前に一言聞く)。

## ファイル
- 本番: このリポジトリ(roytaroo/project-megami)の main を GitHub Pages で公開 → https://roytaroo.github.io/project-megami/ 。直したら main に commit・push で反映
- 中身は `index.html` 1ファイル + `media/`(旧サイトの `assets/` は使っていない)
- プレビュー用Artifact: https://claude.ai/artifact/TLqseUgAfLkhWhwWRzJ7KV(新しいmediaを足したら publish の `files` に入れる)
- 画像は WebP・長辺1200px以内(縦長スマホ画面は幅760)にそろえる。重いと遅いと言われた

## 構成
- 上: 夜の美術館(`#mg-tour`)。WebGLの粒子の通路と、CSSの3D展示
- 空の星座: `.mg-sky` canvasに `paintSky()` が描く。黄道星座7つ(展示1〜7 = いて/ふたご/おひつじ/おうし/おとめ/しし/さそり)。歩いても動かず、カメラの向きでだけ回る。目立たない背景扱い
  - 星座絵は Stellarium の modern illustrations(Johan Meuris、Free Art License)の輪郭を点にしたもの。フッターにクレジットあり
  - データを作るスクリプト: `scratchpad/sc2/build.py`(出力は zodiac.json)
- 下: 作品一覧(`#works`、明るいクリーム地)。`buildWorks()` が展示DOMと `mg-library` のJSONから作る
  - 各作品の画像は横スワイプ(`.wk-track`)。1枚だけの作品は `.wk-solo`。`W` 配列の `box`/`w` で画像サイズを揃える
- フォント: Adobe Fonts のキット `zrh4yyb`(だいきのアカウント、許可ドメイン roytaroo.github.io と localhost)。roc-grotesk(500/900)・roc-grotesk-wide(900)・source-han-sans-cjk-ja(500/700/900)。CJKなのでJSの埋め込みコード(head先頭)。読み込めると `html.wf-active` が付く
  - 読めない環境(Artifactのプレビューなど)では Google Fonts の Archivo / Zen Kaku Gothic New / M PLUS 1 Code / JetBrains Mono で表示される
  - ドメインを足すときはキットの許可ドメインも足す(Adobeのツール font_update_kit)

## 決まったこと・NG
- 明朝体はNG。ボタンは箱にせず、下線つきの文字だけ。エントランスの看板・チケット・紫のAI配色はNG
- 展示の絵の上を横スワイプ = 画像送り、それ以外の場所を横スワイプ = 部屋移動
- ROYのアイコンのすぐ下の1行は削除済み

## 保留
- YouTubeのテレビ枠: だいきがChatGPTで生成する(プロンプトは会話で渡した)。届いたら、緑の画面部分の位置を測ってサムネを重ね、切り替えアニメを付ける
- Adobe Fonts の見た目はまだ本番で目視確認していない(この環境からは use.typekit.net が見られない)
- 忘れ物センターを載せるか(返事待ち)
