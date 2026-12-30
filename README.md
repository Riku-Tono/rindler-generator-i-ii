# Generator I & II · Boosts and local dilations on a Rindler horizon

**Riku Tono** · Preprints · v1.0.2

[日本語](README.ja.md) · [Reproduction ZIP](https://github.com/Riku-Tono/rindler-generator-i-ii/releases/download/v1.0.2/rindler-generator-i-ii-v1.0.2.zip) · [Build instructions](REPRODUCE.md) · [Overview of III](https://github.com/Riku-Tono/rindler-generator-iii)

Can a single transformation double a displacement on one part of a horizon and halve it on another? Generator I explains what a common boost can do. Generator II constructs a transformation that gives the two regions different scale factors in the free scalar field.

## The Generator trilogy

| Paper | English | 日本語 |
| --- | --- | --- |
| **Generator I** · The common boost and null translations on a Rindler horizon | [PDF · 8 pages](paper/Generator-I.pdf) · [Source](src/Generator-I.md) | [PDF · 8頁](paper/Generator-I-ja.pdf) · [原稿](src/Generator-I-ja.md) |
| **Generator II** · Local dilations of the free scalar field | [PDF · 7 pages](paper/Generator-II.pdf) · [Source](src/Generator-II.md) | [PDF · 7頁](paper/Generator-II-ja.pdf) · [原稿](src/Generator-II-ja.md) |
| **Generator III** · Geometric Modular Action on Cut Families from a Single Dilation Factor | [PDF · 10 pages](https://github.com/Riku-Tono/rindler-generator-iii/blob/main/paper/Generator-III.pdf) · [Source](https://github.com/Riku-Tono/rindler-generator-iii/blob/main/Generator-III.tex) | [PDF · 16頁](https://github.com/Riku-Tono/rindler-generator-iii/blob/main/paper/Generator-III-ja.pdf) · [原稿](https://github.com/Riku-Tono/rindler-generator-iii/blob/main/Generator-III-ja.md) |

**Zenodo (all versions)** · I & II [10.5281/zenodo.25808048](https://doi.org/10.5281/zenodo.25808048) · III [10.5281/zenodo.25808046](https://doi.org/10.5281/zenodo.25808046)

**Licenses** · Papers and original figures [CC BY 4.0](LICENSES/CC-BY-4.0.txt) · Original code [MIT](LICENSES/MIT.txt) · [File coverage and third-party notices](LICENSE.md)

For offline reading, extract the ZIP and open [Generator I](paper/Generator-I.html) or [Generator II](paper/Generator-II.html) in a browser. Keep the four HTML files together to switch papers and languages.

## From a common boost to local dilations

**Generator I, §§3–6.** A single half-sided modular inclusion gives a positive translation generator and boost covariance. To relate translations at different cuts, the paper assumes geometric modular action (GM) for the family. It derives strong commutativity and additivity, then obtains the following relations on a common core.

$$
[K_0,G_f]=-iG_f,\qquad [G_f,G_g]=0,\qquad K_A=K_0-G_A.
$$

**Generator II, §§1–4.** For the free real scalar field, a transverse profile $h$ controls the dilation at each position. The paper develops the one-particle construction of Morinelli, Tanimoto and Wegener, specifies the operator domains and recovers the common boost for the constant profile.

$$
D(\mathbf 1)=K_0,\qquad [D(h),G_f]=-iG_{hf}.
$$

In the example in §1, the dashed curve shows the initial displacement. The solid curve shows the result after the left peak doubles and the right peak halves.

![Two disjoint profiles of height one become profiles of height two and one half.](src/local-dilation-example.svg)

Extending this construction to general interacting theories remains open. [Generator III](https://github.com/Riku-Tono/rindler-generator-iii) returns to the geometric assumption in Generator I and gives an equivalent midpoint criterion.

## Reproduce both papers

From the top-level folder of the extracted ZIP, run

```sh
python verify.py
python reproduce.py --check
python reproduce.py
```

The first command verifies the files and checks selected examples. The next two check the build environment and regenerate the four editions in `dist/`. See [REPRODUCE.md](REPRODUCE.md) for prerequisites and comparison with the published files.
