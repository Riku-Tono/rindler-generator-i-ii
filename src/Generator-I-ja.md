# リンドラー地平面上の共通ブーストとヌル並進

<p class="author">Riku Tono</p>

共通のブースト $K_0$ と、横位置によって変位を変えるヌル並進 $G_f$ はどんなリー環を生成するか。本稿は既知のモジュラー理論を使い、一つの包含から得る結論と、切断の族全体に仮定を加えて得る結論を分ける。自由場での局所ダイレーションは [Generator II](Generator-II-ja.md) で扱う。

## 1. 結論の見取り図

基準切断からの一つの半側モジュラー包含は、正の並進生成子とブースト共変性を与える。異なる並進の強可換性を得るには、切断間の関係が必要になる。§4 の幾何学的モジュラー作用 (GM) を仮定すると、§5 の有界ユニタリの議論により基準切断からの独立性と加法性も従う。§6 の共通コア上で

$$
 [K_0,G_f]=-iG_f,\qquad [G_f,G_g]=0,\qquad K_A=K_0-G_A .
$$

実リー環は、並進が非自明なら $\mathbb R\ltimes(\mathscr F/\ker G)$ である。ブーストは並進全体を一律に伸ばす。関数の違いがこの商で見分けられる条件を §8 で調べる。

## 2. 設定と規約

### 2.1 ヌル平面と地平面

$d\ge3$、$n=d-2$ とする。計量は $(-,+,\ldots,+)$、$x^\pm=x^0\pm x^1$、$u=x^+$、$y\in\mathbb R^n$ とする。右くさび $W_R=\{u>0,\ x^-<0\}$ の未来地平面の開いた部分は $x^-=0,\ u>0$ である。負の切断も扱うため、母線を $u\in\mathbb R$ に延ばしたヌル平面を使う。

### 2.2 試験関数と定数モード

$$
 \mathscr F_0=C_c^\infty(\mathbb R^n;\mathbb R),\qquad
 \mathscr F=\mathscr F_0\oplus\mathbb R\mathbf1,\qquad
 \mathscr F_+=\{f\in\mathscr F:f\ge0\}.
$$

$\mathbf1(y)=1$ は剛体並進を表す。$f=(f+c\mathbf1)-c\mathbf1$、$c\ge\|f\|_\infty$ とすれば $\mathscr F=\mathscr F_+-\mathscr F_+$ である。点ごとの積も $\mathscr F$ に属する。

### 2.3 切断環と真空

$A\in\mathscr F$ に対し $N_A=\{x^-=0,\ u>A(y)\}$ の因果的完備化のフォン・ノイマン環を $\mathcal A_A$ とする。$\mathcal A_0=\mathcal A(W_R)$ であり、等調性から $A\le B$ なら $\mathcal A_B\subseteq\mathcal A_A$ である。真空 $\Omega$ は各環に巡回的かつ分離的とする (V)。有界切断では上下の定数切断で挟めるので、平行移動したくさびでの (V) からも従う。

### 2.4 全モジュラー生成子

$$
 K_A=-\frac{1}{2\pi}\log\Delta_A,\quad
 \Delta_A^{it}=e^{-2\pi itK_A},\quad M_A(r)=\Delta_A^{-i\log r/(2\pi)}\quad(r>0).
$$

$\Delta_A,J_A$ は $(\mathcal A_A,\Omega)$ のモジュラー作用素と共役である。$K_A\Omega=0$、$J_AK_AJ_A=-K_A$。$M_0(r)$ は $x^\pm\mapsto r^{\pm1}x^\pm$ を実装するとする (BW)。一般の局所ネットではこの性質を仮定する。

<!-- page -->

## 3. 一つの半側モジュラー包含

### 3.1 基準切断での向き

$f\in\mathscr F_+$ とする。等調性、ブースト共変性、(BW) により $r=e^{-2\pi t}\ge1$ なら

$$
 \Delta_0^{it}\mathcal A_f\Delta_0^{-it}=\mathcal A_{rf}\subseteq\mathcal A_f
 \qquad(t\le0).
$$

従って $\mathcal A_f\subseteq\mathcal A_0$ は半側モジュラー包含（HSMI）である。相対可換環についての巡回性は用いない。同一の環の包含には自明な並進を割り当てる。

### 3.2 構造定理を使う範囲

