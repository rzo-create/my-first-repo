# ゲッティー Tシャツ デザイン

すぱげってぃー AND ONE のマスコット「ゲッティー」を使ったストリート系Tシャツのデザイン案です。
今の版は「グラフィティ・ポップ版」（黒ボディ・白ボディ、表と背中）。

公開ページ（本人のみ閲覧可）: https://claude.ai/artifact/HKGk13QX8wR1ys9Fx6VaHj

## 今のデザイン

**表**
- 右胸（着る人から見て）: ゲッティーのシルエット（黒ボディは白、白ボディは黒）＋黄色いスプレーのにじみ
- 左胸: お店のロゴ（AND ONE とボール）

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

## 印刷データを作る前に必要なもの

- ゲッティーの元データ（タイトル文字なし・大きいサイズ）。今のは髪のてっぺんを描き足しています
- ロゴの元データ（大きい画像か .ai / .svg）
- 印刷屋の入稿ルール（刷り方 DTF かシルクか、ファイル形式、刷る大きさ）

## 注意

- モックアップは確認用のイメージで、印刷用のデータではありません
- バスキアは画風（消し線・©・手書き文字）だけを取り入れていて、作品やサインは使っていません
- 「AND ONE」は米国のバスケブランド AND1 と名前が近いので、たくさん売るなら商標を確認しておくと安心です
