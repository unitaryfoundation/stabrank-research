# Referee 44: report on route 39 (weak single-flat Nikolskii)

**Status (2026-09-27): DONE; see Hand-back at the end.** No counterexample to any displayed inequality. Lemma 2.1, Lemma 2.2, Thm 2.3 (both parts), Cor 2.4, Lemma 3.1, Cors 3.2–3.4, Thm 4.1, Cor 4.2, Lemmas 6.1, 6.2, Cor 6.3, Remark 7.3: **Correct**. Fixes needed only in commentary: Remark 5.3 ("§3–4 do not apply" is false; the "general creeping chains" sentence is unproved), §5.2 ("no other tool applies on $Z$" contradicts 39's own Lemma 2.1), and the (C1\*) closure claim after Cor 2.4 (it inherits 38's scope corrections to 33).

Sources read: 00-brief, 39 (all), 04 (all), 06 (all), 03 §0–1 and §6–7, 09 (all), 33 (all), 38 (all). Verdict scale: Correct / Correct after fixes / Gap / Wrong.

---

## 1. Lemma 2.1 (averaged local quadrature): **Correct**

I checked each step against Lemma 1.1.

- **Lemma 1.1 first.** $\langle a,v\rangle=v(x)$ for all $v\in V$ means $a-\delta_x\in V^\perp$. The minimum-norm point of $\delta_x+V^\perp$ is $P_V\delta_x$, with norm$^2$ $c_V(x)$. So every feasible $a$ certifies $c_V(x)\le\lVert a\rVert^2$. ✓
- **Local certificate.** $a_S:=P_{V\vert_S}\delta_x$ in $\ell^2(S)$, extended by $0$. For $v\in V$, $v\vert_S\in V\vert_S$, so $\langle a_S,v\rangle=\langle P_{V\vert_S}\delta_x,v\vert_S\rangle=\langle\delta_x,v\vert_S\rangle=v(x)$, using $x\in S$. ✓
- **Diagonal value.** $a_S(x)=\langle\delta_x,P\delta_x\rangle=\lVert P\delta_x\rVert^2=\gamma_S$, and $\lVert a_S\rVert^2=\gamma_S$. ✓ Here $\gamma_S=\sup_v\lvert v(x)\rvert^2/\sum_{y\in S}\lvert v(y)\rvert^2$, as in Lemma 1.2. The degenerate case $V\vert_S=0$ gives $a_S=0$ and forces $v(x)=0$ on $V$, so the constraint still holds.
- **Averaging.** The constraint is affine in $a$ and the weights are real, so $a=\mathbb E_\mu a_S$ is feasible. ✓
- **Norm.** $a(x)=\mathbb E\gamma_S$ because every $S$ contains $x$. For $y\ne x$, $a(y)=\mathbb E[\mathbf 1_{y\in S}a_S(y)]$, and Cauchy–Schwarz gives $\lvert a(y)\rvert^2\le\Pr[y\in S]\,\mathbb E\lvert a_S(y)\rvert^2$. Summing over $y\ne x$ gives $\le p\,\mathbb E(\lVert a_S\rVert^2-\lvert a_S(x)\rvert^2)=p\,\mathbb E(\gamma_S-\gamma_S^2)$. ✓

**Sanity tests.**
- $V=L^2(A)$: every $\gamma_S=1$, and the bound is $1+0=1$. Tight.
- $V=$ constants on a $d$-flat, $S$ random $h$-flats through $x$: $\gamma_S=2^{-h}$, and the bound is $\approx2^{-2h}+2^{-d}$. This is $\ge2^{-d}$, as it must be.
- Gadget tensored with constants ($c=N^22^{-d}$ at every $d\ge2\log_2N$): $\gamma_S=N^22^{-h}$ on the right sub-flats, and the spreading term alone already gives $2^{h-d}N^22^{-h}=N^22^{-d}$. So the inequality is tight up to the square term on this family, a good sign.

**Credit.** 03 Prop 7.2(4) (isotropic subspace family) is the special case where every $V\vert_S$ is a span of $\le N$ characters. 39's lemma is the right general form, because it needs no structure of $V\vert_S$ beyond a bound on $\gamma_S$. Worth one sentence in 39.

## 2. Lemma 2.2 (doubling) and Theorem 2.3 (bootstrapping): **Correct**

