# ゲッティー Tシャツ デザイン

すぱげってぃー AND ONE のマスコット「ゲッティー」を使ったストリート系Tシャツのデザイン案です。
今の版は「グラフィティ・ポップ版」（黒ボディ・白ボディ、表と背中）。

公開ページ（本人のみ閲覧可）: https://claude.ai/artifact/HKGk13QX8wR1ys9Fx6VaHj

## 今のデザイン

**表**
- 右胸（着る人から見て）: ゲッティーのシルエット（黒ボディは白、白ボディは黒）＋黄色いスプレーのにじみ
- 左胸: お店の正式な丸いロゴ（黒ボディは白抜き版、白ボディはカラー版）

**背中（上から）**
- 「AL DENTE」アーチ文字（赤、黄色のふち）
- トマトソースの垂れ＋トマトのしぶき
- カラーのゲッティー（白いふちでステッカー風）、後ろに緑のマーク（反時計回り19度・半透明）とうっすらレンガ壁
- パスタの名前をバスキア風に書き散らし: CARBONARA / CREAM© / PEPERONCINO / PESTO / BASIL / ARRABBIATA™ / ~~BOLOGNESE~~ / ~~VONGOLE~~ / GARLIC GARLIC GARLIC / OLIVE OIL / TOMATO© / 7 MIN.
- 手書きタグ「AND ONE」＋「streetball & ~~pasta~~ spaghetti」
- 「NOODLE COURT #01」

色: 赤・濃い黄色・緑・ボディ色（白か黒）。背中のゲッティーだけフルカラー。

## フォルダ

| フォルダ | 中身 |
|---|---|
| `getty-tshirt.html` | モックアップのページ（ブラウザで開ける。組み立て済み） |
| `source/design.src.html` | ページの元データ（画像の場所が `__CHARA__` などの目印になっている） |
| `assets/` | ページで使う画像（ゲッティー、シルエット、ロゴ、緑のマーク） |
| `assets/getty-hair-fixed.png` | タイトル文字を取って、髪のてっぺんを描き足したゲッティー（元サイズ） |
| `originals/` | 受け取った元の画像（マスコット、ロゴ、マーク、ジェミニ案2枚） |
| `proof/` | マスター確認用の PDF と画像（黒ボディ・白ボディ） |
| `tools/` | ページの組み立てと確認用画像の書き出し |

## 作り直し方

```sh
cd getty-tshirt
python3 tools/build.py        # source と assets から getty-tshirt.html を作る
node tools/proof.js           # proof/getty-black.png と getty-white.png を書き出す（Playwright が必要）
python3 -c "from PIL import Image; a=[Image.open(f'proof/getty-{c}.png').convert('RGB') for c in ('black','white')]; a[0].save('proof/getty-tshirt-proof.pdf', save_all=True, append_images=a[1:], resolution=144); [i.save(f'proof/getty-{c}.jpg', quality=90) for c,i in zip(('black','white'),a)]"
```

## お店の正式ロゴ（logo フォルダ）

正式な丸いロゴ（すぱげってぃー／AND ONE.／エンドワン＋まわりの英語）を、背景を透明にしたデータです。元の画像を2倍に大きくしています（約1800×1800ピクセル）。

| ファイル | 使い道 |
|---|---|
| `logo/andone-logo-color.png` | 元の色のまま。白や明るい色の上に |
| `logo/andone-logo-on-dark.png` | 黒い文字と英語を白にした版。黒や紺の上に |
| `logo/andone-logo-mask.png` | 形だけ（白1色）。好きな1色に塗って使う |

- 元の画像: `originals/andone-logo-official.jpg`（作り直しは `python3 tools/logo_cut.py`）
- ボールの横の灰色の影と、まわりの英語の影は消しています
- 大きく刷るなら、ロゴの元データ（.ai / .svg）を使うのが一番きれいです

## 別案（alt フォルダ）

バスケブランドのマスコットTの雰囲気をまねた別案です。キャラ1体を胸の真ん中に置いて、色を絞っています（柄の大きさは最初の版の60%）。

公開ページ（本人のみ閲覧可）: https://claude.ai/artifact/T46ySfUwysUpXCyhJGzBwa

- **A. スケッチ線画（1色）:** 鉛筆で描いたような線画のゲッティー＋筆記体「Getty Al Dente」＋お店の丸いロゴ（線と同じ色）。ボディは緑（ミントの線）か黒（クリームの線）
- **B. フォークとボール（2色）:** クリーム1色で塗ったゲッティーがボールとフォークを持つ。ボール（点の網）と頭のトマトだけ赤。「Twirlin' Noodle Court」＋お店の丸いロゴ（クリーム色）。ボディは紺か黒
- **C. ポーズのアイデア（ジェミニ案）:** 画像生成AIのジェミニが描いた、別ポーズの案（フォークを肩にかつぐ／指でボールを回す／ベンチでひと休み）。顔が元のゲッティーと少しちがうので、使うならゲッティーを描いた人に描き直してもらう

| ファイル | 中身 |
|---|---|
| `alt/getty-alt.html` | 別案のページ（組み立て済み） |
| `alt/source/alt.src.html` | ページの元データ |
| `alt/assets/` | A案の線画、B案のクリーム部分と赤部分（色は付けずに形だけ持つマスク画像） |
| `alt/assets/andone-logo-mask-640.png` | 下に入れる丸いロゴ（1色で塗るための形） |
| `alt/assets/gemini-pose-*.jpg` | ジェミニ案の画像（線画版・カラー版） |
| `alt/proof/` | マスター確認用の PDF と画像（A案・B案・C ジェミニ案） |
| `alt/tools/alt_art.py` | ゲッティーの絵（`assets/chara2.webp`）からA・B案の絵を作る。A案の線は毎回少しずつ変わる |
| `alt/tools/build_alt.py` | `alt/getty-alt.html` を組み立てる |
| `alt/tools/proof_alt.js` | 確認用の画像を書き出す |

```sh
cd getty-tshirt/alt
python3 tools/build_alt.py
node tools/proof_alt.js
```

## 印刷データを作る前に必要なもの

- ゲッティーの元データ（タイトル文字なし・大きいサイズ）。今のは髪のてっぺんを描き足しています
- ロゴの元データ（大きい画像か .ai / .svg）
- 印刷屋の入稿ルール（刷り方 DTF かシルクか、ファイル形式、刷る大きさ）

## 注意

- モックアップは確認用のイメージで、印刷用のデータではありません
- バスキアは画風（消し線・©・手書き文字）だけを取り入れていて、作品やサインは使っていません
- 「AND ONE」は米国のバスケブランド AND1 と名前が近いので、たくさん売るなら商標を確認しておくと安心です
