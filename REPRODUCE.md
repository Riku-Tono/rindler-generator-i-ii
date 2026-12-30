# Reproducing Generator I & II / 再現手順

**Riku Tono** · v1.0.2

## 1. Get the preprints / 配布版を確認する

Download the [paired ZIP](https://github.com/Riku-Tono/rindler-generator-i-ii/releases/download/v1.0.2/rindler-generator-i-ii-v1.0.2.zip) and [SHA-256 file](https://github.com/Riku-Tono/rindler-generator-i-ii/releases/download/v1.0.2/rindler-generator-i-ii-v1.0.2.zip.sha256). Compare the digest before extracting. The two papers share a renderer. Each has English and Japanese Markdown in `src/` and corresponding PDF and standalone HTML in `paper/`. The Japanese editions have the suffix `-ja`.

再現用 ZIP と検証用の SHA-256 ファイルをダウンロードし、展開前にハッシュ値を照合する。発行版を読むだけなら、展開後に `paper/` の PDF または HTML を開く。各 HTML は数式と図を内蔵している。論文と言語を切り替えるには 4 本を同じフォルダーに置く。

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\rindler-generator-i-ii-v1.0.2.zip
```

In the extracted directory containing `verify.py`, run the following command with Python 3.10 or later. No extra Python packages are needed for this first check.

展開後、`verify.py` のあるディレクトリで次を実行する。この検証は Python 3.10 以上の標準ライブラリだけで動く。

```sh
python verify.py
```

The script checks the file hashes, local links, bylines and agreement of formulas and headings across languages. It samples the one-particle transformations in Generator II to check conjugation, the commutator and the group law. The commutator uses a central difference with step $10^{-5}$. The absolute tolerance is $10^{-8}$. These finite checks do not establish operator identities or domain statements.

ファイルごとのハッシュ、相対リンク、著者表記、日英の数式と見出し階層の対応を検証する。Generator II の一粒子表示からいくつかの値を選び、共役関係、交換関係、群則を確認する。交換関係の微分には刻み幅 $10^{-5}$ の中心差分を用い、絶対誤差の許容値を $10^{-8}$ とする。数値例で検証できる範囲には、作用素の定義域や等式の証明は含まれない。

## 2. Build / 再生成する

| Output / 出力 | Requirements / 必要なもの |
| --- | --- |
| HTML | Python 3.10+, Node.js |
| HTML + PDF | Python 3.10+, Node.js, PyMuPDF, Chrome / Chromium / Edge, Japanese fonts |

The ZIP includes [KaTeX 0.16.22](build/katex/LICENSE), its WOFF2 fonts and [Marked 17.0.5](build/marked/LICENSE.md). The Markdown, CSS and SVG figure are local. No npm install or network fetch is needed for the build. Use the following installation command once if PyMuPDF is missing.

数式組版の KaTeX、フォント、Markdown パーサーの Marked は同梱している。組版時に npm のインストールや外部ファイルの取得は不要。PDF を作る場合は、日本語フォントを用意し、PyMuPDF が未導入なら最初に次を実行する。

```sh
python -m pip install PyMuPDF
```

```sh
python reproduce.py --check
python reproduce.py
python verify.py --compare
```

Use `python3` or `py -3` where appropriate. Set `NODE` and `CHROME` to executable paths if automatic detection fails. For HTML alone, run `python reproduce.py --target html`. All rebuilt files go to `dist/`. Each print job uses a temporary browser profile. The builder writes the author property and PDF bookmarks from the manuscript.

環境に応じて `python3` や `py -3` も使用できる。自動検出できない場合は環境変数 `NODE` と `CHROME` に実行ファイルのパスを設定する。HTML だけなら `python reproduce.py --target html` を実行する。出力先は `dist/`。印刷には一時プロファイルを使い、著者情報としおりを原稿から PDF に設定する。

## 3. Compare / 配布版と照合する

`python verify.py --compare` compares HTML bytes, the visible bylines, PDF authors, bookmark counts and the rendered pages at 144 dpi. Each edition of Generator I has 8 pages and each edition of Generator II has 7. PDF creation times can vary. Fonts and renderer versions can change page layout. The reference build used Windows, Python 3.13, Node.js 24.24.0, Chrome 159 and PyMuPDF 2.2. The layout prefers Cambria, Arial, Noto Sans JP and Yu Mincho.

比較では HTML のバイト列、PDF の表題下と文書情報の著者名、しおり数、各ページの 144 dpi での表示を確認する。Generator I は日英各 8 頁、Generator II は日英各 7 頁。PDF の作成時刻は再生成ごとに変わる。フォントやブラウザーの版が異なる環境では同じ原稿でも組版結果に差が生じうる。

## 4. Licenses / ライセンス

[LICENSE.md](LICENSE.md) lists the terms for each type of file. The ZIP includes the full texts of [CC BY 4.0](LICENSES/CC-BY-4.0.txt) for the papers and [MIT](LICENSES/MIT.txt) for the original code. Running `python verify.py` also checks the integrity of these three files.

ZIP には、論文に適用する CC BY 4.0 と著者作成のコードに適用する MIT の全文、および適用範囲を示す `LICENSE.md` を同梱しています。`python verify.py` でこの 3 ファイルも検証できます。