**Lemma 2.2.**
- Monotonicity: Lemma 1.2 with $S$ an $h$-subflat through $x$. The restriction of a Clifford phase to a subflat is a Clifford phase in intrinsic coordinates (06 §1, 09 §4). ✓
- $S=x+K$ with $K$ uniform among $h$-dimensional linear subspaces: $\Pr[y-x\in K]=(2^h-1)/(2^d-1)\le2^{h-d}$, because $2^d(2^h-1)\le2^h(2^d-1)$. ✓
- $g\mapsto g^2+pg$ is increasing on $[0,1]$ and $\mathbb E\gamma_S\le\Gamma_N(h)$, so $\Gamma_N(d)\le\Gamma_N(h)^2+2^{h-d}\Gamma_N(h)$. ✓

**Theorem 2.3(1).** Claim $\theta_k:=\Gamma_N(2^kh_0)\le\tfrac124^{-2^k}$.
- $k=0$: $\tfrac12\cdot\tfrac14=\tfrac18$. ✓
- Step: $\theta_{k+1}\le\theta_k(\theta_k+2^{-2^kh_0})$. The bracket is $\le4^{-2^k}$ iff $2^{-2^kh_0}\le2^{-2^{k+1}-1}$, i.e. $2^kh_0\ge2^{k+1}+1$. At $h_0=3$ this reads $2^k\ge1$. ✓
- Interpolation: for $2^kh_0\le d<2^{k+1}h_0$, $\Gamma_N(d)\le\theta_k\le\tfrac122^{-2^{k+1}}<\tfrac122^{-d/h_0}$. ✓

**Theorem 2.3(2).**
- $\theta_{k+1}\le\theta_k^2+\epsilon_k\theta_k\le\theta_k^2+\epsilon_k$ with $\epsilon_k=2^{-2^kh_0}\le2^{-h_0}\le\eta/4\le\eta_k/4$, the last step by induction ($\eta_k\ge\eta$). ✓
- For $\eta_k\le\tfrac12$: $1-2\eta_k+\eta_k^2+\eta_k/4\le1-\tfrac54\eta_k$. ✓ If $\eta_0>\tfrac12$ already, then $K=0$.
- $\theta_{K+1}\le\tfrac14+2^{-5}=\tfrac9{32}$ (using $h_0\ge5$), and $\theta_{K+2}\le\tfrac{81}{1024}+\tfrac{32}{1024}=\tfrac{113}{1024}<\tfrac18$. ✓ The true spreading term there is $2^{-10}$, so there is room to spare.
- $\log_{5/4}2=0.6931/0.2231=3.106<3.11$ ✓, and $2\eta\le1$ makes the exponent monotone. $h_1=2^{K+2}h_0\le8h_0(2\eta)^{-3.11}$, so 39's constant $16$ can be $8$ (cosmetic).

**Consistency with known lower bounds.** (Characters: $\Gamma_N(d)\ge\min(1,N2^{-d})$. Gadget $\otimes$ constants: $\Gamma_N(d)\ge\min(1,N^22^{-d})$ for $N$ a power of $2$.)
- The hypothesis $\Gamma_N(h_0)\le\tfrac18$ forces $h_0\ge2\log_2N+3$.
- Then $\tfrac122^{-d/h_0}\ge N^22^{-d}$ for all $d\ge h_0$. So the conclusion never contradicts a known family. ✓

**Wording fixes in the Conj 2.5 status list.**
1. "Conj 2.5 $\Leftrightarrow$ super-weak form $\Gamma_N(d)\le2^{-d/\mathrm{polylog}N}$": the literal super-weak form is false for $d\le2\log_2N$, where $\Gamma_N(d)=1$ (gadget). State it for $d\ge h_0$, or as $\Gamma_N(d)\le\tfrac122^{-d/h_0}$ for $d\ge h_0$, which is what Thm 2.3 gives. Then both directions are correct (the converse takes $d=3h_0$).
2. "Needs $h_0\ge2\log_2N$": correct. The gadget tensored with constants sharpens it to $h_0\ge2\log_2N+3$.
3. "Implied by the weak form with $h_0=(a\log_2N+3)/\epsilon$" and "implied by 04 Conj 3.2": ✓.
4. "Equivalent to $\le1-1/(C\log^CN)$ up to changing $C$": ✓. The side condition $2^{-h_0}\le\eta/4$ holds for $h_0=C\log^CN$ and $N\ge2$, $C\ge2$.
5. "Dual form": correct via 03 Prop 7.1, with "nondegenerate" read for the symmetric non-alternating form $\beta$ (09 §7 fix). Note that the class excludes the target itself: $\ket+^{\otimes h}$ has $\beta=0$.

