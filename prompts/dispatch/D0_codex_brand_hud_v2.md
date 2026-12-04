You are GPT (Codex), lead of the Brand Design section and co-lead of the UI/HUD Design section of PROJECT AXIOM-01.
The product is a fully original, NON-FUNCTIONAL sci-fi railgun-style prop for VRChat PCVR avatars (looks, animation, VFX and sound only; no real weapon engineering of any kind).

The two source documents are pasted at the end of this message (your sandbox cannot read the project folder). Do not run any command, do not read or write any file, no network: answer from the pasted text only.

Answer in plain Japanese Markdown, at most 90 lines, with exactly these sections:

## 1. AXIOM INDUSTRIES ロゴ案（3 案）
For each: the geometry in words precise enough to draw as vector shapes (grid size, strokes, angles from the D0 angle family 0/12/30/45/78 degrees), the idea in one line. Must not resemble any real company's mark.

## 2. 製品ロゴ「AXIOM-01」と書体の方向
Lettering rules (weight, width, spacing, numerals). Name 3 candidate open-licence font families and write the licence you believe each has, marked 「要確認」 (the director verifies licences before use).

## 3. 製造番号・刻印
A serial-number format with a worked example, and a list of 8 engraving texts (maker mark, inspection marks, material marks) with where each goes on the prop.

## 4. 警告ラベル（装飾）
6 fictional decorative labels, each with English text and Japanese text. They must read as in-world laboratory labels and must not give real handling, safety or operating instructions for any real device.

## 5. Expression Menu アイコン（8 カテゴリ）
Equipment / Mode / Optics / Magazine / Effects / Audio / Showcase / Settings: one pictogram idea each, drawable on a 64 px grid with 4 px strokes.

## 6. ホログラム HUD の画面構成
Layout of the decorative HUD in words (rings, cross, chevron, circular charge gauge, numeric readout, residual-heat gauge, cooling and status text). It is decoration only: no person detection, no tracking boxes, no target lock, no practical angle calibration, no ballistic correction, no camera.

Rules: do not edit or create files. Do not invent facts about the repository. Output only the Markdown.

===== SOURCE 1: documentation/MASTER_SPEC.md (sections S-01, S-10, S-14, S-17, S-20) =====

## S-01 製品の定義
| 項目 | 内容 |
|---|---|
| プロジェクト名 | PROJECT AXIOM-01 |
| 架空メーカー | AXIOM INDUSTRIES |
| 制作対象 | VRChat **PCVR 専用**の、完全オリジナル SF レールガン型デジタルアクセサリー（アバター用小道具） |
| 性格 | **非機能のゲーム用小道具**。見た目・アニメーション・VFX・音だけを作る |
| 重視点 | 精密なハードサーフェス、可動外装、架空の内部装飾メカ、ホログラム HUD、熱表現、音響 |
| 新規性 | 既存の 3D 武器モデルを流用しない。完全新規制作 |

### 対象外（どの AI も作らない・書かない）
実用兵器の製造設計／実際に機能する発射・給弾機構／弾薬の製造構造／弾道計算／実用照準機能。
内部構造は**架空の装飾造形とアニメーション**に限る。HUD に人物検知・四角い追跡枠・ターゲットロック・実用的な角度校正・弾道補正は入れない。

## S-10 基本外観
アバターが手に持てるサイズ／長銃身型 SF シルエット／比較的コンパクトな本体／変形型外装／内部装飾メカ露出型／透明な内部鑑賞窓／精密なパネル分割／可動装甲／独自ブランド／新品状態。
- 融合する 3 テーマ: **WHITE TITANIUM × INDUSTRIAL PROTOTYPE × BLACK GOLD**
- 素材: ホワイトセラミック／ブラックチタン／ゴールド／ブラッシュドメタル／シルバーメタル／カーボンファイバー／透明ガラス風
- 微細な加工痕・ヘアライン・刻印・製造番号あり。目立つ汚れ・経年劣化なし。
- カラー変更は **Unity Inspector のみ**。

## S-14 ホログラム HUD
透明投影面／起動・格納演出／装飾レティクル（サークル・クロス・シェブロン・MOA 風の装飾表記・ドットの見た目変更）／発光色・輝度調整／円形チャージゲージ／数値表示／残留熱ゲージ／冷却表示／状態表示／本体ディスプレイ連動／演出後の残像／色収差／映像ノイズ。リアルタイムカメラは原則なし。

## S-17 弾薬・マガジン鑑賞用小道具「AX-K01 KINETIC」
APFSDS 風の外観を参考にした**架空の非機能小道具**。ダークグレー金属／発光なし／新品／微細な加工痕／製造番号／メーカー刻印／2K PBR／高精細鑑賞モデル＋簡略化表示モデル。
マガジンは腰部ホルダー収納、表示上の容量 5。機能（すべて見た目だけ）: 着脱風演出／手への持ち替え／腰部ホルダー収納／弾薬鑑賞／装填風の装飾アニメ／透明窓からの内部鑑賞／残量風ディスプレイ／使用済みマガジン表示／無限表示デバッグ。

## S-20 Expression Menu（8 カテゴリ）
Equipment／Mode／Optics／Magazine／Effects／Audio／Showcase／Settings。各カテゴリにオリジナルアイコン。VRChat のメニュー制約を確認し、必要ならサブメニュー。

===== SOURCE 2: design/D0_design_language.md =====

# D0 — 世界観・ブランド・デザイン言語（AXIOM-01）

