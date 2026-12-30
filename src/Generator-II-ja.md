# 自由スカラー場の局所ダイレーション

<p class="author">Riku Tono</p>

リンドラー地平面の母線を、場所ごとに違う倍率で伸ばせるか。[Generator I](Generator-I-ja.md) の共通ブーストは、どの母線も同じ倍率で伸ばす。自由スカラー場では、同じヒルベルト空間の上に、横位置 $y$ ごとに倍率を変える自己共役生成子 $D(h)$ がある。

## 1. 主結果と二つの領域の例

時空次元 $d\ge3$、質量 $m\ge0$ の自由実スカラー場の真空表現を考える。$u=x^0+x^1$、$x^-=x^0-x^1=0$、$y\in\mathbb R^n$、$n=d-2$ とする。$\mathcal A_A$ は $u>A(y)$ の因果的完備化の環、$K_0=-(2\pi)^{-1}\log\Delta_0$ は切断 $A=0$ の全モジュラー生成子である。全編を通じて

$$
\mathscr F=C_c^\infty(\mathbb R^n;\mathbb R)\oplus\mathbb R\mathbf1,
\qquad A,f,g,h,\ell\in\mathscr F .
$$

**定理。** 真空を保つ強連続な一径数ユニタリ群 $V_h(t)=e^{itD(h)}$、$U_f(s)=e^{isG_f}$ が存在し、任意の $s,t\in\mathbb R$ で

$$
\begin{aligned}
 V_h(t)\mathcal A_A V_h(t)^*&=\mathcal A_{e^{th}A},\\
 V_h(t)U_f(s)V_h(t)^*&=U_{e^{th}f}(s),\\
 D(\mathbf1)&=K_0,\qquad G_{\mathbf1}=P_+ .
\end{aligned} \tag{1}
$$

両生成子は §3 の共通不変コア上で本質的に自己共役である。そこで $[D(h),G_f]=-iG_{hf}$ が成り立つ。非定数の $h$ では $D(h)$ は Generator I のリー環の外にある。

### 同じ並進が二通りの倍率を受ける

離れた二つの開球に台を持つ非零の波形 $f_L,f_R$ を選ぶ。互いに台が交わらず、対応する波形の台上で $1$ となる滑らかなカットオフを $\chi_L,\chi_R$ とする。$h=(\log 2)(\chi_L-\chi_R)$ なら

$$
 V_h(1) U_{f_L+f_R}(s) V_h(1)^*
 = U_{2f_L+\frac12 f_R}(s).
$$

左の波形の台では変位が倍になり、右の波形の台では半分になる。両カットオフの外では変位を変えない。共通ブースト一つでこの三つの倍率を同時に指定することはできない。

![局所倍率の例。高さ1の二つの波形が、左では2、右では0.5になる。](local-dilation-example.svg)