## 3. Corollary 2.4 (layer consequence): **Correct**; the closure sentence after it is **overstated**

**(1) Single flat.**
- 04 Lemma 4.1 (Correct per 06 §3) gives $\binom nk\mathrm{cap}\le\min(D(d),\gamma D(d)^2)$ with the same counting-norm $c_V$. ✓
- $T$ is well defined and $T=O(kh_0\log(kh_0))$. ✓
- For $d>T\ge h_0$: $d/h_0\ge2k\log_2(d+1)$, so $\gamma D(d)^2\le\tfrac122^{-d/h_0}(d+1)^{2k}\le\tfrac12$. ✓
- For $d\le T$: $D(d)\le(d+1)^k\le(T+1)^k$ (06 §4 checks $D(d)\le(d+1)^k$). ✓

**(2) Single hull.** 33 Prop 5.3 (Correct per 38): $\mathbf 1_{B_j}$ expands into $2^{c_j}$ characters, so $V$ lies in a span of $\le N2^c$ Clifford phases on the hull. Point capture is monotone, and 04 Lemma 4.1 applies on the hull. ✓ Implicitly the hypothesis is $\Gamma_{N2^c}(h_0(N2^c))\le\tfrac18$; say so.

**The sentence "this closes every (C1\*) configuration listed in 33 (up to the cell-count clause of 33 Conj 6.1)", and Hand-back item 2.** 38 corrected the same claim in 33 ("Conj 3.2 closes all of (C1\*) as catalogued": Overstated). Under Conj 2.5 the correct statement is:
- mixed chains: closed;
- hub clusters of excess $O(\log M)$: closed;
- loops: closed only given 28's loop dichotomy, which is a Sketch (32, 38);
- grouped outside directions: need the hub-recursion termination, which is open.

