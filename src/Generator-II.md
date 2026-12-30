# Local dilations of the free scalar field

<p class="author">Riku Tono</p>

Can different null generators of a Rindler horizon be stretched by different factors? The common boost in [Generator I](Generator-I.md) rescales every generator by the same factor. For the free scalar field, the same Hilbert space admits a self-adjoint generator that varies the scale with transverse position $y$. We denote it by $D(h)$.

## 1. Main result and a two-region example

Consider the vacuum representation of the free real scalar field in spacetime dimension $d\ge3$ with mass $m\ge0$. Write $u=x^0+x^1$, $x^-=x^0-x^1=0$, $y\in\mathbb R^n$ and $n=d-2$. The algebra $\mathcal A_A$ is associated with the causal completion of $u>A(y)$, and $K_0=-(2\pi)^{-1}\log\Delta_0$ is the full modular generator for the cut $A=0$. Throughout, we take

$$
\mathscr F=C_c^\infty(\mathbb R^n;\mathbb R)\oplus\mathbb R\mathbf1,
\qquad A,f,g,h,\ell\in\mathscr F .
$$

**Theorem.** There exist strongly continuous, vacuum-preserving one-parameter unitary groups $V_h(t)=e^{itD(h)}$ and $U_f(s)=e^{isG_f}$ such that, for all $s,t\in\mathbb R$,

$$
\begin{aligned}
 V_h(t)\mathcal A_A V_h(t)^*&=\mathcal A_{e^{th}A},\\
 V_h(t)U_f(s)V_h(t)^*&=U_{e^{th}f}(s),\\
 D(\mathbf1)&=K_0,\qquad G_{\mathbf1}=P_+ .
\end{aligned} \tag{1}
$$

Both generators are essentially self-adjoint on the common invariant core of §3, where $[D(h),G_f]=-iG_{hf}$. For nonconstant $h$, the generator $D(h)$ lies outside the Lie algebra of Generator I.

### Rescaling one translation by two different factors

Choose nonzero profiles $f_L,f_R$ supported in two disjoint open balls. Choose smooth cutoffs, each equal to $1$ on the support of its profile, and denote them by $\chi_L,\chi_R$. Take their supports to be disjoint. For $h=(\log 2)(\chi_L-\chi_R)$ we obtain

$$
 V_h(1) U_{f_L+f_R}(s) V_h(1)^*
 = U_{2f_L+\frac12 f_R}(s).
$$

The displacement doubles on the support of the left profile and halves on that of the right profile. Outside both cutoffs it stays unchanged. A single common boost cannot realize these three scale factors simultaneously.

![Two unit-height bumps become peaks of height 2 on the left and 0.5 on the right.](local-dilation-example.svg)