**出発点。** 一粒子ユニタリは [Morinelli–Tanimoto–Wegener（MTW）式 (15)–(16)](https://arxiv.org/pdf/2107.00039#page=16) による。以下はその既知の構成を Generator I の符号で展開し、生成子の定義域とエネルギー積分の意味を明示する技術ノートである。

<!-- page -->

## 2. 一粒子空間での構成

### 2.1 ヌル運動量と測度

計量を $(-,+,\ldots,+)$、正エネルギーを $\omega=\sqrt{(p^1)^2+|p_\perp|^2+m^2}$ とする。ヌル面で平面波の位相は $-iku+ip_\perp\cdot y$ となる。ヌル運動量と正の測度は次の関係を満たす。

$$
 k=\frac{\omega-p^1}{2},\qquad
 \frac{dk}{dp^1}=-\frac{k}{\omega},\qquad
 \frac{|dp^1|}{2\omega}=\frac{dk}{2k}.
$$

$m=0$ では $p_\perp=0$ の繊維を除く。$n\ge1$ のためこれは零集合である。密度を波動関数に吸収し、横運動量をユニタリ・フーリエ変換すると $\mathcal H_1=L^2(\mathbb R_+\times\mathbb R^n,dk\,dy)$ となる。$\mathbb R_+=(0,\infty)$ とする。運動量単位を固定し、次のユニタリ変換を使う。

$$
 \theta=-\log k,\qquad
 (J\psi)(\theta,y)=e^{-\theta/2}\psi(e^{-\theta},y),\qquad
 J\mathcal H_1=L^2(d\theta\,dy).
$$

[MTW §3.2](https://arxiv.org/pdf/2107.00039#page=11) の座標は $x^+_{\rm MTW}=u/\sqrt2$ である。従って $p_-^{\rm MTW}=\sqrt2\,k$、$f_{\rm MTW}=f/\sqrt2$ となり、位相 $fk$ は変わらない。対数倍率 $h$ も同じである。

### 2.2 位相とシフト

$\theta$ 表示で一粒子ユニタリを

$$
 (T_f\xi)(\theta,y)=e^{if(y)e^{-\theta}}\xi(\theta,y),\qquad
 (S_h\xi)(\theta,y)=\xi(\theta-h(y),y) \tag{2}
$$

と置く。前者は絶対値 $1$ の乗算、後者は各 $y$ での平行移動であり、逆はラベルの符号を反転して得る。$s\mapsto T_{sf}$ と $t\mapsto S_{th}$ の強連続性は、各繊維の強連続性と、差のノルムの二乗を $4\|\xi(\cdot,y)\|_2^2$ で抑える優収束定理から従う。$S_{th}$ で共役すると $e^{-\theta}$ が $e^{-(\theta-th)}$ に変わるので

$$
 S_{th}T_{sf}S_{th}^*=T_{s e^{th}f}. \tag{3}
$$

### 2.3 Stone 生成子の最大定義域

$T_{sf}=e^{isp_f}$、$S_{th}=e^{itd_h}$ と書く。$\theta$ のフーリエ変換 $\mathcal F_\theta$ の核は $e^{-iq\theta}/\sqrt{2\pi}$ とする。$M_b$ を関数 $b$ の乗算作用素とすれば

$$
 p_f=M_{fe^{-\theta}},\qquad
 d_h=\mathcal F_\theta^{-1}M_{-qh}\mathcal F_\theta .
$$

各乗算の定義域は積が $L^2$ に入るベクトル全体であり、両者は自己共役である。滑らかなコンパクト台波束上では $d_h=ih\partial_\theta$ となる。$h=0$ の繊維に微分可能性を課す必要はない。

**測度による見かけの違い。** $dk\,dy$ 表示では $(J^{-1}S_{th}J\psi)(k,y)=e^{th(y)/2}\psi(e^{th(y)}k,y)$ となる。係数の二乗 $e^{th}$ が変数変換のヤコビアンを相殺する。これを $t=0$ で微分すると、§5 で再び現れる $-ih(k\partial_k+\tfrac12)$ が得られる。

<!-- page -->

## 3. 第二量子化と交換関係

### 3.1 真空と有限粒子コア

対称 Fock 空間 $\mathcal H=\Gamma_+(\mathcal H_1)$ に移る。$\Gamma_+(W)$ は $N$ 粒子部門で $W^{\otimes N}$ として作用し、真空 $\Omega$ を固定する。有限粒子ベクトル上での強連続性はテンソル積から従い、ユニタリ性と稠密性により全空間に延びる。従って

$$
\begin{aligned}
 U_f(s)&=\Gamma_+(T_{sf}), &G_f&=d\Gamma(p_f),\\
 V_h(t)&=\Gamma_+(S_{th}), &D(h)&=d\Gamma(d_h).
\end{aligned}
$$

ここで $d\Gamma(b)$ は、各部門での粒子ごとの $b$ の和を自己共役に実現した直和である。定義域には各部門の定義域に属し、作用後のノルムの二乗和が有限なベクトルを取る。両生成子は真空を消す。次を共通領域とする。

$$
 \mathcal D_0=\mathbb C\Omega\ \oplus\
 \bigoplus_{N\ge1}^{\rm alg}
 C_{c,\rm sym}^\infty\big((\mathbb R_\theta\times\mathbb R^n)^N\big).
$$

これは稠密である。(2) の位相乗算とシフトは滑らかさと台のコンパクト性を保ち、生成子の作用も同じ性質を持つ。したがって $\mathcal D_0$ は各群と生成子で不変である。

**なぜコアになるか。** $B$ をいずれかの自己共役生成子とする。$B|_{\mathcal D_0}$ の欠損空間のベクトル $\eta$ に対し $\langle\eta,e^{itB}\psi\rangle$ を微分すると、$\psi\in\mathcal D_0$ では不変性により導関数が元の関数の $\pm1$ 倍になる。全実軸で有界な解は零だけである。$t=0$ と稠密性から $\eta=0$ となり、両欠損空間が消える。

### 3.2 符号と強可換性

一粒子コア上で積を微分すると $[ih\partial_\theta,fe^{-\theta}]=-ihfe^{-\theta}$ となる。異なる粒子に作用する項は可換なので、粒子ごとの和を取れば

$$
 \boxed{[D(h),G_f]=-iG_{hf},\quad
 [D(h),D(\ell)]=[G_f,G_g]=0.} \tag{4}
$$

同種の生成子はさらに強可換である。それぞれのユニタリ群が (2) で厳密に可換だからである。混合の共役関係 (1) は (3) と $\Gamma_+(W_1W_2)=\Gamma_+(W_1)\Gamma_+(W_2)$ による。余分な位相は生じず、この表現の (4) に中心項はない。

$G_f\ge0$ と $f\ge0$ は同値である。必要性は負の領域に置いた一粒子波束で分かる。$h\ne0$ なら $-qh$ は両符号に非有界で、$D(h)$ は半有界ではない。

<!-- page -->

## 4. 切断の環をどう運ぶか

### 4.1 一粒子部分空間から局所環へ

$N_A=\{x^-=0,\ u>A(y)\}$ とし、$H(N_A)$ を自由場の閉実一粒子部分空間とする。$N_A''$ は時空での因果的完備化を表す。[MTW 命題 3.10](https://arxiv.org/pdf/2107.00039#page=16) は (2) の幾何学的作用を与え、[同定理 3.12](https://arxiv.org/pdf/2107.00039#page=18) は連続切断について次の最後の等式を与える。

$$
 T_f S_h H(N_A)=H(N_{f+e^h A}),\qquad H(N_A)=H(N_A'').
$$

$R(H)$ を $H$ の Weyl 作用素が生成するフォン・ノイマン環とする。$\Gamma_+(W)R(H)\Gamma_+(W)^*=R(WH)$ と $\mathcal A_A=R(H(N_A''))$ を合わせると

$$
 \mathcal U(h,f)\mathcal A_A\mathcal U(h,f)^*=\mathcal A_{f+e^h A},
 \qquad \mathcal U(h,f)=\Gamma_+(T_fS_h). \tag{5}
$$

これが (1) の切断輸送を証明する。$A=0$ では $V_h(t)$ はくさび環と真空を保つ。ここでいう「局所」は横位置によって倍率を変えるという意味である。実装ユニタリがそのくさび環に属することや、時空の任意の二重錐を幾何学的に運ぶことは含めない。

場のスメアでも変換を確かめられる。$g(u,y)=(e^{h(y)}u+f(y),y)$、実試験関数 $F$ に対し、§5 の電流 $j(F)$ が真空から作る一粒子波束は $\xi_F=i\sqrt{k/(4\pi)}\int e^{iku}F(u,y)\,du$ である。$u$ の変数変換により $J^{-1}T_fS_hJ\,\xi_F=\xi_{F\circ g^{-1}}$ となり、試験関数の台が $g$ で運ばれることが分かる。

### 4.2 共通ブーストを回収する

定数 $h=\mathbf1$ のシフトは通常のブーストである。[MTW 式 (12)](https://arxiv.org/pdf/2107.00039#page=13) と Bisognano–Wichmann 性質により $V_{\mathbf1}(t)=\Delta_0^{-it/(2\pi)}$ となる。従って $D(\mathbf1)=K_0$ である。$T_{s\mathbf1}$ は $u$ の剛体並進を実装するため $G_{\mathbf1}=P_+$ となる。

(5) と真空不変性から $\Delta_A^{it}=U_A(1)\Delta_0^{it}U_A(1)^*$ である。$r>0$、$M_A(r)=\Delta_A^{-i\log r/(2\pi)}$ と置けば (3) より

$$
\begin{aligned}
 M_A(r)&=U_A(1-r)V_{\mathbf1}(\log r),\\
 M_{A+f}(r)M_A(r)^*&=U_f(1-r),\\
 M_A(r)\mathcal A_B M_A(r)^*&=\mathcal A_{A+r(B-A)} .
\end{aligned} \tag{6}
$$

第1式を $\log r=0$ で微分する。$U_A(1)$ は $\mathcal D_0$ を保つので、$K_A=U_A(1)K_0U_A(1)^*$ にも同じコアを使える。これで

$$
 K_A=\overline{(K_0-G_A)|_{\mathcal D_0}}
$$

を得る。[MTW 定理 4.3 の式 (19)](https://arxiv.org/pdf/2107.00039#page=20) とも符号が一致する。$f\ge0$ が一部で消える場合も (6) は有効である。厳密な大小関係を仮定する同論文の系 4.4 をこの場合へそのまま適用する必要はない。

<!-- page -->

## 5. ストレステンソルの二つのモーメント

### 5.1 積分の意味を先に固定する

$dk\,dy$ 表示に戻る。$\mathcal D_0$ の各波束は各粒子の変数で $k=0$ から離れたコンパクト台を持つ。$\Phi,\Psi\in\mathcal D_0$ に対して、まずバルクの真空正規順序積の行列要素を取り、$x^-=0$ に制限してから積分する。$a=0,1$、$w\in\mathscr F$ とし、

$$
 Q_a(w;\Phi,\Psi)=\int d^ny\,w(y)\int_{\mathbb R}du\,u^a
 \langle\Phi,T_{uu}(u,0,y)\Psi\rangle .
$$

正準項は $T_{uu}={:}j^2{:}$、$j=\partial_u\phi$ である。$[a(k,y),a^\dagger(q,z)]=\delta(k-q)\delta^{(n)}(y-z)$ の規約で

$$
 j(u,y)=i\int_0^\infty\sqrt{\frac{k}{4\pi}}\,
 \big[a^\dagger(k,y)e^{iku}-a(k,y)e^{-iku}\big]\,dk .
$$

これは分布の記法である。微分前の $\phi$ には $1/\sqrt{k}$ が現れ、一般のヌル面試験関数では原点付近に対数発散が生じる。上のコアで行列要素を取れば、横位置を一致させる操作は滑らかな波束の対角制限となる。運動量方向の部分積分により $u$ について急減少し、横方向の台もコンパクトである。

### 5.2 デルタ関数の微分と係数 $1/2$

混合項 $a^\dagger(k,y)a(q,y)$ の係数は $\sqrt{kq}\,e^{i(k-q)u}/(2\pi)$ である。全直線積分で得る核は順に

$$
 \sqrt{kq}\,\delta(k-q),\qquad -i\sqrt{kq}\,\delta'(k-q).
$$

$\int\delta'(k-q)F(q)\,dq=F'(k)$ なので、第1モーメントでは $\sqrt q$ の微分も寄与する。得られる一粒子作用は $kf$ と $-ih(k\partial_k+\tfrac12)$ であり、後者は $J$ で $ih\partial_\theta$ に移る。対生成・対消滅項は $k+q=0$ に台を持つため消える。改善項 $-\zeta\partial_u^2{:}\phi^2{:}$ も二度の部分積分で寄与しない。従って

$$
 \boxed{Q_0(f;\Phi,\Psi)=\langle\Phi,G_f\Psi\rangle,\quad
 Q_1(h;\Phi,\Psi)=\langle\Phi,D(h)\Psi\rangle.} \tag{7}
$$

切断を $A$ に移すと、第1モーメントの原点も $A(y)$ に移る。実際に (7) の差を取れば、§4 の全モジュラー生成子と同じ行列要素が得られる。

$$
 \langle\Phi,K_A\Psi\rangle
 =\int d^ny\int_{\mathbb R}du\,\big(u-A(y)\big)
 \langle\Phi,T_{uu}(u,0,y)\Psi\rangle .
$$

**等式の範囲。** 形式を表すコア上の作用素の閉包は §3 の生成子である。半直線積分や局所カットオフの強収束は含まない。例えば正準項を非零の滑らかなコンパクト台関数 $\chi(u)w(y)$ で切ると、真空からの二粒子核に $\sqrt{kq}\,\widehat\chi(k+q)w(y)\delta^{(n)}(y-z)$ が現れる。$n\ge1$ でこれは二乗可積分でない。全直線の重み $1,u$ ではこの対生成項がコア上で消えることが決定的である。

<!-- page -->

## 6. 拡張したリー環とその範囲

### 6.1 群則と指数化

$\mathscr F$ は積および $h\mapsto e^h$ で閉じる。各関数がコンパクト集合の外で定数だからである。(3) から $\mathcal U(h,f)$ は次の群のユニタリ表現である。

$$
 (h,f)(\ell,g)=(h+\ell,\, f+e^h g),\qquad
 (h,f)^{-1}=(-h,-e^{-h}f).
$$

各成分の一様ノルムについて群演算は連続で、表現は強連続である。後者は §2 の繊維ごとの優収束を収束列に適用すればよい。反自己共役生成子 $iD(h)+iG_f$ の記法で実リー括弧は

$$
 [(h,f),(\ell,g)]=(0,hg-\ell f).
$$

指数曲線は $\mathcal U(th,b_t)$、$b_t=f\int_0^t e^{rh}\,dr$ である。$h=0$ の点では $b_t=tf$ となる。群則と $\mathcal D_0$ 上の微分から、その Stone 生成子は $(D(h)+G_f)|_{\mathcal D_0}$ の閉包である。コア性には §3 と同じ不変性の議論が使える。

### 6.2 元のリー環との境界

一粒子上で $k>0$ なので $G_f=0$ は $f=0$ を意味する。さらに $D(h)+G_f=0$ なら $G_{\mathbf1}$ との交換子から $G_h=0$、従って $h=f=0$ となる。これで係数を $\mathscr F$ に取るアフィン・カレントリー環 $\mathscr F\otimes\mathfrak{aff}(1)$ が忠実に実現される。

仮に $D(h)=\alpha K_0+G_f$ なら同じ交換子から $G_h=\alpha G_{\mathbf1}$、従って $h=\alpha\mathbf1$ である。Generator I の限界は、自由場で生成子を追加することで初めて越えられる。

### 6.3 可測な倍率と相互作用系

ほとんど至る所有限な実可測 $h$ にも (2) のシフトと Stone 生成子は存在する。ただし、例えば $h(y)=|y|^{-n}$（原点で $0$）では、一般の滑らかな波束に対して $h\partial_\theta\xi$ が二乗可積分とは限らない。(4) の共通コアや (5) の連続切断の結論は自動ではない。

自由場で使ったのは、横位置ごとの一粒子分解、真空を保つ第二量子化、ヌル面部分空間と因果的完備化の同定である。一般の相互作用系で Generator I の交換関係だけを知っていても、局所倍率を実装するユニタリや (7) の定義域は得られない。一般の相互作用系への拡張は本稿では未解決である。

<!-- page -->

## 付録　横方向を領域ごとに分ける

滑らかなカットオフの代わりに可測集合 $E\subset\mathbb R^n$ の指示関数を使うと、局所ダイレーションに別の意味を与えられる。$E$ と補集合の両方が正測度を持つとする。[MTW 式 (17)](https://arxiv.org/pdf/2107.00039#page=17) の半直線の閉実部分空間を $H_+$ とし、横方向の直積分を $E$ に制限する。

$$
 \mathcal H_{1,E}=L^2(\mathbb R_\theta\times E),\quad
 H_E=\int_E^{\oplus_{\mathbb R}} H_+\,dy,\quad
 \mathcal M_E=R(H_E)\ \text{on }\mathcal F_E=\Gamma_+(\mathcal H_{1,E}).
$$

$H_+$ の標準性は直積分に引き継がれる。Fock 空間の指数則と Weyl 関係により $\mathcal H=\mathcal F_E\otimes\mathcal F_{E^c}$、$\Omega=\Omega_E\otimes\Omega_{E^c}$、$\mathcal A_0=\mathcal M_E\,\bar\otimes\,\mathcal M_{E^c}$ となる。各因子のモジュラー作用は対応する繊維の一様ブーストである。従って

$$
 D(\mathbf1_E)=\left(-\frac{1}{2\pi}\log\Delta_{\mathcal M_E,\Omega_E}\right)\otimes I,
 \qquad V_{\mathbf1}(t)=V_{\mathbf1_E}(t)V_{\mathbf1_{E^c}}(t).
$$

モジュラー作用素はまず $\mathcal F_E$ 上で定める。全空間で $\mathcal M_E\otimes I$ に真空を作用させても補集合因子に粒子を作れず、巡回性はない。また、正測度でも内部が空の $E$ には非零の滑らかな関数を台ごと収められない。このため $H_E$ を可測な直積分で定義した。ここで使ったのは二領域への分割であり、点ごとの環のテンソル積は仮定しない。

## 参考文献と各結果の出所

- **V. Morinelli, Y. Tanimoto, B. Wegener**, [Modular operator for null plane algebras in free fields](https://arxiv.org/pdf/2107.00039), Commun. Math. Phys. 395 (2022), 331–363. 命題 2.4、式 (12), (15)–(17)、命題 3.10、定理 3.12, 4.3。系 4.4 直後でストレステンソル積分の定式化を留保している。§5 は本稿で指定した行列要素の計算である。
- **C. Dappiaggi, V. Moretti, N. Pinamonti**, [Cosmological horizons and reconstruction of quantum field theories](https://arxiv.org/pdf/0712.1770#page=14), 式 (24)–(25)。宇宙論的地平面での類似のアフィン作用と第二量子化。横断面と規約が異なる。
- **A. C. Wall**, [A proof of the generalized second law for rapidly changing fields and arbitrary horizon slices](https://arxiv.org/pdf/1105.3445#page=30), 式 (87)–(88)。全直線上のモーメントと半直線上の量の区別。
- **B. Freivogel, H. Stoffels**, [On the positivity of light-ray operators](https://arxiv.org/pdf/2501.08386#page=4), §2.1。自由場のモード展開と改善項の比較。同論文の偶数次モーメントの結論を第1次に適用してはいない。
