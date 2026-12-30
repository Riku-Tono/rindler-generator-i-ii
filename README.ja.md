# Generator I・II　リンドラー地平面上のブーストと局所ダイレーション

**Riku Tono** · プレプリント · v1.0.2

[English](README.md) · [再現用 ZIP](https://github.com/Riku-Tono/rindler-generator-i-ii/releases/download/v1.0.2/rindler-generator-i-ii-v1.0.2.zip) · [再現手順](REPRODUCE.md) · [III の概要](https://github.com/Riku-Tono/rindler-generator-iii/blob/main/README.ja.md)

地平面上の二つの領域で、一方の変位を 2 倍にし、もう一方を半分にする。これを一度の変換で実現できるだろうか。Generator I では共通ブーストで可能な操作を調べ、Generator II では自由スカラー場で領域ごとに倍率を変える変換を構成する。

## Generator 三部作

| 論文 | 日本語 | English |
| --- | --- | --- |
| **Generator I**　リンドラー地平面上の共通ブーストとヌル並進 | [PDF · 8頁](paper/Generator-I-ja.pdf) · [原稿](src/Generator-I-ja.md) | [PDF · 8 pages](paper/Generator-I.pdf) · [Source](src/Generator-I.md) |
| **Generator II**　自由スカラー場の局所ダイレーション | [PDF · 7頁](paper/Generator-II-ja.pdf) · [原稿](src/Generator-II-ja.md) | [PDF · 7 pages](paper/Generator-II.pdf) · [Source](src/Generator-II.md) |
| **Generator III**　中点条件からの幾何学的モジュラー作用の復元 | [PDF · 16頁](https://github.com/Riku-Tono/rindler-generator-iii/blob/main/paper/Generator-III-ja.pdf) · [原稿](https://github.com/Riku-Tono/rindler-generator-iii/blob/main/Generator-III-ja.md) | [PDF · 10 pages](https://github.com/Riku-Tono/rindler-generator-iii/blob/main/paper/Generator-III.pdf) · [Source](https://github.com/Riku-Tono/rindler-generator-iii/blob/main/Generator-III.tex) |

**Zenodo（全バージョン）** · I・II [10.5281/zenodo.25808048](https://doi.org/10.5281/zenodo.25808048) · III [10.5281/zenodo.25808046](https://doi.org/10.5281/zenodo.25808046)

**ライセンス** · 論文・原稿・著者作成の図 [CC BY 4.0](LICENSES/CC-BY-4.0.txt) · 著者作成のコード [MIT](LICENSES/MIT.txt) · [適用範囲と第三者の権利表示](LICENSE.md)

オフラインで読むには、ZIP を展開し、[Generator I](paper/Generator-I-ja.html) または [Generator II](paper/Generator-II-ja.html) をブラウザーで開く。HTML 4 ファイルを同じフォルダーに置くと、論文と言語を切り替えられる。

## 共通ブーストから局所ダイレーションへ

**Generator I 第3〜6節**　一つの半側モジュラー包含から、正の並進生成子とブースト共変性が得られる。異なる切断での並進を関係づけるため、切断の族に対して幾何学的モジュラー作用（GM）を仮定する。そこから並進の強可換性と加法性を導き、共通コア上で次の関係を得る。

$$
[K_0,G_f]=-iG_f,\qquad [G_f,G_g]=0,\qquad K_A=K_0-G_A.
$$

**Generator II 第1〜4節**　自由実スカラー場では、横位置ごとの倍率を関数 $h$ で指定できる。Morinelli・Tanimoto・Wegener の一粒子ユニタリの構成をもとに、生成子の定義域を明示する。定数関数 $h=\mathbf 1$ を選ぶと共通ブーストが戻る。

$$
D(\mathbf 1)=K_0,\qquad [D(h),G_f]=-iG_{hf}.
$$

第1節の例では、破線が変換前の変位、実線が変換後の変位を表す。左の山は高さが 2 倍になり、右の山は半分になる。

![高さ1の二つの山が、左では高さ2、右では高さ0.5に変わる。](src/local-dilation-example.svg)

この構成を一般の相互作用系に拡張できるかは未解決である。続編の [Generator III](https://github.com/Riku-Tono/rindler-generator-iii/blob/main/README.ja.md) は、Generator I で仮定した幾何学的モジュラー作用に立ち戻り、それと同値な中点条件を示す。

## 両論文の再現

ZIP の展開先で、次のコマンドを順に実行する。

```sh
python verify.py
python reproduce.py --check
python reproduce.py
```

最初のコマンドでファイルの整合性と数値例を検証する。続いて組版環境を確認し、両論文の日英版を `dist/` に再生成する。必要なツールと配布版との比較方法は [再現手順](REPRODUCE.md) を参照。