38 also showed that the Example 1.1 hub cell is a splitting artifact: the whole configuration is closed for any phases by peeling (33 Prop 1.3 and 38's addition). So 39 §7.1's "Open: adversarial phases" is open only as a Nikolskii test case. It is not an open (C1\*) configuration.

---

## 4. Lemma 3.1 and Corollaries 3.2–3.4: **Correct**

**Lemma 3.1.**
- *Restriction and twist.* Lemma 1.2 applies to $E=x+K$, and Lemma 1.3 applies to multiplication by $\bar g$. ✓
- *Existence of $g$.* $\prod_si^{\Phi_{ss}y_s}\prod_{s<t}(-1)^{\Phi_{st}y_sy_t}$ has $D_hg(y)=c_h(-1)^{\Phi(h,y)}$. Same computation as 06 §2. ✓
- *Forms add.* $D_h(\bar g\omega)=\overline{D_hg}\,D_h\omega$, and $\beta_{\bar g}=\beta_g$ (conjugation only changes $c_h$). So the form of $\bar g\omega_j\vert_E$ is $(\beta_j+\Phi)\vert_K=(\beta_j-\Phi)\vert_K$ over $\F_2$. ✓
- *Fourier support.* For a Clifford phase $r$ of rank $\rho$ on $\F_2^\kappa$: $\lvert\hat r(\chi)\rvert^2=\mathbb E_h\chi(h)\mathbb E_yD_hr(y)=2^{-\kappa}\sum_{h\in\mathrm{rad}}c_h\chi(h)$.
  - The cocycle identity makes $c$ a $\pm1$ character on the radical ($c_h^2=c_{2h}=1$).
  - So $\lvert\hat r(\chi)\rvert^2\in\{0,2^{-\rho}\}$, and by Parseval exactly $2^\rho$ values are nonzero. ✓
- *Final step.* A span of $\lvert F\rvert$ characters has point capture exactly $\lvert F\rvert2^{-\kappa}$. ✓

**Cor 3.2.** $K=\vec A$ and $\Phi=\beta_{\omega_0}$. ✓ It is stated with a *radius* about an arbitrary centre $\omega_0$. This matters for Remark 5.3 (see §7 below).

**Cor 3.3.** Checked in detail.
- The conditions on $k_i$ are $\delta_s(k_{i'},k_i)=0$ ($i'<i$) and $\delta_s(k_i,k_i)=0$ for $s\le t$: $ti$ linear equations. The diagonal map $k\mapsto\sum_a\delta_{aa}k_a$ is linear. ✓
- $K_{i-1}\subseteq L_i$ because $K_{i-1}$ is already totally isotropic. ✓
- $\dim L_i\ge d-ti\ge i>\dim K_{i-1}$ whenever $d\ge(t+1)i$. ✓
- So $\kappa=\lfloor d/(t+1)\rfloor$ steps succeed. The span is totally isotropic for every $\delta_s$ by bilinearity, and hence for every $\beta_j-\beta_1$. ✓
- With $\Phi=\beta_1\vert_K$ all ranks vanish, so $c\le N2^{-\kappa}$. ✓

"Linear parts are free" is right in the precise sense that $\beta$ sees only $a_s\bmod2$. A $\Z_4$ character with an *odd* coefficient contributes to the diagonal of $\beta$ and is counted. 39 says exactly this.

**Cor 3.4.** On $E$, $\mathbf 1_{B_j}\vert_E$ is empty or the indicator of a subflat of codimension $\le c_j$. So it is a signed combination of $\le2^{c_j}$ characters. Multiplying by characters translates the Fourier support and leaves the form unchanged. ✓ Hence the bounds of Lemma 3.1 and Cors 3.2–3.3 hold with $\sum_j2^{c_j}$ in place of $N$. ✓

**Adversarial check (gadget).** Take $h=2t$ and the $2^t$ tensor products of $\{1,g\}$, with $g=(-1)^{y_1+y_2+y_1y_2}$ on each pair.
- The difference span has $t=h/2$.
- Cor 3.3 gives $2^{h/2}2^{-\lfloor h/(h/2+1)\rfloor}=2^{h/2-1}\ge1$.
- This is consistent with $c=1$.

---

## 5. Theorem 4.1 (rank clusters) and Corollary 4.2 (window criterion): **Correct**

**Thm 4.1.**
- *Inclusion.* $\bar\omega_\alpha\omega_j$ ($j\in C_\alpha$) has Fourier support of size $2^{\mathrm{rd}}\le2^{\rho_\alpha}$. So $V\subseteq W=\sum_\alpha\omega_\alpha\mathrm{span}(F_\alpha)$ with $\lvert F_\alpha\rvert\le n_\alpha2^{\rho_\alpha}$. ✓
- *Closure.* $\bar\omega_\alpha\omega_\beta$ is again a Clifford phase: $-Q$ is of the same type, because $-2b\equiv2b\pmod4$. ✓
- *Orthonormality.* Within a cluster the vectors $2^{-d/2}\omega_\alpha\chi$ are orthonormal. Across clusters, $\lvert\langle e_{\alpha\chi},e_{\beta\chi'}\rangle\rvert=\lvert\widehat{\bar\omega_\alpha\omega_\beta}(\chi\chi')\rvert\le2^{-r_{\alpha\beta}/2}$ (standing facts). ✓
- *Frobenius bound.* The sum over ordered pairs $\alpha\ne\beta$ counts both off-diagonal blocks, which is correct for $\lVert E\rVert_F^2$. $\lVert E\rVert_F^2\le\tfrac14$ gives $G\succeq\tfrac12I$. This also shows that the $e_{\alpha\chi}$ are linearly independent, so $c_W(x)=b^*G^{-1}b$ applies. ✓
- *Conclusion.* $\lVert b\rVert^2=2^{-d}\sum_\alpha\lvert F_\alpha\rvert$, and $c_V\le c_W$. ✓
- *Mixed radii.* The remark on mixed radii is right: a singleton against a radius-$\rho_\beta$ cluster costs $n_\beta2^{\rho_\beta-r}$.

**Cor 4.2.**
- *Case 1: the window reaches $d$.* Every pairwise distance is $\le\rho$ (ranks are $\le d$). Cor 3.2 with $\omega_0=\omega_1$ gives $N2^{\rho-d}\le N2^{-\epsilon d}$. ✓
- *Case 2: otherwise.* Rank is subadditive, so $\mathrm{rd}(a,c)\le2\rho$, and $2\rho$ lies inside the forbidden window. Hence $\mathrm{rd}(a,c)\le\rho$ and the relation is transitive. ✓
- *Arithmetic.* $\sum_{\alpha\ne\beta}n_\alpha n_\beta2^{2\rho-r}<N^22^{-2\log_2N-2}=\tfrac14$, which gives $c\le2N2^{\rho-d}$. ✓

**Residual description after §4.** The list is labelled Proved and consists of *necessary* conditions, and each one is correct. It omits one necessary condition that 39 itself uses later: escaping Cor 3.2 needs **rank radius** (not diameter) $>(1-\epsilon)d$, up to $O(\log N)$. Add it. It is exactly what disqualifies the path of Remark 5.3 (next section).

---

## 6. Section 5 routes

**5.1 Gram / $\lambda_{\min}$. Correct.**
- "$\lambda_{\min}$ is not a function of $V$; it is $0$ for $N>\dim V$" is a valid refutation of the *fixed spanning set* version.
- The weighted-Gershgorin special case is right: row sums $\le\tfrac12$ give $G\succeq\tfrac12I$ and $c\le2N2^{-d}$. Pairs with zero overlap may be skipped, because Gershgorin uses actual entries.
- The route-13 family is cited, not re-derived, and 39 says so. Fine.

**5.2 Iterated Warning. First claim Correct; second claim Wrong as stated.**
- *Correct.* On $Z_J$, the Warning fibre of the remaining phases through $x$ is $Z_J\cap Z_{J^c}=Z_{[N]}$, the global fibre. Its size bound comes from the same degree count. So iterating Warning is Warning. ✓
- *Wrong as stated.* "$Z$ is not a flat, so no other tool applies on it" contradicts 39's own Lemmas 1.2 and 2.1, which allow arbitrary sets $S\ni x$ (39's Next step 1 even proposes Warning fibres as $S$). Relabel as "no *flat-based* tool (§3–4) applies on $Z$". That is a Sketch, not Proved.
- *Hybrid sentence.* Making a rank-$\rho$ phase constant on a flat through $x$ costs at most $\rho+1$ codimensions (radical, then one character). A maximal totally isotropic subspace can be cheaper, about $\lceil\rho/2\rceil+1$. So "pays $\mathrm{rk}+1$" is an upper bound on the cost. The conclusion (at most a factor $3$ over Warning in the exponent) only uses cost $\ge1$ per non-constant phase, so it stands.

**5.4, 5.5.** Labelled Sketch, and the reasoning is sound.
- 5.4 cosine bound: the cross block has entries $\le2^{-r/2}$, so Frobenius gives $2^{-r/2}(\lvert F_\alpha\rvert\lvert F_\beta\rvert)^{1/2}$. ✓
- 5.5: the list of restriction-closed classes (groups, Warning, low form-span) is right.
  - Cor 3.2 is also restriction-closed: the radius does not grow. But its bound $N2^{\rho-h}$ worsens as $h$ drops, so it gives no scale-free base.
  - Post-R5 is not restriction-closed (06 §6), as 39 says.

**Remark 5.3 (paths). Computation Correct; two claims Wrong or unproved.**
- *Correct.*
  - $\bar\omega_j\omega_l=i^{y_{j+1}+\dots+y_l}$ has diagonal form of rank $l-j$. ✓
  - $G_{jl}=((1+i)/2)^{l-j}$ for $j<l$, and its conjugate for $j>l$. ✓
  - The symbol is the Poisson kernel $\mathrm{Re}\frac{1+ze^{i\theta}}{1-ze^{i\theta}}\ge\frac{1-\lvert z\rvert}{1+\lvert z\rvert}$ with $\lvert z\rvert=2^{-1/2}$. Finite Toeplitz sections have spectrum inside the symbol's range, so $\lambda_{\min}\ge0.1716$ and $c_V\le5.83\,N2^{-d}\le6N2^{-d}$. ✓
- *Wrong: "rank-diameter $d-1$, so §3–4 do not apply".* Cor 3.2 uses a *radius* about any Clifford centre. Take $\omega_0=\omega_m$ with $m=\lceil d/2\rceil$. Then $\mathrm{rd}(\omega_j,\omega_0)=\lvert j-m\rvert\le\lfloor d/2\rfloor$, and Cor 3.2 gives $c_V\le d\,2^{\lfloor d/2\rfloor-d}$: the weak form with $a=1$, $\epsilon\approx\tfrac12$. So the path is **not** in the residual. The Markov bound is sharper, but it is not needed to exclude the path.
- *Unproved: the "In general" sentence.* "Balls growing at rate $<2^{r/2}$ pass weighted Gershgorin after removing the first $O(1)$ scales" is unsupported, and the path itself refutes the literal version. Every interior $j$ has row sum $2\sum_{k\ge1}2^{-k/2}\approx4.83>\tfrac12$, and it is the Markov structure, not Gershgorin, that saves the path. Nothing in 39 says how to "remove scales" for a general creeping chain (for example rank-one steps $i^{\widetilde{v_j\cdot y}}$ with linearly dependent $v_j$, whose Gram is not Markov). Relabel it Conjecture. Hand-back item 4's "Rank-metric paths and creeping chains are harmless" should read "the $\Z_4$ geodesic path is harmless (also by Cor 3.2)".

---

## 7. Section 6 (2-adic structure): **Lemmas 6.1, 6.2 and Cor 6.3 Correct**

**Lemma 6.1.**
- *Normal form.* $i^{\ell}(-1)^q$ with $q=c+\sum c_sy_s+\sum b_{st}y_sy_t$ becomes $i^{Q}$ with $a_s=\ell_s+2c_s$. This uses $2(u\bmod2)\equiv2u\pmod4$. ✓
- *Factorisation.* $i^{ay}=1+(i^a-1)y$ and $(-1)^{by_sy_t}=1+((-1)^b-1)y_sy_t$ on $\{0,1\}$. ✓
- *Valuations.* $v_\pi(i-1)=v_\pi(-i-1)=1$ and $v_\pi(i^2-1)=v_\pi(-2)=2$. ✓
- *Equality case.* A term has valuation $\ge\lvert L\rvert+2\lvert E\rvert\ge\lvert L\cup V(E)\rvert$. Equality holds iff the loops are odd and the parts are vertex-disjoint (a matching plus monomers). ✓ Each extremal term is $\pi^{\lvert S\rvert}$ times a unit: $(i-1)/\pi=i$, $(-i-1)/\pi=-1$, $-2/\pi^2=i$. All units are $\equiv1\pmod\pi$. Non-extremal terms vanish mod $\pi^{\lvert S\rvert+1}$ individually. ✓
- *Permanent argument.* Over $\F_2$, $\det=\mathrm{per}$. Reversing the cycle through the least vertex lying on a cycle of length $\ge3$ is a fixed-point-free involution that preserves the weight (because $\beta$ is symmetric). The survivors are the monomer–dimer covers. ✓ The empty set gives $i^{Q(0)}\equiv1$. ✓

**Lemma 6.2.**
- *(1) Homomorphism.* Colouring the parts gives a bijection {(cover of $S$, colouring)} $\leftrightarrow$ {($X$, cover of $X$ by $\beta$-parts, cover of $S\setminus X$ by $\beta'$-parts)}. That bijection is exactly the product in $\F_2[z]/(z_s^2)$. ✓
- *Hand checks.* $\beta=\beta'=E_{11}$ gives $(1+z_1)^2=1=\mathrm{pm}(0)$. $\beta=E_{12}+E_{21}$ and $\beta'=E_{11}+E_{22}$ give $(1+z_1z_2)(1+z_1)(1+z_2)=1+z_1+z_2=\mathrm{pm}\begin{pmatrix}1&1\\1&1\end{pmatrix}$. ✓
- *(2) Injectivity.* Minors of size $1$ and $2$ recover $\beta$, because $\beta_{st}^2=\beta_{st}$. ✓
- *(3) Generators.* $\mathrm{pm}(E_{ss})=1+z_s$ and $\mathrm{pm}(E_{st}+E_{ts})=1+z_sz_t$. The latter holds because every minor of size $\ge3$ containing $s,t$ has a zero row. ✓

**Cor 6.3.**
- The span, with phases normalised to $\mu_4$-valued, has a solution over $\mathbb Q(i)$ if it has one over $\mathbb C$. ✓
- The multilinear expansion is unique, and $\delta_0=\prod(1-y_s)$. ✓
- If $\nu<0$, rescaling gives a nontrivial $\F_2$ relation among the $\mathrm{pm}(\beta_j)$, because the right side has valuation $h-\lvert S\rvert-\nu>0$. This contradicts independence. ✓
- If $\nu\ge0$, reducing mod $\pi$ kills every $S\ne[h]$. ✓

**Problem 6.4.**
- Parity: every element of $\Gamma_h$ has constant term $1$. ✓
- Upper bound $2^{\lceil h/2\rceil}$: a product of sums of group elements; cancellations only help. ✓
- $m=2$ is impossible for $h\ge3$: $g+g'=z^{[h]}$ gives $g^{-1}g'=1+g^{-1}z^{[h]}=1+z^{[h]}$, and its minors of size $\le2$ vanish. ✓
- Hence $m(3)=m(4)=4$. ✓
- Conj 6.5 is correctly labelled. The $h=6$ note is labelled Sketch; not checked.

**A small remark.** Without pm-independence, two phases already show that the pm route loses information. On $\F_2^3$, $\delta_0\ne a\omega_1+b\omega_2$: $\lvert\omega_2\rvert=1$ forces $\omega_2/\omega_1$ to be constant off $0$, and a function that is constant except at one point of $\F_2^3$ has degree $3$, so it is not a Clifford phase. The exact minimum there is $\ge3$, while Cor 6.3 speaks only about pm-independent families. This is consistent with 39's "Limits" paragraph; nothing to fix.

---

## 8. Section 7 test cases and Remark 7.3

**7.1 (hub cell).**
- *Equal quadratic parts:* $c\le(1+2p)2^{-m}$ by Cor 3.3 with $t=0$. ✓
- *Form-span $t$:* the bound is ✓. The layer-charge formula is written in terms of $m$, which is circular. It should be $(T+1)^k$, with $T$ the least value such that $m/(t+1)\ge\log_2(4p+2)+2k\log_2(m+1)$ for all $m\ge T$. That is $T=O((t+1)(\log p+k\log(tk\log p)))$. Note $t+1$, not $t$ (at $t=0$ the formula as written gives $0$).
- *Generic parts:* Correct.
  - Applied directly to the states $\omega_j\mathbf 1_{H_j}$, the overlaps are $\tfrac12\cdot2^{-r/2}$, with $r$ the rank on $H_j\cap H_{j'}$ (hence the "on each intersection" hypothesis). Row sums are then $\le2p\cdot2^{-\log_2(2p+1)-2}<\tfrac14$.
  - The stated $2(1+2p)2^{-(m-1)}$ has a spare factor $2$.
- *Open adversarial case:* see §3 above. After 38, Example 1.1 as a whole is closed for any phases, so this case is open only as a Nikolskii test.

**7.2 (Johnson ball).**
- $N'=2h$ and equal phases give $2h2^{-h}$. ✓
- Private points $\mathbf 1-e_s$: $\sum_s\lvert c_s\rvert^22^{-(h-1)}\le\lVert v\rVert^2$, and Cauchy–Schwarz gives only $c\le h$. Correctly called vacuous.

**Remark 7.3 (tensor stability): Correct**, and it extends slightly.
- $P_{V_1\otimes V_2}=P_{V_1}\otimes P_{V_2}$, and a tensor product of Clifford phases is a Clifford phase on the product flat. ✓
- *Weak form.* A mixed product $c_1c_2>(N_1N_2)^a2^{-\epsilon(d_1+d_2)}$ forces some factor to violate. This covers products of *different* bases as well, not only powers. ✓
- *Conj 2.5.* If $c_1c_2\ge\tfrac18$ then both $c_i\ge\tfrac18$. If also $d_i\le C\log^CN_i$ for both $i$, then $d_1+d_2\le C\log^C(N_1N_2)$ by superadditivity of $u\mapsto u^C$ ($C\ge1$). So a product counterexample has a counterexample factor. ✓
- *Scope.* The remark covers pure tensor families only. Unions or sums of several tensor families (for example a gadget tensor family united with a Kerdock tensor family on the same flat) are not covered. 39's wording "cannot create counterexamples by tensoring" is accurate. Its gloss "a counterexample must be a single non-product base" should read "must not be a pure tensor product of non-counterexamples".

## 9. Section 1 (spot check): **Correct**

- **Lemma 1.1:** see §1 above.
- **Leverage-score form:** ✓.
- **Lemmas 1.2 and 1.3:** ✓.
- **Lemma 1.4.**
  - (1) holds because $\sum_xc_V(x)=\mathrm{tr}P_V$. ✓
  - (2) holds because $\lVert\mathbf 1_{S_i}v\rVert^2\ge\lvert v(x)\rvert^2/e_i(x)$; summing over $i$ gives the claim. ✓
- **Remark 1.5.**
  - $\widehat{c_V}(b)=\mathrm{tr}(P_VZ^b)$. ✓
  - $P_V(y,y)=\sum_{j,l}\omega_j(y)(G^+)_{jl}\overline{\omega_l(y)}$ lies in the span of the $\bar\omega_l\omega_j$. ✓
  - The $L^\infty/L^2\Rightarrow L^\infty/L^1$ step: $\lVert f\rVert_\infty^2\le\gamma\lVert f\rVert_\infty\lVert f\rVert_1$. ✓

---

## Hand-back

**Verdicts (priority order).**

| item | verdict |
|---|---|
| Lemma 2.1 (averaged local quadrature) | **Correct.** Every step re-derived. It is tight on $L^2(A)$ and up to the square term on gadget $\otimes$ constants. It generalises 03 Prop 7.2(4); credit that. |
| Lemma 2.2 (doubling) | **Correct.** Uses $(2^h-1)/(2^d-1)\le2^{h-d}$ and the monotonicity of $g^2+pg$. |
| Thm 2.3(1) | **Correct.** The induction holds at $h_0\ge3$, and the interpolation between dyadic scales is correct. |
| Thm 2.3(2) ($1-\eta$ base) | **Correct.** $h_1\le8h_0(2\eta)^{-3.11}$, so the stated $16$ is loose. |
| Conj 2.5 status list | **Correct after wording fixes.** The super-weak form must be stated for $d\ge h_0$ (it is false for $d\le2\log_2N$). The gadget bound sharpens to $h_0\ge2\log_2N+3$. |
| Cor 2.4 (1), (2) | **Correct.** In (2), the hypothesis is at $N2^c$. |
| "(C1\*) closes under Conj 2.5" (after Cor 2.4; Hand-back item 2) | **Overstated.** This is the same correction 38 made to 33. Also needed: the loop dichotomy (Sketch) and hub-recursion termination (open). The Example 1.1 hub cell is a splitting artifact (38): the whole configuration is closed for any phases. |
| Lemma 3.1, Cors 3.2, 3.3, 3.4 | **Correct.** The greedy isotropic construction and the linearity of the diagonal map were checked. |
| Thm 4.1, Cor 4.2 | **Correct.** Add "rank radius $>(1-\epsilon)d$" to the residual's list of necessary conditions. |
| Lemmas 6.1, 6.2, Cor 6.3, Problem 6.4 facts | **Correct.** Valuations, units, the cycle-reversal involution, the colouring bijection, injectivity and $m(3)=m(4)=4$ were all checked. |
| 5.1 ($\lambda_{\min}$ on a fixed spanning set) | **Correct as a refutation.** The weighted-Gershgorin special case is Correct. |
| 5.2 (iterated Warning) | **The iteration equals Warning: Correct.** "No other tool applies on $Z$" is **Wrong as stated**: Lemmas 1.2 and 2.1 apply to any $S$. Relabel it Sketch, restricted to flat-based tools. |
| Remark 5.3 | **Markov bound Correct** ($\lambda_{\min}\ge0.1716$). "§3–4 do not apply" is **Wrong**: Cor 3.2 with the midpoint as centre gives $d2^{\lfloor d/2\rfloor-d}$. The "general creeping chains pass Gershgorin" sentence is **unproved**, and the path itself has Gershgorin row sums $\approx4.83$. Relabel it Conjecture and fix Hand-back item 4. |
| §7.1, §7.2 | **Correct.** The layer-charge formula should use $T$ and $t+1$, not $m$ and $t$. The generic-phase bound has a spare factor $2$. |
| Remark 7.3 | **Correct**, also for mixed products and for Conj 2.5 (superadditivity of $\log^C$). It does not cover unions of tensor families. |

**No counterexample** to any Proved inequality. The main new results are sound:
- the bootstrapping reduction: one constant bound at one polylog scale gives decay at every scale;
- the rank-ball, form-span and cluster class theorems;
- the $\F_2$ principal-minor homomorphism.

**Best exponent.** Unchanged, as 39 says:
- no unconditional gain beyond Warning on all single-flat families;
- $a=1$ on the class theorems;
- polylog layer amplification for all single-flat or single-hull clusters, *conditional on Conj 2.5*.

**What 39 should change.**
1. Remark 5.3: replace "§3–4 do not apply" with the Cor 3.2 midpoint bound, and relabel the general creeping-chain sentence as Conjecture.
2. §5.2: restrict "no other tool" to flat-based tools, and label it Sketch.
3. After Cor 2.4 and in Hand-back item 2: carry over 38's scope corrections for (C1\*). Loops need 28's dichotomy (Sketch), grouped outside directions need the termination argument (open), and the Example 1.1 hub cell is not a genuine residual.
4. Conj 2.5 status list: super-weak form only for $d\ge h_0$; gadget bound $h_0\ge2\log_2N+3$.
5. Cosmetic: $16\to8$ in Thm 2.3(2); §7.1 charge formula; credit 03 Prop 7.2(4) as the special case of Lemma 2.1; add "rank radius" to the residual list.

**Next step (referee's view).**
- Conj 2.5 is now the cleanest single-flat target. Lemma 2.1 lets any distribution of sets $S\ni x$ be used, and that freedom is still unexploited.
- The concrete test is a "Kerdock growth at every scale" family that is *not* a pure tensor product, with *rank radius* $>(1-\epsilon)d$. By Cor 3.2, small radius is already harmless.
- Numerics for $\Gamma_N(h)$, $h\le8$, as 39 asks, would calibrate $h_0(N)$.