**Starting point.** The one-particle unitaries are due to [Morinelli–Tanimoto–Wegener (MTW), Eqs. (15)–(16)](https://arxiv.org/pdf/2107.00039#page=16). This note develops their construction in the sign convention of Generator I and specifies the domains of the generators and the meaning of the energy integrals.

<!-- page -->

## 2. Construction on the one-particle space

### 2.1 Null momentum and measure

Use the metric signature $(-,+,\ldots,+)$ and positive energy $\omega=\sqrt{(p^1)^2+|p_\perp|^2+m^2}$. On the null plane the plane-wave exponent is $-iku+ip_\perp\cdot y$. The corresponding momentum and positive measure satisfy

$$
 k=\frac{\omega-p^1}{2},\qquad
 \frac{dk}{dp^1}=-\frac{k}{\omega},\qquad
 \frac{|dp^1|}{2\omega}=\frac{dk}{2k}.
$$

For $m=0$ we omit the fibres with $p_\perp=0$, a set of measure zero since $n\ge1$. Absorbing the density into the wave function and applying the unitary Fourier transform in transverse momentum gives $\mathcal H_1=L^2(\mathbb R_+\times\mathbb R^n,dk\,dy)$, where $\mathbb R_+=(0,\infty)$. Fixing a unit of momentum, we use the unitary change of variables

$$
 \theta=-\log k,\qquad
 (J\psi)(\theta,y)=e^{-\theta/2}\psi(e^{-\theta},y),\qquad
 J\mathcal H_1=L^2(d\theta\,dy).
$$

[MTW §3.2](https://arxiv.org/pdf/2107.00039#page=11) uses $x^+_{\rm MTW}=u/\sqrt2$. Thus $p_-^{\rm MTW}=\sqrt2\,k$ and $f_{\rm MTW}=f/\sqrt2$, leaving the phase $fk$ unchanged. The logarithmic scale factor $h$ is unchanged as well.

### 2.2 Phases and shifts

In the $\theta$ representation, define the one-particle unitaries by

$$
 (T_f\xi)(\theta,y)=e^{if(y)e^{-\theta}}\xi(\theta,y),\qquad
 (S_h\xi)(\theta,y)=\xi(\theta-h(y),y) \tag{2}
$$

The first multiplies by a phase of modulus $1$ and the second translates at each $y$. Negating the label gives the inverse in each case. Strong continuity of $s\mapsto T_{sf}$ and $t\mapsto S_{th}$ follows from strong continuity on each fibre and dominated convergence, since the squared norm of each fibrewise difference is bounded by $4\|\xi(\cdot,y)\|_2^2$. Conjugation by $S_{th}$ replaces $e^{-\theta}$ with $e^{-(\theta-th)}$, so

$$
 S_{th}T_{sf}S_{th}^*=T_{s e^{th}f}. \tag{3}
$$

### 2.3 Maximal domains of the Stone generators

Write $T_{sf}=e^{isp_f}$ and $S_{th}=e^{itd_h}$. For the $\theta$ variable, take the Fourier transform $\mathcal F_\theta$ with kernel $e^{-iq\theta}/\sqrt{2\pi}$. Writing $M_b$ for multiplication by $b$, we have

$$
 p_f=M_{fe^{-\theta}},\qquad
 d_h=\mathcal F_\theta^{-1}M_{-qh}\mathcal F_\theta .
$$

The domain of each multiplication operator consists of all vectors for which the product lies in $L^2$. Both generators are self-adjoint. On smooth, compactly supported wave packets, $d_h=ih\partial_\theta$. No differentiability is required on fibres where $h=0$.

**Dependence on the measure.** In the $dk\,dy$ representation we have $(J^{-1}S_{th}J\psi)(k,y)=e^{th(y)/2}\psi(e^{th(y)}k,y)$. The square of the prefactor, $e^{th}$, cancels the Jacobian of the substitution. Differentiating at $t=0$ gives the generator $-ih(k\partial_k+\tfrac12)$ that reappears in §5.

<!-- page -->

## 3. Second quantization and commutation relations

### 3.1 Vacuum and finite-particle core

Pass to symmetric Fock space $\mathcal H=\Gamma_+(\mathcal H_1)$. The unitary $\Gamma_+(W)$ acts on the $N$-particle sector as $W^{\otimes N}$ and fixes the vacuum $\Omega$. Strong continuity on finite-particle vectors follows from the tensor product construction and extends to the whole space by unitarity and density. Thus

$$
\begin{aligned}
 U_f(s)&=\Gamma_+(T_{sf}), &G_f&=d\Gamma(p_f),\\
 V_h(t)&=\Gamma_+(S_{th}), &D(h)&=d\Gamma(d_h).
\end{aligned}
$$

Here $d\Gamma(b)$ is the direct sum of the self-adjoint realizations of the sum of $b$ over particles in each sector. Its domain consists of vectors whose components lie in the respective sector domains and whose images have square-summable norms. Both generators annihilate the vacuum. Take the common domain

$$
 \mathcal D_0=\mathbb C\Omega\ \oplus\
 \bigoplus_{N\ge1}^{\rm alg}
 C_{c,\rm sym}^\infty\big((\mathbb R_\theta\times\mathbb R^n)^N\big).
$$

This space is dense. The phase multiplication and shift in (2) preserve smoothness and compact support, as do the generators. Thus $\mathcal D_0$ is invariant under both groups and their generators.

**Core property.** Let $B$ be either self-adjoint generator. For the restriction $B|_{\mathcal D_0}$, choose a deficiency vector $\eta$ and differentiate $\langle\eta,e^{itB}\psi\rangle$. For $\psi\in\mathcal D_0$, invariance implies that the derivative equals the original function times $\pm1$, depending on the deficiency space. The only solution bounded on the entire real line is zero. Evaluating at $t=0$ and using density gives $\eta=0$, so both deficiency spaces vanish.

### 3.2 Signs and strong commutativity

On the one-particle core the product rule gives $[ih\partial_\theta,fe^{-\theta}]=-ihfe^{-\theta}$. Terms acting on different particles commute, so summation over particles yields

$$
 \boxed{[D(h),G_f]=-iG_{hf},\quad
 [D(h),D(\ell)]=[G_f,G_g]=0.} \tag{4}
$$

Generators within each family also commute strongly, since the corresponding unitary groups commute exactly in (2). The mixed conjugation relation in (1) follows from (3) and $\Gamma_+(W_1W_2)=\Gamma_+(W_1)\Gamma_+(W_2)$. No extra phase arises, and (4) has no central term in this representation.

We have $G_f\ge0$ if and only if $f\ge0$. A one-particle wave packet supported in a region of negativity proves necessity. If $h\ne0$, then $-qh$ is unbounded in both directions, so $D(h)$ is neither bounded above nor bounded below.

<!-- page -->

## 4. Transport of cut algebras

### 4.1 From one-particle subspaces to local algebras

Let $N_A=\{x^-=0,\ u>A(y)\}$ and let $H(N_A)$ be the corresponding closed real one-particle subspace of the free field. Write $N_A''$ for the causal completion in spacetime. [MTW, Proposition 3.10](https://arxiv.org/pdf/2107.00039#page=16) gives the geometric action of (2), and [Theorem 3.12](https://arxiv.org/pdf/2107.00039#page=18) gives the second equality for continuous cuts.

$$
 T_f S_h H(N_A)=H(N_{f+e^h A}),\qquad H(N_A)=H(N_A'').
$$

Let $R(H)$ be the von Neumann algebra generated by the Weyl operators of $H$. Combining $\Gamma_+(W)R(H)\Gamma_+(W)^*=R(WH)$ with $\mathcal A_A=R(H(N_A''))$ gives

$$
 \mathcal U(h,f)\mathcal A_A\mathcal U(h,f)^*=\mathcal A_{f+e^h A},
 \qquad \mathcal U(h,f)=\Gamma_+(T_fS_h). \tag{5}
$$

This proves the transport law in (1). For $A=0$, the group $V_h(t)$ preserves the wedge algebra and the vacuum. Here “local” refers to the transverse dependence of the scale factor. We make no claim that the implementing unitaries belong to the wedge algebra or act geometrically on arbitrary double cones in spacetime.

There is also a check using smeared fields. Write $g(u,y)=(e^{h(y)}u+f(y),y)$. For a real test function $F$, the current $j(F)$ in §5 creates the one-particle wave packet $\xi_F=i\sqrt{k/(4\pi)}\int e^{iku}F(u,y)\,du$ from the vacuum. Changing the integration variable $u$ gives $J^{-1}T_fS_hJ\,\xi_F=\xi_{F\circ g^{-1}}$, which transports the support by $g$.

### 4.2 Recovering the common boost

The shift for constant $h=\mathbf1$ is the usual boost. [MTW, Eq. (12)](https://arxiv.org/pdf/2107.00039#page=13) and the Bisognano–Wichmann property give $V_{\mathbf1}(t)=\Delta_0^{-it/(2\pi)}$. Hence $D(\mathbf1)=K_0$. Since $T_{s\mathbf1}$ implements rigid translation of $u$, we also have $G_{\mathbf1}=P_+$.

Equation (5) and vacuum invariance give $\Delta_A^{it}=U_A(1)\Delta_0^{it}U_A(1)^*$. For $r>0$, set $M_A(r)=\Delta_A^{-i\log r/(2\pi)}$. Equation (3) then gives

$$
\begin{aligned}
 M_A(r)&=U_A(1-r)V_{\mathbf1}(\log r),\\
 M_{A+f}(r)M_A(r)^*&=U_f(1-r),\\
 M_A(r)\mathcal A_B M_A(r)^*&=\mathcal A_{A+r(B-A)} .
\end{aligned} \tag{6}
$$

Differentiate the first identity at $\log r=0$. Since $U_A(1)$ preserves $\mathcal D_0$, the same core works for $K_A=U_A(1)K_0U_A(1)^*$. We obtain

$$
 K_A=\overline{(K_0-G_A)|_{\mathcal D_0}}
$$

The sign agrees with [MTW, Theorem 4.3, Eq. (19)](https://arxiv.org/pdf/2107.00039#page=20). Equation (6) remains valid when $f\ge0$ vanishes on part of the transverse space. This argument avoids applying their Corollary 4.4, which assumes a strict inequality, to that case.

<!-- page -->

## 5. Two moments of the stress tensor

### 5.1 Definition of the integrals

Return to the $dk\,dy$ representation. Each wave packet in $\mathcal D_0$ has compact support away from $k=0$ in every particle variable. For $\Phi,\Psi\in\mathcal D_0$, first take matrix elements of the vacuum-normal-ordered product in the bulk, then restrict to $x^-=0$ and integrate. For $a=0,1$ and $w\in\mathscr F$, define

$$
 Q_a(w;\Phi,\Psi)=\int d^ny\,w(y)\int_{\mathbb R}du\,u^a
 \langle\Phi,T_{uu}(u,0,y)\Psi\rangle .
$$

The canonical term is $T_{uu}={:}j^2{:}$ with $j=\partial_u\phi$. In the convention $[a(k,y),a^\dagger(q,z)]=\delta(k-q)\delta^{(n)}(y-z)$, we have

$$
 j(u,y)=i\int_0^\infty\sqrt{\frac{k}{4\pi}}\,
 \big[a^\dagger(k,y)e^{iku}-a(k,y)e^{-iku}\big]\,dk .
$$

This is distributional notation. The undifferentiated field $\phi$ contains a factor $1/\sqrt{k}$, leading to a logarithmic divergence near zero for general null-plane test functions. In matrix elements on the core, setting transverse positions equal amounts to restricting smooth wave packets to the diagonal. Integration by parts in momentum gives rapid decay in $u$, and the transverse support is compact.

### 5.2 The factor of $1/2$ from the derivative of the delta function

The mixed term $a^\dagger(k,y)a(q,y)$ has coefficient $\sqrt{kq}\,e^{i(k-q)u}/(2\pi)$. Integrating over the full line gives the respective kernels

$$
 \sqrt{kq}\,\delta(k-q),\qquad -i\sqrt{kq}\,\delta'(k-q).
$$

Since $\int\delta'(k-q)F(q)\,dq=F'(k)$, the derivative of $\sqrt q$ also contributes to the first moment. The one-particle operators are $kf$ and $-ih(k\partial_k+\tfrac12)$. The map $J$ takes the latter to $ih\partial_\theta$. Pair creation and annihilation terms vanish because their integrated kernels are supported on $k+q=0$. The improvement term $-\zeta\partial_u^2{:}\phi^2{:}$ also drops out after two integrations by parts. Thus

$$
 \boxed{Q_0(f;\Phi,\Psi)=\langle\Phi,G_f\Psi\rangle,\quad
 Q_1(h;\Phi,\Psi)=\langle\Phi,D(h)\Psi\rangle.} \tag{7}
$$

Moving the cut to $A$ shifts the origin of the first moment to $A(y)$. Subtracting the two identities in (7) gives the matrix elements of the full modular generator of §4.

$$
 \langle\Phi,K_A\Psi\rangle
 =\int d^ny\int_{\mathbb R}du\,\big(u-A(y)\big)
 \langle\Phi,T_{uu}(u,0,y)\Psi\rangle .
$$

**Scope of the identities.** The closures of the operators representing these forms on the core are the generators of §3. These identities concern neither half-line integrals nor strong convergence of local cutoffs. For example, smearing the canonical term with a nonzero smooth, compactly supported function $\chi(u)w(y)$ produces a vacuum-to-two-particle kernel proportional to $\sqrt{kq}\,\widehat\chi(k+q)w(y)\delta^{(n)}(y-z)$. For $n\ge1$ this is not square integrable. The crucial point is that the full-line weights $1,u$ eliminate this pair creation term on the core.

<!-- page -->

## 6. The extended Lie algebra and its scope

### 6.1 Group law and exponentiation

The space $\mathscr F$ is closed under multiplication and $h\mapsto e^h$ because each function is constant outside a compact set. By (3), $\mathcal U(h,f)$ is a unitary representation of the group with operations

$$
 (h,f)(\ell,g)=(h+\ell,\, f+e^h g),\qquad
 (h,f)^{-1}=(-h,-e^{-h}f).
$$

With the uniform norm on each component, the group operations are continuous and the representation is strongly continuous. For the latter, apply the fibrewise dominated convergence argument of §2 to convergent sequences. In terms of the skew-adjoint generators $iD(h)+iG_f$, the real Lie bracket is

$$
 [(h,f),(\ell,g)]=(0,hg-\ell f).
$$

The exponential curve is $\mathcal U(th,b_t)$ with $b_t=f\int_0^t e^{rh}\,dr$. At points where $h=0$, this gives $b_t=tf$. The group law and differentiation on $\mathcal D_0$ show that its Stone generator is the closure of $(D(h)+G_f)|_{\mathcal D_0}$. The invariance argument of §3 again proves the core property.

### 6.2 Relation to the original Lie algebra

Since $k>0$ on the one-particle space, $G_f=0$ implies $f=0$. Moreover, if $D(h)+G_f=0$, taking the commutator with $G_{\mathbf1}$ gives $G_h=0$ and hence $h=f=0$. This yields a faithful representation, with coefficients in $\mathscr F$, of the affine current Lie algebra $\mathscr F\otimes\mathfrak{aff}(1)$.

If $D(h)=\alpha K_0+G_f$, the same commutator gives $G_h=\alpha G_{\mathbf1}$ and hence $h=\alpha\mathbf1$. In the free field, going beyond the limitation of Generator I therefore requires additional generators.

### 6.3 Measurable scale factors and interacting theories

The shift in (2) and its Stone generator exist for every real measurable $h$ finite almost everywhere. For example, if $h(y)=|y|^{-n}$ with value $0$ at the origin, then $h\partial_\theta\xi$ need not be square integrable for a smooth wave packet. Neither the common core in (4) nor the result for continuous cuts in (5) follows automatically.

The free-field construction uses the decomposition of the one-particle space by transverse position, vacuum-preserving second quantization, and the identification of null-plane subspaces with those of their causal completions. In a general interacting theory the commutation relations of Generator I alone provide neither the unitaries implementing local dilations nor the domain in (7). We leave the extension to general interacting theories open.

<!-- page -->

## Appendix. Partitioning the transverse space

The indicator of a measurable set $E\subset\mathbb R^n$ in place of a smooth cutoff gives another interpretation of local dilations. Assume that $E$ and its complement both have positive measure. Let $H_+$ be the closed real half-line subspace of [MTW, Eq. (17)](https://arxiv.org/pdf/2107.00039#page=17) and restrict the transverse direct integral to $E$.

$$
 \mathcal H_{1,E}=L^2(\mathbb R_\theta\times E),\quad
 H_E=\int_E^{\oplus_{\mathbb R}} H_+\,dy,\quad
 \mathcal M_E=R(H_E)\ \text{on }\mathcal F_E=\Gamma_+(\mathcal H_{1,E}).
$$

The direct integral inherits the standardness of $H_+$. The exponential law for Fock space and the Weyl relations give $\mathcal H=\mathcal F_E\otimes\mathcal F_{E^c}$, $\Omega=\Omega_E\otimes\Omega_{E^c}$ and $\mathcal A_0=\mathcal M_E\,\bar\otimes\,\mathcal M_{E^c}$. On each factor the modular action is the uniform boost on the corresponding fibres. Thus

$$
 D(\mathbf1_E)=\left(-\frac{1}{2\pi}\log\Delta_{\mathcal M_E,\Omega_E}\right)\otimes I,
 \qquad V_{\mathbf1}(t)=V_{\mathbf1_E}(t)V_{\mathbf1_{E^c}}(t).
$$

First define the modular operator on $\mathcal F_E$. On the full space, acting on the vacuum with $\mathcal M_E\otimes I$ cannot create particles in the complementary factor, so the vacuum is not cyclic. Moreover, a positive-measure set $E$ with empty interior cannot support a nonzero smooth function. This explains the measurable direct integral in the definition of $H_E$. The argument uses a partition into two regions without assuming a tensor product of pointwise algebras.

## References and attribution

- **V. Morinelli, Y. Tanimoto, B. Wegener**, [Modular operator for null plane algebras in free fields](https://arxiv.org/pdf/2107.00039), Commun. Math. Phys. 395 (2022), 331–363. Proposition 2.4, Eqs. (12), (15)–(17), Proposition 3.10 and Theorems 3.12, 4.3. The discussion after Corollary 4.4 leaves the formulation of the stress-tensor integral open. Section 5 of this note computes the specified matrix elements.
- **C. Dappiaggi, V. Moretti, N. Pinamonti**, [Cosmological horizons and reconstruction of quantum field theories](https://arxiv.org/pdf/0712.1770#page=14), Eqs. (24)–(25). An analogous affine action and second quantization on cosmological horizons, with a different cross section and conventions.
- **A. C. Wall**, [A proof of the generalized second law for rapidly changing fields and arbitrary horizon slices](https://arxiv.org/pdf/1105.3445#page=30), Eqs. (87)–(88). The distinction between full-line moments and half-line quantities.
- **B. Freivogel, H. Stoffels**, [On the positivity of light-ray operators](https://arxiv.org/pdf/2501.08386#page=4), §2.1. Comparison of the free-field mode expansion and improvement term. We do not apply their conclusions for even moments to the first moment.
