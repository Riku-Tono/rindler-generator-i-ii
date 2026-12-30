# The common boost and null translations on a Rindler horizon

<p class="author">Riku Tono</p>

What Lie algebra do the common boost $K_0$ and the null translations $G_f$ generate when the displacement varies with transverse position? We use standard results of modular theory to distinguish what follows from a single inclusion from what requires assumptions on the whole family of cuts. [Generator II](Generator-II.md) treats local dilations in the free field.

## 1. Overview

A single half-sided modular inclusion at the reference cut gives a positive translation generator and its boost covariance. Strong commutativity of distinct translations requires information about how the cuts are related. Under the geometric modular action (GM) of §4, the argument with bounded unitaries in §5 also gives independence of the reference cut and additivity. On the common core of §6 we obtain

$$
 [K_0,G_f]=-iG_f,\qquad [G_f,G_g]=0,\qquad K_A=K_0-G_A .
$$

If the translations are nontrivial, the real Lie algebra is $\mathbb R\ltimes(\mathscr F/\ker G)$. The boost rescales all translations by the same factor. Section 8 examines when this quotient distinguishes different functions.

## 2. Setting and conventions

### 2.1 The null plane and the horizon

Take $d\ge3$ and $n=d-2$. We use metric signature $(-,+,\ldots,+)$, null coordinates $x^\pm=x^0\pm x^1$, affine parameter $u=x^+$, and transverse coordinates $y\in\mathbb R^n$. The open part of the future horizon of the right wedge $W_R=\{u>0,\ x^-<0\}$ is given by $x^-=0,\ u>0$. To allow negative cuts, we work on the null plane obtained by extending each generator to $u\in\mathbb R$.

### 2.2 Test functions and the constant mode

$$
 \mathscr F_0=C_c^\infty(\mathbb R^n;\mathbb R),\qquad
 \mathscr F=\mathscr F_0\oplus\mathbb R\mathbf1,\qquad
 \mathscr F_+=\{f\in\mathscr F:f\ge0\}.
$$

The constant mode $\mathbf1(y)=1$ represents a rigid translation. Writing $f=(f+c\mathbf1)-c\mathbf1$ with $c\ge\|f\|_\infty$ gives $\mathscr F=\mathscr F_+-\mathscr F_+$. The space $\mathscr F$ is also closed under pointwise multiplication.

### 2.3 Cut algebras and the vacuum

For $A\in\mathscr F$, denote the von Neumann algebra of the causal completion of $N_A=\{x^-=0,\ u>A(y)\}$ by $\mathcal A_A$. We have $\mathcal A_0=\mathcal A(W_R)$, and by isotony $A\le B$ implies $\mathcal A_B\subseteq\mathcal A_A$. We assume that the vacuum $\Omega$ is cyclic and separating for each algebra (V). For bounded cuts this also follows from (V) for translated wedges, since every bounded cut lies between two constant cuts.

### 2.4 Full modular generators

$$
 K_A=-\frac{1}{2\pi}\log\Delta_A,\quad
 \Delta_A^{it}=e^{-2\pi itK_A},\quad M_A(r)=\Delta_A^{-i\log r/(2\pi)}\quad(r>0).
$$

Here $\Delta_A,J_A$ are the modular operator and modular conjugation of $(\mathcal A_A,\Omega)$. We have $K_A\Omega=0$ and $J_AK_AJ_A=-K_A$. The Bisognano–Wichmann property (BW) says that $M_0(r)$ implements the boost $x^\pm\mapsto r^{\pm1}x^\pm$. We take this property as an assumption for a general local net.

<!-- page -->

## 3. A single half-sided modular inclusion

### 3.1 The sign convention at the reference cut

Let $f\in\mathscr F_+$. By isotony, boost covariance and (BW), whenever $r=e^{-2\pi t}\ge1$ we have

$$
 \Delta_0^{it}\mathcal A_f\Delta_0^{-it}=\mathcal A_{rf}\subseteq\mathcal A_f
 \qquad(t\le0).
$$

Thus $\mathcal A_f\subseteq\mathcal A_0$ is a half-sided modular inclusion (HSMI). We do not require the vacuum to be cyclic for the relative commutant. If the two algebras coincide, we assign the trivial translation group to the inclusion.

### 3.2 What the structure theorem supplies