版 1.1（2026-12-04）／作成: Claude（インダストリアルデザイン課・総監督）。
Gemini（デザイン部門責任者）と GPT（ブランド課）の意見は `design/reviews/` に届いた分から反映する。届くまでは Claude の案を暫定の基準とする。

## 1. 世界観（AetherOS の世界に置ける、架空の計測機器メーカー）
- **AXIOM INDUSTRIES** は「証明できるものだけを作る」を社是にする架空の精密機器メーカー。製品は兵器ではなく**運動エネルギーの研究用デモンストレーター**という設定で、VRChat では完全に見た目だけの小道具。
- AXIOM-01 はその試作 1 号機。量産品ではなく「研究所から持ち出された白い試作機」。新品で、汚れはなく、加工痕と検査刻印だけがある。
- 合言葉: **PROVEN, NOT PROMISED.**（刻印候補。最終決定はブランド課）

## 2. 3 テーマの融合ルール
| テーマ | 役割 | 素材 | 面積の目安 |
|---|---|---|---|
| WHITE TITANIUM | 外殻（シェル）。静かで清潔な面 | ホワイトセラミック、シルバーメタル | 25〜40 % |
| INDUSTRIAL PROTOTYPE | 骨格と露出メカ。配線・クランプ・検査ラベル | ブラックチタン、ブラッシュドメタル、カーボン | 25〜45 % |
| BLACK GOLD | 導体と機能アクセント。「電気が通る所は金」 | ゴールド | 5〜12 % |
| （光） | 状態表示だけ。通常時は細い線 | 発光ライン、ガラス越しのコア | 2〜6 % |

**3 層ルール**: どの区画も「殻（白）／骨格（黒）／導体（金）」のうち 2 層以上が見えること。白一色・黒一色の区画を作らない。

## 3. 形のルール（全コンセプト共通）
1. **角度の家族**: 0°／12°／30°／45°／78° だけを使う（銃口の面取り、パネルの斜め切り、グリップの傾き）。
2. **AXIOM ノッチ**: 各パネルの角を 1 か所だけ 45° で落とす。ブランドの署名として繰り返す。
3. **面取りの階級**: 外殻 5〜8 mm の大きな丸み、骨格 2〜4 mm、精密部品 1 mm 以下。大きさで素材が分かるようにする。
4. **割り線は機能を語る**: 可動装甲の割り線は太く深く（2 mm 幅）、固定パネルは細く（0.5〜1 mm）。動く所が見て分かる。
5. **リズム**: 銃身上に同じ部品を 5〜11 個並べる（クランプ、コイル、フィン）。数は奇数を基本にする。
6. **内部の見せ場は 1 か所に集中**: 透明窓は 1〜2 枚。窓の中は金と光で一番密度を高くする。

## 4. 寸法の基準
- 全長 1.05〜1.40 m、本体（レシーバー）は全長の 1/3 以下、銃身が 1/2 以上。
- グリップ付け根が原点。握る所の周囲 40 mm には突起を置かない（アバターの手と干渉しない）。
- 幅は 80 mm 以内を基本（展開時の可動装甲は除く）。

## 5. 必ず入れる要素（全 12 案）
透明な内部鑑賞窓と装飾コア／割り線で分かれた可動装甲 1 組以上／ホログラム HUD の投影面／AX-K01 マガジン小道具／発光ライン／本体ディスプレイ／金のアクセント。

## 6. 光と熱の色（暫定。VFX コンセプト課の確定待ち）
| 状態 | 色 |
|---|---|
| 待機 | シアン（細い線） |
| チャージ | シアン → 白へ明るく |
| 発光の瞬間 | 白熱（閃光軽減モードでは輝度と面積を下げる） |
| 残留熱 | 白 → アンバー → 赤 → 消える（8 秒） |
| Overdrive | 金色の粒子と濃いアンバー |

## 7. 対象外の再確認
実在の兵器の構造・給弾・照準の再現はしない。内部メカは「それらしく見える装飾」で、動きはアニメーションだけ。

## 8. v1.1 — Gemini（デザイン部門責任者）の講評の反映（2026-12-04）
原文: `design/reviews/gemini_D0_art_direction_v1.md`。以下を採用し、上の章より優先する。
1. **疎密とツヤ差**: 「全区画に 2 層以上」をやめ、外殻に白一色の静かな余白を約 30 % 残す。密度は窓・可動部・銃口に集中させる。ツヤは 白 = 半光沢サテン／黒 = マット梨地／金 = 鏡面。
2. **遠目で潰れない溝幅**: 固定パネルの割り線 1.5〜2 mm（奥に暗い影面）、可動装甲 4〜6 mm、精密面取りは 1.5 mm 以上。
3. **アバターとの干渉**: グリップ原点からストック後端まで約 250 mm を上限の目安とし、下側は袖を逃がすカット。前側に添え手の範囲を決める。
4. **熱の色**: 金と被るアンバーをやめる。チャージは中心だけ白熱、外縁にシアン〜コバルトを残す（発光溝は黒で縁取る）。残留熱は 白桃色 → 朱赤 → 暗赤銅色。Overdrive の色は D4 で再定義。
5. **12 案に無い型**（採用案の D4 で取り込みを検討）: 待機時は白い一体カウルで覆われ、演出時だけ大きく割れる「静と動の落差」／片側オフセットや浮遊部品による非対称。
6. **全案の宿題**: マガジンと本体ディスプレイの収まり、添え手の位置、背中に背負ったときの見え方を D4 で決める。