一般に $\mathcal A_{A+f}\subseteq\mathcal A_A$ がこの向きの HSMI なら、[Araki–Zsidó 定理 2.1](https://arxiv.org/pdf/math/0412061#page=7) により次の強連続群を得る。差は二つの定義域の交わりから閉包を取る。

$$
\begin{aligned}
 G_{A;f}&=\overline{K_A-K_{A+f}}\ge0,\quad G_{A;f}\Omega=0,\quad U_{A;f}(s)=e^{isG_{A;f}},\\
 U_{A;f}(1)\mathcal A_A U_{A;f}(1)^*&=\mathcal A_{A+f},\\
 M_A(r)U_{A;f}(s)M_A(r)^*&=U_{A;f}(rs),\\
 M_{A+f}(r)M_A(r)^*&=U_{A;f}(1-r).
\end{aligned}
$$

また $J_AU_{A;f}(s)J_A=U_{A;f}(-s)$、$J_AJ_{A+f}=U_{A;f}(-2)$ である。$A=0$ ではアフィン群の滑らかなベクトル上で $[K_0,G_{0;f}]=-iG_{0;f}$ を得る。さらに $M_0(c)$ で包含を共役すれば $U_{0;cf}(s)=U_{0;f}(cs)$ が $c>0$ で従う。異なる $f,g$ の加法性にはまだ至らない。

## 4. 切断の族に対する入力

### 4.1 幾何学的モジュラー作用 (GM)

すべての $A,B\in\mathscr F$、$r>0$ について、次を**環の等式**として仮定する。

$$
 \boxed{M_A(r)\mathcal A_BM_A(r)^*=\mathcal A_{A+r(B-A)}} \tag{GM}
$$

これは [Casini–Teste–Torroba §6](https://arxiv.org/pdf/1703.10656#page=24) の幾何学に対応する。自由スカラー場では §5.5 で確認する。一般の相互作用系で成立するとは仮定なしに言えない。

### 4.2 基準切断の独立性

非負の増分について $G_{A;f}=G_{0;f}$ を §5 で導く。単一の包含から分かるのは §3.2 の閉包までである。

### 4.3 符号付きのラベル

$G_f\sim\int d^ny\, f(y)\int_{\mathbb R}du\,T_{uu}$ は形式的な対応である。$K_A$ には全直線の重み $u-A(y)$ が対応する。線形拡張には積分の形式的な線形性を使わず、§5.3 の群の加法性を使う。

### 4.4 定数モード

$f=\mathbf1$ も §3.1 に含まれる。真空を保つ物理的剛体並進 $e^{isP_+}$ が $\mathcal A_0$ を $\mathcal A_{s\mathbf1}$ に運び、ブーストでパラメータが $rs$ に変わるとする。モジュラー作用素も共役されるので $M_{\mathbf1}(r)M_0(r)^*=e^{i(1-r)P_+}$、従って $G_{0;\mathbf1}=P_+$ である。

<!-- page -->

## 5. 基準切断からの独立性と強可換性

### 5.1 切断を輸送する

(GM) と等調性から任意の $A$ と $f\ge0$ について §3.2 が使える。$M_{A+f}(r)M_A(r)^*$ を $\mathcal A_B$ に作用させると、切断は $B\mapsto A+r^{-1}(B-A)\mapsto B+(1-r)f$ と動く。$1-r$ の範囲は原点近傍を含むので、群則から

$$
 U_{A;f}(s)\mathcal A_B U_{A;f}(s)^*=\mathcal A_{B+sf}
 \qquad(s\in\mathbb R).
$$

### 5.2 交換子を縮める

同じ $A$ で $U=U_{A;f}(s)$、$V=U_{A;g}(t)$、$f,g\ge0$ とし、群の交換子 $C(s,t)=UVU^*V^*$ を考える。切断上の二つの並進は可換だから $C$ は $\mathcal A_A$ を保ち、$\Omega$ を固定する。モジュラー作用素の自然性により $C$ は $M_A(r)$ と可換である。従って

$$
 C(s,t)=M_A(r)C(s,t)M_A(r)^*=C(rs,rt)\ \xrightarrow[r\downarrow0]{\rm strong}\ I .
$$

よって $C(s,t)=I$ であり、生成子のスペクトル射影は互いに可換である。これが強可換性である。共通コアで非有界作用素の交換子が消えるというだけでは、一般にこの結論は出ない。

### 5.3 有界ユニタリによる判定 (BF)

$U_{A;g}(1)$ で包含の両端を運ぶと、真空不変性からモジュラー作用素も運ばれる。§5.2 より $U_{A+g;f}(s)=U_{A;g}(1)U_{A;f}(s)U_{A;g}(1)^*=U_{A;f}(s)$ となる。すなわち

$$
 W_{A;f}(r):=M_{A+f}(r)M_A(r)^*=W_{A+g;f}(r)
 \qquad(f,g\ge0). \tag{BF}
$$

どの二切断にも共通の定数上界があるので、基準を落として $U_f(s)$ と書ける。積に中間切断 $A+f$ を入れると $W_{A;f+g}=W_{A+f;g}W_{A;f}$ であり、強可換性と群則から $U_{f+g}(s)=U_f(s)U_g(s)$ が全実数で従う。$f=a-b$、$a,b\ge0$ について

$$
 U(f):=U_a(1)U_b(-1),\qquad U(sf)=e^{isG_f}.
$$

加法性から分解によらず、§3.2 の正斉次性により非負のラベルでも元の群に一致する。切断の輸送と強可換性は符号付きのラベルに延びる。

**(BF) から出発する場合。** 全基準の HSMI、基準 $0$ でのブースト作用、(BF) があれば、共通の $U_f(s)$ は $M_A(r)$ と $M_{A+g}(r)$ の共役でともに $U_f(rs)$ に移る。従って両者の比 $M_A(r)^*M_{A+g}(r)=U_g(r^{-1}-1)$ と可換である。再び群則で強可換性が従い、上の加法性の証明が使える。各基準での時刻 $1$ の輸送から $\mathcal A_B=U(B)\mathcal A_0 U(B)^*$ となり、$M_A(r)=U(A)M_0(r)U(A)^*$ を用いれば (GM) も回復する。

<!-- page -->

### 5.4 反例　切断の順序だけでは足りない

正エネルギーの忠実な標準対 $(H,T)$ を一つ取る。$H$ は標準実部分空間、$T(s)=e^{isP}$、$P\ge0$、$T(s)H\subseteq H$（$s\ge0$）である。[Koot の標準対の例](https://arxiv.org/pdf/2503.18036) を使える。正の実線形汎関数 $\ell$ として一点評価を取り、

$$
 q(x)=e^x-1,\qquad H_A=T(q(\ell(A)))H,\qquad \mathcal A_A=R(H_A)
$$

とする。$R$ は対称 Fock 空間上の Weyl 環である。$f\ge0$ なら

$$
 d_{A,f}=q(\ell(A+f))-q(\ell(A))=e^{\ell(A)}(e^{\ell(f)}-1)\ge0 .
$$

包含は標準対の包含のユニタリ共役であり、第二量子化により共通真空を持つ HSMI となる。$d_{A,f}=0$ なら同一の包含である。その並進と基準の変更による差は

$$
\begin{aligned}
 U_{A;f}(s)&=\Gamma_+(T(sd_{A,f})),\\
 d_{A,f}-d_{A+g,f}&=-e^{\ell(A)}(e^{\ell(f)}-1)(e^{\ell(g)}-1).
\end{aligned}
$$

$\ell(f),\ell(g)>0$ とすると差は非零であり、忠実性から $r\ne1$ で $W_{A;f}(r)W_{A+g;f}(r)^*\ne I$ である。全並進は強可換で、$d_{A,f+g}=d_{A,f}+d_{A+f,g}$ という経路の合成則も満たす。それでも (BF) は破れる。ここでは非線形なラベル変更が幾何学的な倍率の規約を壊している。物理的な切断で (GM) が成り立つ場合の反例ではない。

### 5.5 自由スカラー場での確認

$d\ge3,\ m\ge0$ とする。[Morinelli–Tanimoto–Wegener（MTW）](https://arxiv.org/pdf/2107.00039#page=16) の一粒子空間を $L^2(d\theta\,dy)$、$e^{-\theta}=(p^0-p^1)/2$ の規約で書く。

$$
 (T_f\xi)(\theta,y)=e^{if(y)e^{-\theta}}\xi(\theta,y),\qquad
 (S_c\xi)(\theta,y)=\xi(\theta-c,y).
$$

$T_A$ が基準切断を $A$ に運び、$S_{\log r}$ がブーストを実装するので $M_A(r)=\Gamma_+(T_A S_{\log r}T_A^*)$ である。$S_{\log r}T_f S_{\log r}^*=T_{rf}$ より (GM) および $W_{A;f}(r)=\Gamma_+(T_{(1-r)f})$ を得る。$f$ の零点も許される。$G_f=d\Gamma(M_{fe^{-\theta}})$ の一粒子制限から $\ker G=0$ である。

### 5.6 横方向への分解の範囲

このモデルの一粒子直積分から、一般の局所ネットについて真空のマルコフ性、横方向の超局所性、各点の環へのテンソル積分解を推論することはできない。自由場での可測な二領域への分割は Generator II の付録で扱う。

<!-- page -->

## 6. 共通コアと実リー環

### 6.1 どの作用素にも使える定義域

§5.3 の群から出発し、$P=G_{\mathbf1}$ と置く。$P$ は非負である。$\|f\|_\infty\mathbf1\pm f\ge0$ と強可換性により、同時スペクトル表示で

$$
 |G_f|\le\|f\|_\infty P,\qquad
 \|G_f\psi\|\le\|f\|_\infty\|P\psi\|\quad(\psi\in\operatorname{Dom}P).
$$

比 $B_f=G_f/P$ を同じ表示で定め、$P=0$ の部分では零とする。これは有界であり、$P$ の群と可換である。ブーストが分子と分母を同じ倍率で変えるので、ブーストとも可換である。$K_0,P$ が生成するアフィン群表現の滑らかなベクトル全体を $\mathcal D$ とする。これは真空を含む稠密な不変領域で、$K_0,P$ のコアである。$B_f$ も $\mathcal D$ を保つので $G_f=B_fP$ はこの領域上で実線形に作用する。

$P$ のスペクトル切断 $\mathbf1_{[0,j]}(P)$ による近似から $\operatorname{Dom}P$ は各 $G_f$ のコアとなる。上のノルム評価で $\mathcal D$ も各 $G_f$ のコアとなる。さらに $U(A)$ は $\mathcal D$ を保つ。実際、$e^{ivK_0}U(A)=U(e^v A)e^{ivK_0}$ の右辺を滑らかなベクトルに作用させて微分すると、追加の因子は $G_A=B_AP$ の冪であり、すべての階数で微分できる。$U(-A)$ にも同じことが成り立つ。

### 6.2 生成子の関係

$U(A)$ が真空を固定し基準切断を運ぶので、$K_A=U(A)K_0U(A)^*$ にも $\mathcal D$ がコアとなる。$M_A(r)=U((1-r)A)M_0(r)$ とブースト共変性を $\log r=0$ で微分すれば

$$
\begin{aligned}
 [K_0,G_f]&=-iG_f,& [G_f,G_g]&=0,\\
 K_A&=K_0-G_A,& [K_A,G_f]&=-iG_f,\\
 [K_A,K_B]&=iG_{B-A} .
\end{aligned} \tag{6}
$$

これらは $\mathcal D$ 上の等式である。特に自己共役作用素としては $K_A=\overline{(K_0-G_A)|_{\mathcal D}}$ と読む。交換子の最後の符号は $-[K_0,G_B]+[K_0,G_A]=iG_B-iG_A$ による。

### 6.3 核で割ったリー環と群

$N=\ker G=\{f:G_f|_{\mathcal D}=0\}$ と置く。反自己共役生成子 $\kappa=iK_0$、$\gamma_{[f]}=iG_f$ では $[\kappa,\gamma_{[f]}]=\gamma_{[f]}$ である。並進が非自明なら $\kappa$ は可換な並進の線形包に属せず、

$$
 \mathfrak g_{\rm I}\simeq\mathbb R\ltimes(\mathscr F/N),\qquad
 (v,[f])(w,[g])=(v+w,[f+e^v g]).
$$

右は $U(f)e^{ivK_0}$ に対応する群則である。$\|(U(f)-I)\psi\|\le\|f\|_\infty\|P\psi\|$ と稠密性から一様ノルムで強連続であり、核は閉じている。並進がすべて零なら生成されるのは $\mathbb R\kappa$ のみである。

<!-- page -->

## 7. 幾何学的な読み方

ヌル平面の上で $K_0$ に $Y=u\partial_u$、$G_f$ に $X_f=f(y)\partial_u$ を対応させる。通常のベクトル場の括弧では

$$
 [Y,X_f]=-X_f,\qquad [X_f,X_g]=0,\qquad
 [Y-X_A,Y-X_B]=X_{B-A}.
$$

自己共役な物理量の交換子は、この括弧に対応する物理量の $i$ 倍となる。§6.3 の反自己共役生成子の括弧との符号差は、左作用から作る基本ベクトル場が反準同型をなすためである。

ベクトル場は元の $\mathscr F$ で定義する。$N\ne0$ なら $[f]\mapsto f(y)\partial_u$ は代表元に依存する。商に移せるのは作用素のラベルである。§5.1 の輸送も切断環の等式であり、一般の時空領域の局所環や点状の場にまで幾何学的な作用を保証しない。

## 8. 一様な作用と局所倍率の境界

### 8.1 必要十分条件

物理量の記法で $X=\alpha K_0+G_f$ とすれば、すべての $g$ について $i[X,G_g]=\alpha G_g$ である。従って $a\in\mathscr F$ に対し

$$
 \boxed{\begin{aligned}
 &\exists\, iX\in\mathfrak g_{\rm I}:\ i[X,G_g]=G_{ag}\quad(\forall g)\\
 &\hspace{15mm}\Longleftrightarrow\quad
 \exists\alpha\in\mathbb R:\ (a-\alpha\mathbf1)\mathscr F\subseteq N .
 \end{aligned}} \tag{8}
$$

必要性は差を取れば従い、十分性は $X=\alpha K_0$ で示せる。この条件が判定するのは並進への随伴作用である。商上に乗算 $[g]\mapsto[ag]$ を定めるには $aN\subseteq N$ が必要十分であり、(8) の右辺が成り立てば自動的に満たされる。

**自由場の場合。** §5.5 では $N=0$ なので $g=\mathbf1$ だけで $a=\alpha\mathbf1$ となる。非定数の倍率を実装するには生成子を追加する必要がある。

### 8.2 核が非定数部分を消す例

代数的に $G_{f_0+c\mathbf1}=cP_+$、$P_+\ne0$ と置く。$P_+\ge0$ なら正値性を保ち、核は横並進不変である。ところが $a=\mathbf1+\varphi$、$0\ne\varphi\in\mathscr F_0$ なら全 $g$ で $G_{ag}=G_g$ である。従って核の横並進不変性と非零の定数モードだけでは非定数の $a$ を排除できない。これはラベルに関する二条件を試す例であり、局所ネットの実現を主張するものではない。

**単射性より弱い条件でも排除できる。** $N$ が横並進不変で、非零のコンパクト台モードが一つあるとする。もし非定数 $a$ で (8) が成り立てば、$a-\alpha$ が消えない開球 $B$ がある。任意の $\psi\in C_c^\infty(B)$ に対し $\psi/(a-\alpha)$ を球外へ零で延長すれば、(8) から $\psi\in N$ となる。コンパクトな台を有限個の平行移動した球で覆い、1 の分割を使えば $\mathscr F_0\subseteq N$ となり、仮定に矛盾する。次節では正値性を加え、単射性そのものを示す。

<!-- page -->

### 8.3 符号が変わる関数も含む単射性

**補題。** 共通稠密領域上で $f\mapsto G_f$ は対称作用素への実線形写像で、$f\ge0$ なら $G_f\ge0$ とする。核 $N$ が全横並進で不変であり、少なくとも一つの $\varphi\in\mathscr F_0$ が $G_\varphi\ne0$ を満たせば $N=0$ である。

**証明。** 偏極により $L(f)=\langle\psi,G_f\psi\rangle$ が $\mathscr F_0$ で非零になる共通領域のベクトル $\psi$ を選べる。正値性より

$$
 |L(f)|\le\|f\|_\infty L(\mathbf1),\qquad L(\mathbf1)>0.
$$

従って $L|_{\mathscr F_0}$ は $C_0(\mathbb R^n)$ の有界正汎関数に延び、リースの表現定理から非零有限正測度 $\mu$ を得る。$\mu(\mathbb R^n)=L(\mathbf1)$ は必要ない。$f=f_0+c\mathbf1\in N$ とすると、並進不変性よりすべての $x$ で

$$
 0=cL(\mathbf1)+\int f_0(y-x)\,d\mu(y).
$$

$|x|\to\infty$ で積分は優収束により零となるため $c=0$ である。$b(z)=f_0(-z)$ とすれば $\mu*b=0$、従って $\widehat\mu\,\widehat b=0$。$\widehat\mu$ は連続で $\widehat\mu(0)>0$ だから $\widehat b$ は原点の近傍で消える。コンパクト台により任意の実ベクトル $\xi$ について $z\mapsto\widehat b(z\xi)$ は整関数である。一致の定理を使い $z=1$ とすれば $\widehat b(\xi)=0$ となる。フーリエ変換の単射性から $f_0=0$ が従う。$\square$

§6 の構成は実線形性と正値性を与える。残る二条件は模型ごとに確かめる必要がある。§8.2 の例ではコンパクト台のモードがすべて消えている。自由場での単射性には、より直接的な §5.5 の証明で十分である。

## 9. 適用範囲

一つの HSMI だけから (GM) や (BF) を導いたわけではない。一般の相互作用系におけるこれらの性質や、鋭い横位置でのエネルギー密度の自己共役性は未検証である。特殊共形変換、Virasoro 代数、BMS 対称性、QNEC や重力への帰結は扱わない。ここで整理した含意について新規性を主張しない。

## 10. 結論

各切断の全モジュラー生成子は $K_0-G_A$ であり、切断を変えても並進への作用は同じである。どの母線にどれだけの変位を与えるかは $G_f$ で選べるが、その変位の拡大率を独立に選べるかは別の問題である。[Generator II](Generator-II-ja.md) では自由場で $D(h)$ を加え、$D(\mathbf1)=K_0$ と $[D(h),G_f]=-iG_{hf}$ を同じ規約で示す。

<!-- page -->

## 参考文献と各結果の出所

### 半側モジュラー包含とブースト

- **H.-J. Borchers**, [The CPT-theorem in two-dimensional theories of local observables](https://doi.org/10.1007/BF02099011), Commun. Math. Phys. 143 (1992), 315–332. 正エネルギー並進とモジュラー群の共変関係。
- **H.-W. Wiesbrock**, [Half-sided modular inclusions of von Neumann algebras](https://doi.org/10.1007/BF02098019), Commun. Math. Phys. 157 (1993), 83–92. 訂正記事は同誌 184 (1997), 683–685。[Araki–Zsidó 文献 42](https://arxiv.org/pdf/math/0412061#page=47) による書誌。§3.2 の符号と閉包は次の定理に従う。
- **H. Araki, L. Zsidó**, [Extension of the structure theorem of Borchers and its application to half-sided modular inclusions](https://arxiv.org/pdf/math/0412061#page=7), Rev. Math. Phys. 17 (2005), 491–543. 定理 2.1、式 (2.19)–(2.21) と結論 (1)–(6)。
- **J. Mund**, [The Bisognano–Wichmann Theorem for Massive Theories](https://arxiv.org/pdf/hep-th/0101227#page=1), Ann. Henri Poincaré 2 (2001), 907–926. 序論で一般のネットにおけるモジュラー共変性の適用条件を論じる。
- **I. Koot**, [Relative Positions of Half-sided Modular Inclusions](https://arxiv.org/pdf/2503.18036), §2。§5.4 で使う標準対と半側モジュラー包含の関係。非線形なラベル変更は本稿の例である。

### ヌル平面と自由場

- **A. C. Wall**, [A proof of the generalized second law for rapidly changing fields and arbitrary horizon slices](https://arxiv.org/pdf/1105.3445#page=30), Phys. Rev. D 85, 104049 (2012). 地平面の代数への仮定と、式 (87)–(88) の全直線・半直線の区別。
- **H. Casini, E. Teste, G. Torroba**, [Modular Hamiltonians on the null plane and the Markov property of the vacuum state](https://arxiv.org/pdf/1703.10656#page=24), §§5–6、特に式 (6.1)。切断への幾何学的作用の物理的議論。本稿では (GM) を明示的に仮定した。
- **F. Ceyhan, T. Faulkner**, [Recovering the QNEC from the ANEC](https://arxiv.org/pdf/1812.04683#page=4), 式 (2.2)–(2.6)。ヌルエネルギーとの同定を先行研究からの入力として使う。抽象的な HSMI の定理はストレステンソルを必要としない。
- **V. Morinelli, Y. Tanimoto, B. Wegener**, [Modular operator for null plane algebras in free fields](https://arxiv.org/pdf/2107.00039), Commun. Math. Phys. 395 (2022), 331–363. 命題 2.4、式 (15)–(17)、命題 3.10、定理 3.12, 4.3。§5.4 の第二量子化と §5.5 の自由場の根拠。

式・定理の番号はリンクした arXiv 版に従う。