More generally, if $\mathcal A_{A+f}\subseteq\mathcal A_A$ is an HSMI with this sign convention, [Araki–Zsidó, Theorem 2.1](https://arxiv.org/pdf/math/0412061#page=7) gives the following strongly continuous unitary group. The difference is initially defined on the intersection of the two domains and then closed.

$$
\begin{aligned}
 G_{A;f}&=\overline{K_A-K_{A+f}}\ge0,\quad G_{A;f}\Omega=0,\quad U_{A;f}(s)=e^{isG_{A;f}},\\
 U_{A;f}(1)\mathcal A_A U_{A;f}(1)^*&=\mathcal A_{A+f},\\
 M_A(r)U_{A;f}(s)M_A(r)^*&=U_{A;f}(rs),\\
 M_{A+f}(r)M_A(r)^*&=U_{A;f}(1-r).
\end{aligned}
$$

We also have $J_AU_{A;f}(s)J_A=U_{A;f}(-s)$ and $J_AJ_{A+f}=U_{A;f}(-2)$. At $A=0$, differentiation on the smooth vectors of the affine group gives $[K_0,G_{0;f}]=-iG_{0;f}$. Conjugating the inclusion by $M_0(c)$ yields $U_{0;cf}(s)=U_{0;f}(cs)$ for $c>0$. Additivity for distinct $f,g$ still requires a further argument.

## 4. Assumptions on the family of cuts

### 4.1 Geometric modular action (GM)

For all $A,B\in\mathscr F$ and $r>0$ we assume the following **equality of algebras**.

$$
 \boxed{M_A(r)\mathcal A_BM_A(r)^*=\mathcal A_{A+r(B-A)}} \tag{GM}
$$

This is the geometry discussed in [Casini–Teste–Torroba, §6](https://arxiv.org/pdf/1703.10656#page=24). We verify it for the free scalar field in §5.5. Its validity in an interacting theory requires separate justification.

### 4.2 Independence of the reference cut

For nonnegative increments we derive $G_{A;f}=G_{0;f}$ in §5. A single inclusion gives the closure in §3.2.

### 4.3 Signed labels

The correspondence $G_f\sim\int d^ny\, f(y)\int_{\mathbb R}du\,T_{uu}$ is formal. The corresponding full-line weight for $K_A$ is $u-A(y)$. We extend the labels by additivity of the groups in §5.3, independently of this integral.

### 4.4 The constant mode

Section 3.1 already covers $f=\mathbf1$. Suppose the physical rigid translation $e^{isP_+}$ preserves the vacuum, carries $\mathcal A_0$ to $\mathcal A_{s\mathbf1}$ and has its parameter rescaled to $rs$ by the boost. Conjugation then transports the modular operator as well, giving $M_{\mathbf1}(r)M_0(r)^*=e^{i(1-r)P_+}$ and hence $G_{0;\mathbf1}=P_+$.

<!-- page -->

## 5. Independence of the reference cut and strong commutativity

### 5.1 Transport of cut algebras

By (GM) and isotony, §3.2 applies to every $A$ and $f\ge0$. Conjugation by $M_{A+f}(r)M_A(r)^*$ carries $\mathcal A_B$ through the sequence of cuts $B\mapsto A+r^{-1}(B-A)\mapsto B+(1-r)f$. Since the range of $1-r$ contains a neighbourhood of zero, the group law gives

$$
 U_{A;f}(s)\mathcal A_B U_{A;f}(s)^*=\mathcal A_{B+sf}
 \qquad(s\in\mathbb R).
$$

### 5.2 Contracting the group commutator

At a fixed $A$ write $U=U_{A;f}(s)$ and $V=U_{A;g}(t)$ for $f,g\ge0$. Consider the group commutator $C(s,t)=UVU^*V^*$. The translations commute on cut labels, so $C$ preserves $\mathcal A_A$ and fixes $\Omega$. By naturality of the modular operator, $C$ commutes with $M_A(r)$. Hence

$$
 C(s,t)=M_A(r)C(s,t)M_A(r)^*=C(rs,rt)\ \xrightarrow[r\downarrow0]{\rm strong}\ I .
$$

Thus $C(s,t)=I$ and the spectral projections of the two generators commute. This is strong commutativity. In general, vanishing of a commutator of unbounded operators on a common core does not suffice to establish it.

### 5.3 A criterion in terms of bounded unitaries (BF)

Conjugating both algebras of the inclusion by $U_{A;g}(1)$ also transports their modular operators, since this unitary fixes the vacuum. Section 5.2 gives $U_{A+g;f}(s)=U_{A;g}(1)U_{A;f}(s)U_{A;g}(1)^*=U_{A;f}(s)$. Equivalently, we have the following bounded form of base-cut independence.

$$
 W_{A;f}(r):=M_{A+f}(r)M_A(r)^*=W_{A+g;f}(r)
 \qquad(f,g\ge0). \tag{BF}
$$

Any two cuts have a common constant upper bound, so we can drop the base cut and write $U_f(s)$. Inserting the intermediate cut $A+f$ gives $W_{A;f+g}=W_{A+f;g}W_{A;f}$. Strong commutativity and the group law then give $U_{f+g}(s)=U_f(s)U_g(s)$ for all real parameters. For $f=a-b$ with $a,b\ge0$, set

$$
 U(f):=U_a(1)U_b(-1),\qquad U(sf)=e^{isG_f}.
$$

Additivity makes the definition independent of the decomposition. Positive homogeneity from §3.2 ensures that it recovers the original groups for nonnegative labels. Transport of cut algebras and strong commutativity extend to signed labels.

**Starting from (BF).** Assume the HSMI property at every base cut, the geometric boost action at $0$, and (BF). Conjugation of the common unitary $U_f(s)$ by either $M_A(r)$ or $M_{A+g}(r)$ gives $U_f(rs)$. It therefore commutes with the product $M_A(r)^*M_{A+g}(r)=U_g(r^{-1}-1)$. The group law again yields strong commutativity, so the additivity argument above applies. Transport at time $1$ from every base cut gives $\mathcal A_B=U(B)\mathcal A_0 U(B)^*$. Using $M_A(r)=U(A)M_0(r)U(A)^*$ then recovers (GM).

<!-- page -->

### 5.4 A counterexample showing why the order of cuts is insufficient

Take a faithful positive-energy standard pair $(H,T)$. Here $H$ is a standard real subspace, $T(s)=e^{isP}$, $P\ge0$, and $T(s)H\subseteq H$ for $s\ge0$. One may use [Koot’s example of a standard pair](https://arxiv.org/pdf/2503.18036). Take the positive real linear functional $\ell$ to be evaluation at a fixed point and set

$$
 q(x)=e^x-1,\qquad H_A=T(q(\ell(A)))H,\qquad \mathcal A_A=R(H_A)
$$

Here $R$ denotes the von Neumann algebra generated by the Weyl operators on symmetric Fock space. For $f\ge0$ we have

$$
 d_{A,f}=q(\ell(A+f))-q(\ell(A))=e^{\ell(A)}(e^{\ell(f)}-1)\ge0 .
$$

Each inclusion is unitarily conjugate to an inclusion of the standard pair. Second quantization gives HSMIs with a common vacuum. When $d_{A,f}=0$ the algebras coincide. The associated translation and the change in its displacement under a shift of the base cut are

$$
\begin{aligned}
 U_{A;f}(s)&=\Gamma_+(T(sd_{A,f})),\\
 d_{A,f}-d_{A+g,f}&=-e^{\ell(A)}(e^{\ell(f)}-1)(e^{\ell(g)}-1).
\end{aligned}
$$

For $\ell(f),\ell(g)>0$ the difference is nonzero. By faithfulness, whenever $r\ne1$ we have $W_{A;f}(r)W_{A+g;f}(r)^*\ne I$. All translation generators strongly commute, and the displacements satisfy the path composition law $d_{A,f+g}=d_{A,f}+d_{A+f,g}$. Nevertheless, (BF) fails. The nonlinear relabelling breaks the geometric scaling law, so the example leaves the argument for physical cuts satisfying (GM) intact.

### 5.5 Verification for the free scalar field

Take $d\ge3,\ m\ge0$. We write the one-particle space of [Morinelli–Tanimoto–Wegener (MTW)](https://arxiv.org/pdf/2107.00039#page=16) as $L^2(d\theta\,dy)$ with the convention $e^{-\theta}=(p^0-p^1)/2$.

$$
 (T_f\xi)(\theta,y)=e^{if(y)e^{-\theta}}\xi(\theta,y),\qquad
 (S_c\xi)(\theta,y)=\xi(\theta-c,y).
$$

The translation $T_A$ carries the reference cut to $A$, and $S_{\log r}$ implements the boost. Hence $M_A(r)=\Gamma_+(T_A S_{\log r}T_A^*)$. From $S_{\log r}T_f S_{\log r}^*=T_{rf}$ we obtain (GM) and $W_{A;f}(r)=\Gamma_+(T_{(1-r)f})$. Zeros of $f$ are allowed. Restricting $G_f=d\Gamma(M_{fe^{-\theta}})$ to the one-particle sector gives $\ker G=0$.

### 5.6 Scope of the transverse decomposition

The one-particle direct integral in this model does not imply the vacuum Markov property, transverse ultralocality or a tensor product of pointwise algebras for a general local net. The appendix to Generator II treats a partition into two measurable regions in the free field.

<!-- page -->

## 6. A common core and the real Lie algebra

### 6.1 A domain for all the generators

Starting with the groups of §5.3, put $P=G_{\mathbf1}$. The operator $P$ is nonnegative. Since $\|f\|_\infty\mathbf1\pm f\ge0$ and the translation generators strongly commute, the joint spectral representation gives

$$
 |G_f|\le\|f\|_\infty P,\qquad
 \|G_f\psi\|\le\|f\|_\infty\|P\psi\|\quad(\psi\in\operatorname{Dom}P).
$$

In that representation define $B_f=G_f/P$, setting it to zero on the subspace where $P=0$. The ratio is bounded and commutes with the group generated by $P$. It also commutes with the boosts, which rescale numerator and denominator by the same factor. For the affine group representation generated by $K_0,P$, denote the space of smooth vectors by $\mathcal D$. This dense invariant domain contains the vacuum and is a core for $K_0,P$. Since $B_f$ also preserves $\mathcal D$, the identity $G_f=B_fP$ holds on this domain, where the dependence on the label is real linear.

Approximating vectors in the graph norm of each generator using the spectral projections of $P$, namely $\mathbf1_{[0,j]}(P)$, shows that $\operatorname{Dom}P$ is a core for every $G_f$. By the norm estimate above, $\mathcal D$ is also a core for each $G_f$. Moreover, $U(A)$ preserves $\mathcal D$. Indeed, applying the right-hand side of $e^{ivK_0}U(A)=U(e^v A)e^{ivK_0}$ to a smooth vector and differentiating introduces powers of $G_A=B_AP$, all of which act on the same domain. We can therefore differentiate to every order. The same holds for $U(-A)$.

### 6.2 Relations among the generators

Since $U(A)$ fixes the vacuum and transports the reference cut, the operator $K_A=U(A)K_0U(A)^*$ also has $\mathcal D$ as a core. Differentiating $M_A(r)=U((1-r)A)M_0(r)$ and the boost covariance relation at $\log r=0$ gives

$$
\begin{aligned}
 [K_0,G_f]&=-iG_f,& [G_f,G_g]&=0,\\
 K_A&=K_0-G_A,& [K_A,G_f]&=-iG_f,\\
 [K_A,K_B]&=iG_{B-A} .
\end{aligned} \tag{6}
$$

These are identities on $\mathcal D$. In particular, the corresponding equality of self-adjoint operators reads $K_A=\overline{(K_0-G_A)|_{\mathcal D}}$. The sign in the last commutator follows from $-[K_0,G_B]+[K_0,G_A]=iG_B-iG_A$.

### 6.3 The Lie algebra and group modulo the kernel

Put $N=\ker G=\{f:G_f|_{\mathcal D}=0\}$. For the skew-adjoint generators $\kappa=iK_0$ and $\gamma_{[f]}=iG_f$ we have $[\kappa,\gamma_{[f]}]=\gamma_{[f]}$. If the translations are nontrivial, $\kappa$ lies outside their abelian linear span, and we obtain

$$
 \mathfrak g_{\rm I}\simeq\mathbb R\ltimes(\mathscr F/N),\qquad
 (v,[f])(w,[g])=(v+w,[f+e^v g]).
$$

The formula on the right is the group law for $U(f)e^{ivK_0}$. The estimate $\|(U(f)-I)\psi\|\le\|f\|_\infty\|P\psi\|$ and density give strong continuity in the uniform norm, so the kernel is closed. If all translation generators vanish, only $\mathbb R\kappa$ remains.

<!-- page -->

## 7. Geometric interpretation

On the null plane associate $K_0$ with $Y=u\partial_u$ and $G_f$ with $X_f=f(y)\partial_u$. The usual Lie bracket of vector fields gives

$$
 [Y,X_f]=-X_f,\qquad [X_f,X_g]=0,\qquad
 [Y-X_A,Y-X_B]=X_{B-A}.
$$

The commutator of the self-adjoint observables is $i$ times the observable corresponding to this bracket. The sign difference from the bracket of the skew-adjoint generators in §6.3 arises because the fundamental vector fields of a left action form an antihomomorphism.

The vector fields are defined on the original label space $\mathscr F$. If $N\ne0$, the assignment $[f]\mapsto f(y)\partial_u$ depends on the representative. The operator labels do descend to the quotient. The transport law in §5.1 concerns cut algebras and need not extend to local algebras of arbitrary spacetime regions or to pointlike fields.

## 8. Uniform and position-dependent rescaling

### 8.1 A necessary and sufficient condition

In the notation of observables, write $X=\alpha K_0+G_f$. For every $g$ we have $i[X,G_g]=\alpha G_g$. Thus for $a\in\mathscr F$,

$$
 \boxed{\begin{aligned}
 &\exists\, iX\in\mathfrak g_{\rm I}:\ i[X,G_g]=G_{ag}\quad(\forall g)\\
 &\hspace{15mm}\Longleftrightarrow\quad
 \exists\alpha\in\mathbb R:\ (a-\alpha\mathbf1)\mathscr F\subseteq N .
 \end{aligned}} \tag{8}
$$

Subtraction proves necessity, and choosing $X=\alpha K_0$ proves sufficiency. The criterion concerns the adjoint action on translations. Multiplication $[g]\mapsto[ag]$ is well defined on the quotient if and only if $aN\subseteq N$, which follows automatically from the right-hand side of (8).

**The free field.** In §5.5 we found $N=0$, so taking $g=\mathbf1$ alone forces $a=\alpha\mathbf1$. Implementing a nonconstant scale profile requires an additional generator.

### 8.2 A kernel that removes the nonconstant part

As an algebraic example, set $G_{f_0+c\mathbf1}=cP_+$ with $P_+\ne0$. This assignment preserves positivity if $P_+\ge0$, and its kernel is invariant under transverse translations. Yet for $a=\mathbf1+\varphi$ with $0\ne\varphi\in\mathscr F_0$ we have, for every $g$, the identity $G_{ag}=G_g$. Thus transverse invariance of the kernel and a nonzero constant mode alone cannot exclude nonconstant $a$. The example tests these two conditions on labels. We make no claim that a local net realizes it.

**A criterion that does not require injectivity.** Suppose $N$ is invariant under transverse translations and a nonzero compactly supported mode exists. If (8) holds for nonconstant $a$, then $a-\alpha$ is nowhere zero on some open ball $B$. For $\psi\in C_c^\infty(B)$ extend $\psi/(a-\alpha)$ by zero outside the ball. Condition (8) gives $\psi\in N$. Covering any compact support by finitely many translates of this ball and using a partition of unity yields $\mathscr F_0\subseteq N$, a contradiction. With positivity we can prove injectivity itself, as shown next.

<!-- page -->

### 8.3 Injectivity including sign-changing functions

**Lemma.** On a common dense domain let $f\mapsto G_f$ be a real linear map into symmetric operators, and suppose $f\ge0$ implies $G_f\ge0$. If the kernel $N$ is invariant under all transverse translations and some $\varphi\in\mathscr F_0$ satisfies $G_\varphi\ne0$, then $N=0$.

**Proof.** Polarization shows that $L(f)=\langle\psi,G_f\psi\rangle$ is nonzero on $\mathscr F_0$ for some vector $\psi$ in the common domain. Positivity gives

$$
 |L(f)|\le\|f\|_\infty L(\mathbf1),\qquad L(\mathbf1)>0.
$$

Hence $L|_{\mathscr F_0}$ extends to a bounded positive functional on $C_0(\mathbb R^n)$. The Riesz representation theorem gives a nonzero finite positive measure $\mu$. We do not need $\mu(\mathbb R^n)=L(\mathbf1)$. If $f=f_0+c\mathbf1\in N$, translation invariance gives, for every $x$,

$$
 0=cL(\mathbf1)+\int f_0(y-x)\,d\mu(y).
$$

As $|x|\to\infty$ the integral tends to zero by dominated convergence, so $c=0$. Setting $b(z)=f_0(-z)$ gives $\mu*b=0$ and thus $\widehat\mu\,\widehat b=0$. Since $\widehat\mu$ is continuous and $\widehat\mu(0)>0$, the function $\widehat b$ vanishes in a neighbourhood of the origin. By compact support, for every real vector $\xi$ the function $z\mapsto\widehat b(z\xi)$ is entire. The identity theorem makes it identically zero. Evaluating at $z=1$ gives $\widehat b(\xi)=0$. Injectivity of the Fourier transform now implies $f_0=0$. $\square$

The construction in §6 gives real linearity and positivity. The other two hypotheses must be checked in each model. In §8.2 all compactly supported modes vanish. For the free field, the direct argument of §5.5 already proves injectivity.

## 9. Scope

A single HSMI does not supply (GM) or (BF). We leave open the validity of these properties in general interacting theories and the self-adjointness of the energy density at a sharp transverse position. We do not address special conformal transformations, the Virasoro algebra, BMS symmetry, the QNEC or consequences for gravity. We make no novelty claim for the implications assembled here.

## 10. Conclusion

The full modular generator of each cut is $K_0-G_A$, and its action on translations is independent of the cut. The profile in $G_f$ specifies the displacement on each null generator. Can we also choose how much to rescale each displacement? For the free field, [Generator II](Generator-II.md) adds $D(h)$ and derives $D(\mathbf1)=K_0$ and $[D(h),G_f]=-iG_{hf}$ in the same conventions.

<!-- page -->

## References and attribution

### Half-sided modular inclusions and boosts

- **H.-J. Borchers**, [The CPT-theorem in two-dimensional theories of local observables](https://doi.org/10.1007/BF02099011), Commun. Math. Phys. 143 (1992), 315–332. Covariance of positive-energy translations under the modular group.
- **H.-W. Wiesbrock**, [Half-sided modular inclusions of von Neumann algebras](https://doi.org/10.1007/BF02098019), Commun. Math. Phys. 157 (1993), 83–92. Erratum, ibid. 184 (1997), 683–685, as listed in [Araki–Zsidó, reference 42](https://arxiv.org/pdf/math/0412061#page=47). Section 3.2 follows the next theorem for the signs and closure.
- **H. Araki, L. Zsidó**, [Extension of the structure theorem of Borchers and its application to half-sided modular inclusions](https://arxiv.org/pdf/math/0412061#page=7), Rev. Math. Phys. 17 (2005), 491–543. Theorem 2.1, Eqs. (2.19)–(2.21) and conclusions (1)–(6).
- **J. Mund**, [The Bisognano–Wichmann Theorem for Massive Theories](https://arxiv.org/pdf/hep-th/0101227#page=1), Ann. Henri Poincaré 2 (2001), 907–926. The introduction discusses conditions for modular covariance in general local nets.
- **I. Koot**, [Relative Positions of Half-sided Modular Inclusions](https://arxiv.org/pdf/2503.18036). Section 2 relates standard pairs to half-sided modular inclusions, as used in §5.4. The nonlinear relabelling is an example introduced in this note.

### The null plane and free fields

- **A. C. Wall**, [A proof of the generalized second law for rapidly changing fields and arbitrary horizon slices](https://arxiv.org/pdf/1105.3445#page=30), Phys. Rev. D 85, 104049 (2012). Assumptions on horizon algebras and the distinction between the full line and the half-line in Eqs. (87)–(88).
- **H. Casini, E. Teste, G. Torroba**, [Modular Hamiltonians on the null plane and the Markov property of the vacuum state](https://arxiv.org/pdf/1703.10656#page=24). Sections 5–6, especially Eq. (6.1), discuss the geometric action on cuts. We adopt (GM) as an explicit hypothesis.
- **F. Ceyhan, T. Faulkner**, [Recovering the QNEC from the ANEC](https://arxiv.org/pdf/1812.04683#page=4). Equations (2.2)–(2.6) use the identification with null energy from earlier work. The abstract HSMI theorem requires no stress tensor.
- **V. Morinelli, Y. Tanimoto, B. Wegener**, [Modular operator for null plane algebras in free fields](https://arxiv.org/pdf/2107.00039), Commun. Math. Phys. 395 (2022), 331–363. Proposition 2.4, Eqs. (15)–(17), Proposition 3.10 and Theorems 3.12 and 4.3 provide the second quantization used in §5.4 and the free-field construction in §5.5.

Equation and theorem numbers refer to the linked arXiv versions.
