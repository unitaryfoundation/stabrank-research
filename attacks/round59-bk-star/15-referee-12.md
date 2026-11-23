# Round 59 wave 2, referee 15: line 12 (large-$m$ scalars)

Status: DONE. Every proof re-derived by hand. Verdicts:
- **Correct:** S39060, S39061, S39066.
- **Correct with fixes:** S39062, S39063, S39064, S39065.
- No card is Wrong and there is no Gap, so no superseding cards.
- **The headline stands.** $\nu(W_m)=\frac3{2\sqrt m}$, so $F(W_m\otimes\Psi)=\frac9{4m}F(\Psi)$ exactly for every $\Psi$ ($m\ge3$).
  - Strengthened: $\nu^2$ is exactly the worst-case fidelity multiplier, and the extent is *exactly* multiplicative across $W_m$ when $3\mid m$ ($\xi(W_m)=\frac{4m}9$).
  - The method is the Bravyi et al. 2019 alignment argument, which covers $T$ and $W_3$. Novelty for $m\ge4$ is unchecked.
- S39063's "restatement" headline is a SKETCH-level meta-claim. Its Statement (a)–(d) is right but elementary.
- S39064's $k(m)$ is $\approx4.82\log_2m$, not $4.4$. Its barrier extends to $W_3$-towers, which also match the W-shaped profile $P_4\le F^2$.
- TG$'$ is not proved; the window is unchanged.

## 0 Inputs read

- Round 59: `00-brief-wave2.md`, `00-brief.md`, `README.md` (full); `12-large-m-scalars.md` (full); all seven cards in `cards-12/` (full); `08-referee-02.md` lines 1–199 (the $f_4$ facts, R2, the RB witness); `01-linear-merge-law.md` lines 1–40 (notation, LC).
- Round 58: `08-referee-03.md` lines 1–120 (S38331, RB, generalized RB, S38334 scope).
- Round 57: `cards-16/S38190` (TG$'$), `cards-16/S38192-W-cube-superquadratic-implies-TG.md` (full); `README.md`; `16-referee-11.md` lines 1–30 and 100–123.
- Ledger: `INDEX.md` rows 1–210 (S0001–S0349); cards `S0032-fidelity-W.md` and `S0348-block-projection-to-W-powers.md` (full).
- Everything below was re-derived by hand. No Bash, no code, no numerics beyond hand arithmetic, nothing 2-adic, no web. Private folders untouched. Literature is cited from memory and marked as such.

## 1 Checks

### 1.1 S39060 (contraction norm, fidelity multiplicativity, extent pinning)

**Duality.** If $u=\sum_ka_k\hat s_k$ then $|\langle u|\hat v\rangle|\le\sum_k|a_k|\,|\langle\hat s_k|\hat v\rangle|\le\|u\|_\xi\sqrt{F(v)}$. ✓ Also $\nu(\phi)\le1$ for every $\phi$: the slices of $\hat t$ over its $C$-flat $P$ ($\dim d$) have norm $2^{-d/2}$, so $\|\langle\hat\phi|_C\hat t\|_\xi\le2^{-d/2}\sum_{x\in P}|\hat\phi(x)|\le1$ by Cauchy–Schwarz. So $\nu$ is finite and the sup is harmless.

**Lemma A, re-derived.**
- (i) With $u=(\langle\hat\phi|_C\otimes I)\hat s$, $u(y)=\sum_x\overline{\hat\phi(x)}\hat s(x,y)$, and $\langle u|\hat\Psi\rangle=\sum_{x,y}\hat\phi(x)\overline{\hat s(x,y)}\hat\Psi(y)=\langle\hat s|\hat\phi\otimes\hat\Psi\rangle$. Duality gives $|\cdot|\le\nu(\phi)\sqrt{F(\Psi)}$. ✓
- (ii) Apply $\langle\hat\phi|_C$ to an $\ell_1$-optimal decomposition of $\hat\phi\otimes\hat\Psi$ (the minimum exists: finitely many atoms up to phase). The left side becomes $\hat\Psi$, and $\sqrt{\xi(\Psi)}=\|\hat\Psi\|_\xi\le\nu\sqrt{\xi(\phi\otimes\Psi)}$. ✓
- (iii) Products of stabilizer states and of decompositions. ✓ (iv) $\langle\hat\phi'|_{C'}\hat t$ is a vector on $C\cup R$ of atomic norm $\le\nu(\phi')$; apply $\langle\hat\phi|_C$ atom by atom. ✓
- $\nu(\phi)^2\ge F(\phi)$ via $\hat t=\hat s\otimes\hat r$, since $\|\hat r\|_\xi=1$ (an atom has norm 1, so $\|v\|_\xi\ge\|v\|$). ✓

**Strengthening (PROVED here): $\nu(\phi)^2=\sup_{R,\Psi\ne0}F(\phi\otimes\Psi)/F(\Psi)$.** The atomic norm is the dual of $w\mapsto\max_{\hat s}|\langle\hat s|w\rangle|$ (bipolar theorem in finite dimension; the atom set is closed under phases). So for $u=\langle\hat\phi|_C\hat t$ there is $w$ on $R$ with $|\langle u|\hat w\rangle|=\|u\|_\xi\sqrt{F(w)}$, and then $F(\phi\otimes w)\ge|\langle\hat t|\hat\phi\otimes\hat w\rangle|^2=\|u\|_\xi^2F(w)$. With (i), equality. Consequences:
- **$F(\phi\otimes\cdot)$ is multiplicative against every partner iff $\nu(\phi)^2=F(\phi)$.** So $\nu$ is exactly the right invariant, and Lemma A(i) is tight.
- Consistency with known non-multiplicativity (literature, from memory): Heimendahl–Heinrich–Gross showed that stabilizer extent is not multiplicative in general. Since $\xi(\psi)=\max_w|\langle\hat w|\hat\psi\rangle|^2/F(w)$, multiplicativity of $F$ for all pairs would make $\xi$ multiplicative. Hence $F$ is not multiplicative in general, and $\nu(\phi)^2>F(\phi)$ for some $\phi$. Lemma B therefore says that $W_m$ has the property that Bravyi–Browne–Calpin–Campbell–Gosset–Howard (2019) proved for all states on $\le3$ qubits (their "stabilizer alignment"; the name is from memory). In the language here, that property is $\nu^2=F$. Nothing in S39060 contradicts the general failure.

**Lemma B, re-derived.**
- Let $A\subseteq\mathbb F_2^{C\cup R}$ be the support flat of $\hat t$. Then $|\hat t|=|A|^{-1/2}$ on $A$. The projection to $C$ is a flat $P$ ($\dim d$), and every fibre is a coset of $A_0\cap(0\times\mathbb F_2^R)$, so all fibres have equal size. So every slice $\hat t_x$, $x\in P$, is a stabilizer vector of norm exactly $2^{-d/2}$. ✓
- $P$ contains at most $d+1$ unit vectors, since they are affinely independent; and at most $m$. $\langle\hat W|_C\hat t=m^{-1/2}\sum_{e_i\in P}\hat t_{e_i}$, so $\|\cdot\|_\xi\le m^{-1/2}\min(d+1,m)2^{-d/2}$.
- $(d+1)2^{-d/2}$ for $d=0,\dots,4$: $1,\sqrt2,\frac32,\sqrt2,\frac54$, decreasing afterwards. Max $\frac32$ at $d=2$, which needs $m\ge3$. ✓
- Lower bound: $\hat p=\frac12(|e_a\rangle+|e_b\rangle+|e_c\rangle+|e_a{+}e_b{+}e_c\rangle)$ is a stabilizer state (flat $e_a+\langle e_a{+}e_b,e_a{+}e_c\rangle$, trivial phase), with $\langle\hat p|\hat W\rangle=\frac3{2\sqrt m}$. This is S0032. ✓

**Small $m$ by hand.**
- $m=1$: $W_1=|1\rangle$; the bound with $\min(d+1,m)$ gives $\nu=1=\sqrt F$. The formula $\frac3{2\sqrt m}=\frac32$ is wrong there, hence $m\ge3$.
- $m=2$: $\max_d\min(d+1,2)2^{-d/2}/\sqrt2=1$, so $\nu(W_2)=1=\sqrt{F(W_2)}$ ($W_2$ is a stabilizer state). ✓
- $m=3$: $\nu=\frac{\sqrt3}2$, $F(W_3)=\frac34$. Entangled test state $\hat t=\frac12(|100,0\rangle+|010,0\rangle+|001,1\rangle+|111,1\rangle)$ (affine support, trivial phase): $\langle\hat W|_C\hat t=\frac1{2\sqrt3}(2|0\rangle+|1\rangle)$. Since $2|0\rangle+|1\rangle=\sqrt2|{+}\rangle+|0\rangle$, its atomic norm is $\le\frac{1+\sqrt2}{2\sqrt3}\approx0.70<0.87$. ✓
- $W_3$ is a 3-qubit state, so $F(W_3\otimes\Psi)=\frac34F(\Psi)$ is already covered by BBCCGH's $\le3$-qubit theorem. This is consistent.

**Corollary C.** The fidelity equality follows from A(i), A(iii) and Lemma B. ✓ The extent lower bound is A(ii). ✓ The pair-state upper bound is right; the arithmetic $(\frac{m-1}{\sqrt2}+1)^2\le\frac{m(m+1)}2$ is equivalent to $(\frac32-\sqrt2)(m-1)\ge0$. ✓

**Strengthening (PROVED here): the extent is exactly pinned when $3\mid m$.**
- $|e_a\rangle+|e_b\rangle+|e_c\rangle=\hat p_++\hat p_-$, with $\hat p_\pm=\frac12(|e_a\rangle+|e_b\rangle+|e_c\rangle\pm|e_a{+}e_b{+}e_c\rangle)$. Both are stabilizer states: the phase $(-1)^{y_1y_2}$ is quadratic in the affine coordinates of the plane.
- Splitting $[m]$ into $\lfloor m/3\rfloor$ triples, plus one singleton or one pair, gives $\xi(W_m)\le(2\lfloor\frac m3\rfloor+c_r)^2/m$, with $c_0=0$, $c_1=1$, $c_2=\sqrt2$.
- Hence **$\xi(W_m)=\frac{4m}9=1/F(W_m)$ for $3\mid m$**. In every case $\xi(W_m)\le\frac{4m}9(1+\frac1{2m})^2$: for $m=3k+1$ the ratio is $(\frac{6k+3}{6k+2})^2$, and for $m=3k+2$ it is $(1+\frac{3\sqrt2-4}{2m})^2$.
- With A(ii), A(iii): $\xi(W_m\otimes\Psi)=\frac{4m}9\xi(\Psi)$ **exactly for $3\mid m$**, and $\in[\frac{4m}9,\frac{4m}9(1+\frac1{2m})^2]\,\xi(\Psi)$ always.
- So the pinning window is $1+O(1/m)$, not $\frac98$. This matters for S39063(b) with $\ell=m^\theta$ blocks: the slack $(\frac98)^{m^\theta}$ becomes $1+o(1)$ (§1.4).

**Lemma D, re-derived.**
- Product case: $\max|\langle\hat T|\hat u\rangle|=\cos\frac\pi8$, attained at $|{+}\rangle$. ✓
- Entangled case: both slices are nonzero and share a Lagrangian up to signs (S38016(a), referee 08 of round 58 §1.3), so $\hat t_1=\mu P\hat t_0$ with $\mu^4=1$.
- $P\notin\pm\mathrm{Stab}(\hat t_0')$, since otherwise $\hat t$ is a product. A Hermitian Pauli commuting with all of a Lagrangian lies in $\pm$ of it, so $P$ anticommutes with some stabilizer element, and $\|\frac12(I\pm P)\hat t_0'\|^2=\frac12$.
- So the image has atomic norm at most $\frac{|1+\alpha|+|1-\alpha|}{2\sqrt2}$. For $\alpha=e^{\pm i\pi/4}$ this is $\frac{2\cos(\pi/8)+2\sin(\pi/8)}{2\sqrt2}=\sin(\frac\pi8+\frac\pi4)=\cos\frac\pi8$; $\alpha=e^{\pm3i\pi/4}$ gives the same value. ✓
- A(iii) gives the matching lower bound, so in fact $F(T\otimes\Psi)=\cos^2\frac\pi8\,F(\Psi)$ (equality; the card states only $\le$). This is the BBCCGH one-qubit case, not new.

**Verdict S39060: Correct.** Description fixes: cite BBCCGH (alignment for $\le3$ qubits) as the method's origin, and add the sup characterization of $\nu$ and the exact extent for $3\mid m$ (F1, F2 in §3).

### 1.2 S39061 ($f_4$)

- **(a)** At $|x|\equiv1$: $1+i^0=2$. At $|x|\equiv3$: $1+i^2=0$. ✓
  - $s_1$ is the uniform state on the odd coset, a stabilizer state.
  - $S^{\otimes m}|x\rangle=i^{|x|}|x\rangle$, so $s_2=i^{-1}\sum_{\rm odd}i^{|x|}|x\rangle=-iS^{\otimes m}s_1$, also a stabilizer state. ✓
  - $\langle0^{m-3}|f_4=W_3$, since only weight 1 survives among weights $\le3$. So $\chi(f_4)\ge\chi(W_3)=2$ for $m\ge3$. ✓ Referee 08 wrote $f_4=\frac12(\sum_{\rm odd}|x\rangle-i\sum_{\rm odd}i^{|x|}|x\rangle)$, which is the same identity since $i^{|x|-1}=-i\cdot i^{|x|}$.
- **(b)** Roots-of-unity filter. The $k=2$ term vanishes since $m\ge1$. The $k=1$ and $k=3$ terms are $2^{m/2}e^{\pm i(m\pi/4-\pi/2)}$, with sum $2^{m/2+1}\sin\frac{m\pi}4$. So $N_1=2^{m-2}+2^{m/2-1}\sin\frac{m\pi}4$. ✓ By hand:

  | $m$ | 1 | 2 | 3 | 4 | 5 |
  |---|---|---|---|---|---|
  | formula | $1$ | $2$ | $3$ | $4$ | $6$ |
  | count | $\binom11$ | $\binom21$ | $\binom31$ | $\binom41$ | $\binom51+\binom55$ |

  All agree. ✓
- **(c)** $\langle s_1|f_4\rangle=N_1$ and $\|s_1\|^2=2^{m-1}$, so the overlap squared is $N_1/2^{m-1}=\frac12+2^{-m/2}\sin\frac{m\pi}4\ge\frac12-2^{-m/2}$. ✓ Also $\|f_4\|_\xi\le\frac12(2^{(m-1)/2}+2^{(m-1)/2})$, so $\xi(f_4)\le2^{m-1}/N_1=2+O(2^{-m/2})$. ✓
- **(d)** For fixed $S$, the $2^m$ states $\sigma_{S,\lambda}$ form an orthonormal basis. $\langle\sigma|s_b\rangle\ne0$ iff $\lambda=\chi_{s_b}$ on $S\cap L_b$, which holds for $2^{m-k_b}$ characters. $\langle\sigma|f_4\rangle\ne0$ needs one of the two, so the union bound gives the claim. ✓ It is vacuous when $k_1=0$ or $k_2=0$, which the card does not hide.
- The "every fidelity or extent scalar separates" sentence is a reading, true for $F$, $\xi$ and $\nu$ ($\nu(f_4)^2\ge F(f_4)\to\ge\frac12$).

**Verdict S39061: Correct.** Hygiene: the duplication with referee 08's R-cards ($\chi(f_4)=2$) should be resolved by citing one card, as the Description already does.

### 1.3 S39062 (orthogonality, Born-weighted RB, moments)

**(a) RB$^{\rm w}$, re-derived.**
- For fixed $S$, $\{\sigma_{S,\lambda}\}_\lambda$ is an orthonormal basis, so the Born weights $|\langle\hat\sigma_{S,\lambda}|\hat\phi\rangle|^2$ sum to $1$. Only $\lambda$ of positive weight are drawn, so $\langle\sigma|\phi\rangle\ne0$ surely.
- $\langle\sigma|_C(\phi\otimes\Psi)=\langle\sigma|\phi\rangle\Psi$ lies in the span of the nonzero $\langle\sigma|_Ct$, which are stabilizer vectors. So $N(\sigma)\ge\chi(\Psi)$, and $\mathbb EN=|T|-\sum_tp^\phi_t$. ✓
- Survival rule (S38331(i), as re-derived by referee 03 of round 58 §1.1): $\|\langle\sigma|_Ct\|^2=2^{-m}\sum_{g\in J}\chi_\sigma(g)\chi_t(g)$ with $J=S\cap L_t$. It is nonzero iff $\chi_\sigma=\chi_t$ on $J$. ✓
- Every $\sigma_{S,\lambda}$ is a joint eigenvector of $J\subseteq S$ with eigenvalues $\lambda|_J$. Since they form a basis, the joint eigenspace with eigenvalues $\chi_t|_J$ is spanned by exactly the surviving ones. So $\Pr[\text{survive}\mid S]=\|\Pi_{J,\chi_t}\hat\phi\|^2$. ✓
- Sanity checks re-done.
  - Stabilizer $\phi$ with product terms: $\hat\phi$ lies in every such eigenspace, so $p=0$, with equality.
  - $T^{\otimes2}=(|00\rangle+i|11\rangle)+\omega(|01\rangle+|10\rangle)$: both terms have $L_t=0$, so $2\ge2$. ✓
- Extra check: for a product term $|0^m\rangle\otimes\psi$ and $\phi=W_m$, $J=\{Z^a:a\in J'\}$ and $\|\Pi\hat W\|^2=\frac1m\#\{i:a_i=0\ \forall a\in J'\}$. This is about $2^{-\dim J'}$ for a typical $J'$, so the Born product rate is of the same order as the uniform one ($\approx\frac13$). RB$^{\rm w}$ therefore keeps RB's product gain and drops the loss term. Consistent.
- Scope: the Born law is a distribution on $C$-bras fixed before $T$, so S38334's per-term bound applies verbatim (its proof averages over any such distribution). Agreed with the card.

**(b)** $T$ overlaps all six one-qubit stabilizer states: $1\pm\omega\ne0$, $1\mp i\omega\ne0$, and $|0\rangle$, $|1\rangle$. So $q_T=1$, and $\chi(T\otimes T)=\chi(T)=2$ (S0005). ✓ **Wording fix:** the refuted statement must quantify over $\phi$ ("for all $\phi$ and all $\Psi$", or at least for $\phi=T$). A law asserted only for $\phi=W_m$ (where $q<1$) is not refuted by $T$. As written, "for all $\Psi$" leaves $\phi$ free.

**(c)** $k=1$ by hand: $\sum_\lambda|\langle\hat\sigma_{S,\lambda}|\hat\phi\rangle|^2=1$ for each $S$, so $\mathbb E=2^{-m}$ for every $\phi$. ✓ For $k=2,3$ the card cites the projective 3-design property: Kueng–Gross 2015 (qubit stabilizer states are projective 3-designs), Webb 2016 and Zhu 2017 (the multiqubit Clifford group is a unitary 3-design). The moment formula $k!/\prod_{i<k}(2^m+i)$ is the Haar value $\binom{2^m+k-1}k^{-1}$. **Citing it is acceptable.** It is a standard, well-established theorem, the card says it is not re-derived, and nothing downstream depends on it: (c) is used only to say that low moments carry no W-information. The ledger should record it with a `literature` pointer in the Description, as the card does.

**(d) $P_4(W_m)=\frac{7m-6}{m^3}$, re-derived.**
- $\langle\hat W|X^aZ^b|\hat W\rangle=\frac1m\sum_{i,j}(-1)^{b_j}[e_i=e_j+a]$, so only $|a|\in\{0,2\}$ contribute.
- $a=0$: the expectation is $1-\frac{2|b|}m$. $\sum_b(\frac1m\sum_j\epsilon_j)^4=2^m\frac{3m^2-2m}{m^4}$, since $\mathbb E(\sum\epsilon_j)^4=m+3m(m-1)$. This contributes $\frac{3m-2}{m^3}$. ✓
- $a=e_i+e_j$: $|\langle\cdot\rangle|=\frac1m|(-1)^{b_i}+(-1)^{b_j}|\in\{0,\frac2m\}$, with value $\frac2m$ for $2^{m-1}$ of the $b$. This contributes $2^{-m}\binom m22^{m-1}\frac{16}{m^4}=\frac{4(m-1)}{m^3}$. ✓ (The Hermitian phase $i^{a\cdot b}$ does not change $|\cdot|$.)
- Checks: $m=1,2$ give $1$, as they must for stabilizer states ($2^{-n}\cdot2^n$ Paulis with $\langle P\rangle^4=1$). ✓
- $P_4(T)=\frac12(1+\frac14+\frac14+0)=\frac34$. ✓
- Multiplicativity: $\langle P\otimes P'\rangle=\langle P\rangle\langle P'\rangle$ for product states, so the sum factorizes. ✓
- The link between $P_4$ and the eighth moment of $|\langle\sigma|\phi\rangle|$ (Gross–Nezami–Walter) is cited for meaning only; the Statement (d) is the bare computation.

**Verdict S39062: Correct with fixes** (wording of (b), F4). No Statement is false as a mathematical claim once (b) is read with $\phi$ universally quantified, which its own Description does ("$T$ beats $W_m$").

### 1.4 S39063 (pinning barrier)

**(a) Frame lemma, re-derived.**
- Let $A$ have the normalized terms as columns, so $G=A^*A\succ0$ (independence).
- On $\mathrm{range}\,A$, $AA^*$ has the nonzero spectrum of $G$. So $\sum_t|\langle\hat t|\hat\varphi\rangle|^2=\langle\hat\varphi|AA^*|\hat\varphi\rangle\ge\lambda_{\min}(G)$. The left side is $\le|T|F(\varphi)$. ✓
- (ii) $\hat\varphi=Ac$ gives $1=c^*Gc\ge\lambda_{\min}\|c\|^2$, and $\sqrt{\xi(\varphi)}\le\|c\|_1\le\sqrt{|T|}\|c\|$. ✓
- Then $\lambda_{\min}(G)\le|T|F_j$ for every independent $T$ spanning $W_m^{\otimes j}$, since $F_j$ is exact by S39060. ✓
- The bound $m^{-\Omega(\log m)}$ at $j\asymp\log m$ (inside the window, $|T|<m^{2+\epsilon}$) is right: $(\frac9{4m})^{c\log_2m}=2^{-c\log_2m\log_2(4m/9)}$.
- Calibration: on $\mathrm{span}\{TT,ZT\,ZT\}=\mathrm{span}\{|00\rangle+i|11\rangle,\ |01\rangle+|10\rangle\}$ the normalized basis is orthonormal. So $\lambda_{\min}=1$, and $\tau=\frac1{2\cos^4(\pi/8)}=\frac4{3+2\sqrt2}\approx0.686$. ✓

**(b) Identity.** Write $X=W_m^{\otimes\ell}\otimes\Psi$. Then $\frac{\theta(\Psi)}{\theta(X)}=\frac{F(X)\chi(X)}{F(\Psi)\chi(\Psi)}=(\frac9{4m})^\ell\frac{\chi(X)}{\chi(\Psi)}$, by $\ell$-fold exact multiplicativity. ✓ This is a one-line rewriting of the definition of $\theta$ given S39060. It is correct, and its only content is S39060.
- The extent version improves by §1.1. $\xi(X)/\xi(\Psi)$ lies in $[(\frac{4m}9)^\ell,(\frac{4m}9)^\ell(1+\frac1{2m})^{2\ell}]$, and is **exactly** $(\frac{4m}9)^\ell$ when $3\mid m$.
- So for TG$''$ ($\ell=\lceil m^\theta\rceil$, $\theta<1$) the extent slack is $1+o(1)$, not $(\frac98)^{m^\theta}$. The line's slack factor $(\frac{9(m+1)}{8m})^\ell$ is correct but needlessly weak; with it, an extent-form PG$_\theta$ would *not* have been equivalent to the rank form.

**(c), (d).** Both are immediate: (c) from (a), and (d) by substituting $\chi=\Lambda/(\tau F)$ at both heights.
- $\Lambda_j$ is a maximum over a finite set (optimal decompositions are finite sets of stabilizer rays).
- $\lambda_{\min}$ is invariant under rephasing terms (conjugation by a diagonal unitary), so "optimal decomposition" may be read as a set of rays.
- $\tau_j\in(0,1]$ by independence and (a). ✓

**Precise theorem or meta-claim?** (Asked.)
- *Precise and PROVED:* Statement (a)–(d) as written. They say:
  - the fidelity (and, for $3\mid m$, extent) factor in the frame inequality changes by exactly $\frac9{4m}$ per block, for every base;
  - hence every *relative* bound obtained from the frame inequality is the rank ratio times known constants;
  - a certificate of the form (c) exists at a stall step for no optimal decomposition;
  - a relative law of the form (d) needs $\tau_j$ bounded below.
- *Meta-claim, SKETCH:* the title "amplitude accounting on the W tower is a restatement of rank growth" and the Reading "**any** conditioning statement strong enough to give growth is TG$'$ at stall steps or needs certificates at both heights". These are precise only for the two certificate forms (c), (d).
  - (c) is in fact an instance of the general tautology S38721: *any* property of optimal decompositions of $W_m^{\otimes(j+1)}$ that implies $|T|\ge(1+\delta)\chi_j$ is absent at stall steps. It says nothing specific to amplitudes.
  - Not covered: Gram functionals other than $\lambda_{\min}$ (traces of $G^{-1}$, $\ell_1\to\ell_2$ norms of sub-blocks, the Kalra–Sinha type $n$-free Gram bounds), and the restricted extent $\xi_V$.
  - Frame (ii) holds with $\xi_V\ge\xi$, the extent using only stabilizer states of $V=\mathrm{span}\,T$, since $c$ is a decomposition inside $V$. $\xi_V$ is **not pinned**: it depends on $V$, and round 51 shows it can be exponentially larger than rank.
  - So "amplitude accounting with span-dependent scalars" escapes the pinning part of the barrier (only the S38721 tautology still applies). The card should say so, or restrict its Reading to span-independent scalars.
- Same verdict pattern as referee 06 on S38683 (transfer principle precise, sweeping reading SKETCH).

**Verdict S39063: Correct with fixes.** The Statement is right. The title and the "any conditioning statement" Reading must be labelled SKETCH, and scoped to span-independent scalars ($F$, $\xi$, $\nu$, $P_4$) and to certificates of forms (c), (d). S38721 is already in `related`; the Description should cite it at (c). Add the improved extent factor (F5, F6).

### 1.5 S39064 (transfer barrier)

**(i), re-derived.**
- $\cos^2\frac\pi8=\frac{2+\sqrt2}4$, so $c_T=\log_2\frac4{2+\sqrt2}\approx0.2284$. ✓
- $\nu(T^{\otimes k})^2\le\cos^{2k}\frac\pi8$ by A(iv) and Lemma D; then $F\le\nu^2$, $\xi\ge1/F$, and $P_4(T^{\otimes k})=(\frac34)^k$. ✓
- The Statement defines $k(m)$ as the maximum of the two ceilings, and all four inequalities hold. ✓

**Size of $k(m)$: the Description is wrong (fix F7).**
- Fidelity term: $\approx\log_2(\frac{4m}9)/0.2284=4.378\log_2m-5.1$.
- $P_4$ term: $\approx(2\log_2m-\log_27)/\log_2\frac43=4.819\log_2m-6.8$.
- The $P_4$ term is larger once $\log_2m>3.7$. By hand: at $m=32$ the two ceilings are $17$ and $18$; at $m=1024$ they are $39$ and $42$.
- So $k(m)\approx4.82\log_2m$, not $4.38\log_2m$. The same applies to the hand-back phrase "$k\approx4.4\log_2m$ matches $\nu,F,\xi,P_4$": $4.4\log_2m$ matches $\nu,F,\xi$ only. Consequently "$\chi(\phi_m)=O(m^{1.74})$" becomes $O(m^{0.3963\cdot4.82})=O(m^{1.91})$.
- $\Theta(\log m)$ and every conclusion are unaffected.

**Precision of the match (asked).** The match is one-sided only.
- With the $P_4$-driven $k$, $F(\phi_m)=\frac{4m}9\cos^{2k}\frac\pi8\cdot F(W_m)\approx m^{-0.10}F(W_m)$. So $\phi_m$ is strictly *more* magic in $F$ and $\nu$, and matches $P_4$ within a factor $\frac43$.
- **No power of $T$ matches $W_m$ two-sidedly.** $P_4(T^{\otimes k})=F(T^{\otimes k})^{\gamma}$ with $\gamma=\log\frac34/\log\cos^2\frac\pi8\approx1.817$. Hence $P_4/F^2=(\frac{6}{3+2\sqrt2})^k\approx1.029^k\to\infty$, while $P_4(W_m)/F(W_m)^2=\frac{16(7m-6)}{81m}\to\frac{112}{81}$.
- So the Statement covers laws with *upper* bounds on each scalar. It does **not** cover a law whose trigger also asks a W-shaped profile, e.g. $P_4(\phi)\le2F(\phi)^2$. No $T^{\otimes k}$ with large $k$ satisfies that.

**Repair of the gap, with a stronger base family (PROVED here, NORM-BASED).** Use $W_3$-towers instead of $T$-powers.
- Put $b(m)=\lceil\log_2(\frac{4m}9)/\log_2\frac43\rceil\approx2.41\log_2m$ and $\phi'_m=W_3^{\otimes b}$. Then:
  - $\nu(W_3)^2=F(W_3)=\frac34$ (Lemma B at $m=3$), so $\nu(\phi'_m)^2\le(\frac34)^b\le\frac9{4m}$, $F(\phi'_m)=(\frac34)^b$, and $\xi(\phi'_m)=(\frac43)^b\ge\frac{4m}9$ (exact, §1.1).
  - $P_4(W_3)=\frac{15}{27}=\frac59$. So $P_4(\phi'_m)=(\frac59)^b\le(\frac9{4m})^{2.043}\le5.3\,m^{-2.04}\le\frac{7m-6}{m^3}$ for $m\ge6$ (where $\frac{7m-6}{m^3}\ge\frac6{m^2}$).
  - **W-shape:** $P_4/F^2=(\frac{80}{81})^b\le1\le\frac{112}{81}$. So every profile condition of the form $P_4\le cF^2$ with $c\ge1$ holds.
- Iterating the hypothetical law with $\Psi=W_3^{\otimes ib}$ exactly as in (ii) gives $\chi(W_3^{\otimes N})\ge2^{c\sqrt N}$. Here $j\mapsto\chi(W_3^{\otimes j})$ is monotone ($\langle e_1|$ on a block).
- Block projection (S0348, now S3796: $\chi(D^{3N}_N)\ge\chi(W_3^{\otimes N})$) and S0302 ($\chi(T^{\otimes(12N-4)})\ge\chi(D^{3N}_N)$) then give $\chi(T^{\otimes n})\ge2^{c'\sqrt n}$. Same circularity.
- Two consequences.
  - (1) Profile laws are covered too.
  - (2) The base family is itself a **W-tower** (block size 3). So Reading 3, "a viable scalar law must restrict the base to the W-tower", is not enough. Restricting $\Psi$ to W-towers of *any* block size is still circular. The law must tie the base to the new block ($\Psi=W_m^{\otimes j}$ with the same $m$), or use $W_m$-structure beyond scalars.
  - (3) SKETCH: two-sided profile windows (for example $P_4/F^2\in[1,2]$) can be met by the mixed family $T^{\otimes a}\otimes W_3^{\otimes b}$. Its ratio is $1.029^a(\frac{80}{81})^b$, so take $a\approx0.43b$, which gives $b\approx1.95\log_2m$. Transferring that tower to $T$ needs the S3796/S0302 maps to tensor with an identity factor. I did not check that.
- Orthogonality-constrained laws ($q_\phi\ge1-\frac cm$) remain uncovered, as the card says. For $W_3$-towers $q$ probably decays with $b$, but this is not computed.

**(ii), re-derived.** If $\chi(T^{\otimes ik})\ge m^{2+\epsilon}$, monotonicity gives the minimum. Otherwise the hypothesis applies. Starting from $i=1$, after $s$ steps $\chi(T^{\otimes(s+1)k})\ge\min\{(1+\delta)^s\cdot2,m^{2+\epsilon}\}=m^{2+\epsilon}$. Take $m$ maximal with $(s+1)k\le N$ and $m\ge m_0$: then $\log_2m\ge c'\sqrt N$, and monotonicity in $N$ finishes. ✓

**"Circular".** The conclusion $2^{c\sqrt N}$ is not refuted by anything known (QPG gives $2^{0.3963N}$ above). The barrier is a *strength* barrier: such a law is at least as hard as a $2^{\Omega(\sqrt N)}$ bound for $T$, far beyond S0023. That is the brief's sense (round 58 risks). ✓

**Reading 1 ("the ranks differ").** As justified ($\chi(\phi_m)=O(m^{1.74})$ against $\lceil m/2\rceil$), it is a non sequitur: an upper bound does not separate. A correct one-line proof: $k(m)$ is a step function constant on ranges $[M,cM]$ with $c>1$, so $\chi(\phi_m)$ is constant there while $\lceil m/2\rceil$ takes $\Omega(M)$ values. So $\chi(\phi_m)\ne\chi(W_m)$ for all but a sparse set of $m$ (F8).

**Verdict S39064: Correct with fixes.** The Statement is right. Fix the $k(m)$ size and the rank comparison in the Description, and scope Reading 3. Proposed strengthening: the $W_3$-tower transfer (§3, P3).

### 1.6 S39065, S39066 (AT$_3$ and its reduction)

**S39065 is well posed.**
- It is an existential statement over finitely many candidate sets for each $m$, with constants $C\in[0,\frac12)$ and $m_0$.
- $\lambda_{\min}\ge\chi^{-C}>0$ forces linear independence, so the frame lemma applies.
- "Normalized" is needed and stated, and $\lambda_{\min}$ does not depend on the phases of the terms.

**S39066, re-derived.**
- $\chi_3\ge\lambda_{\min}/F_3\ge\chi_3^{-C}(\frac{4m}9)^3$, so $\chi_3\ge(\frac{4m}9)^{3/(1+C)}$. Here $\frac3{1+C}\in(2,3]$, so $\epsilon$ can be chosen in $(0,\frac3{1+C}-2)\cap(0,1]$, and the constant $(\frac49)^{3/(1+C)}$ is absorbed for large $m$. ✓
- $j\ge2$: $\chi_{j+1}\ge\chi_3\ge m^{2+\epsilon}$ by monotonicity ($\langle e_1|$ on a block, $\langle e_1|W_m=1$). ✓
- $j=1$: $\chi_2\ge m^{6/5-o(1)}$ (S37385, as in S38192) or $m^{4/3-o(1)}$ (S38296 at $J=2$), so $\chi_2\ge2\lceil m/2\rceil$ for large $m$. ✓
- The $j$-range $1\le j\le3\log_2m$ ($\delta=1$) is covered by the two cases. ✓
- **Correct.** The proof is the composition AT$_3$ ⇒ HT$_3$ (frame lemma) ⇒ TG (S38192) ⇒ TG$'$ (S38191). The card re-proves the last two steps inline, which is fine. Add S38192 to `uses` or `related`; it is cited only in the Description.

**Restatement checks.**
1. *Stronger than S38192's hypothesis HT$_3$* ($\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$). AT$_3$ ⇒ HT$_3$ by the first bullet. The converse is not known: a superquadratic world may have only ill-conditioned optimal decompositions. So AT$_3$ is HT$_3$ plus a witness. **Confirmed: not progress.**
2. *C = 0 under multiplicativity.* Normalized pair states $\frac1{\sqrt2}(|e_a\rangle+|e_b\rangle)$ and singletons have disjoint supports, so products are orthonormal and $\lambda_{\min}=1=\chi^0$. ✓ The frame bound is consistent: $(\frac m2)^3\ge(\frac{4m}9)^3$.
3. *"Fails exactly in the stall world": imprecise (fix F9).* If $\chi_3\le m^{2+\epsilon}$, then $\lambda_{\min}\le\frac{729}{64}m^{\epsilon-1}$, which beats $\chi_3^{-C}\ge m^{-(2+\epsilon)C}$ only when $\epsilon<\frac{1-2C}{1+C}=\frac3{1+C}-2$. The precise statement: at each $m\ge m_0$, AT$_3$($C$) forces $\chi_3\ge(\frac{4m}9)^{3/(1+C)}$. So it fails whenever $\chi_3<(\frac{4m}9)^{3/(1+C)}$ for infinitely many $m$. In particular it fails in the world $\chi_3\le m^{2+o(1)}$ for every $C<\frac12$, but not at every superquadratic stall level $m^{2+\epsilon}$.
4. Round-7 cap respected: target-specific. ✓
5. $T$-analogue: $\chi(T^{\otimes n})^{1+C}\ge\cos^{-2n}\frac\pi8$. ✓ It is consistent with S0005, S0010, S0011 and with QPG, since $0.2284/(1+C)<0.3963$.

**Verdicts: S39065 Correct with fixes** (check 3 wording); **S39066 Correct** (`uses` hygiene only).

### 1.7 Novelty

**Ledger.** I scanned INDEX rows 1–210 (S0001–S0349). Relevant cards:
- S0032: $F(W_n)=\frac9{4n}$.
- S0345: $F(D^n_2)$.
- S0063: $F(D^n_3)$.
- S0348, superseded by S3796: block projection, and the coefficient-norm inequality $r\|a\|_2^2\ge1/F$, which is the unconditional half of the frame lemma S39063(a).

None of them states multiplicativity of $F$ across $W_m$, $F(W_m^{\otimes j})=(\frac9{4m})^j$, or the exact extent of $W_m$. Rows above 210 were not scanned (no Grep). Rounds 41–58 are not in the ledger.

**Literature** (from memory; no web).
- Bravyi, Browne, Calpin, Campbell, Gosset, Howard (Quantum 2019) prove that $F$ and $\xi$ are multiplicative on products of 1-, 2- and 3-qubit states. Their method (the "stabilizer alignment" lemma) contracts the small factor against a stabilizer state on the whole system, which is exactly Lemma A(i) with $\nu^2=F$. So:
  - S39060(iii) (the $T$ case) and the $W_3$ case of (ii) are **known**;
  - the method of Lemma A is known;
  - Lemma B, i.e. alignment of $W_m$ for every $m\ge4$ through the flat-$\ell_1$ bound, is not known to me. **Novelty unchecked.**
- Heimendahl–Heinrich–Gross showed that $\xi$, hence $F$ by duality (§1.1), is not multiplicative in general. That is consistent with Lemma B.
- The exact value $\xi(W_m)=\frac{4m}9$ for $3\mid m$ (§1.1) may appear in the W-paper sources (`writeup/wstate/`, not opened). **Unchecked.**
- RB$^{\rm w}$ (S39062(a)) is new to the program as far as the round-58/59 files show; the Born-measure averaging is standard. The 3-design and $P_4$ facts are literature, as the card says.
- S39063 and S39064 are program-specific bookkeeping. They are new as cards, and elementary given S39060.

## 2 Verdicts

| card | verdict | Statement | notes |
|---|---|---|---|
| S39060 | **Correct** | right | Description additions F1–F3; novelty for $m\ge4$ unchecked ($m\le3$ and $T$ known, BBCCGH) |
| S39061 | **Correct** | right | $\chi(f_4)=2$ duplicates referee 08 |
| S39062 | **Correct with fixes** | right, read with $\phi$ universal in (b) | F4; the 3-design citation is acceptable |
| S39063 | **Correct with fixes** | right | headline and "any conditioning statement" Reading are SKETCH (meta); scope to span-independent scalars; F5, F6 |
| S39064 | **Correct with fixes** | right | $k(m)\approx4.82\log_2m$, not $4.38$; rank comparison non sequitur; Reading 3 too weak; F7, F8, F11 |
| S39065 | **Correct with fixes** | right, well posed | restatement check 3 imprecise (F9); not progress, confirmed |
| S39066 | **Correct** | right | add S38192 to `uses`/`related` (F10) |

No card is Wrong and no proof has a Gap, so no superseding cards are needed. Nothing in the line proves TG$'$, PBIL or PG$_\theta$, and the window is unchanged.

## 3 Fixes

Description, front-matter and route-file fixes. Card Statements stay as they are.

- **F1 (S39060).** Credit the method: "Lemma A(i) is the stabilizer-alignment argument of Bravyi et al. 2019, who proved it for all states on $\le3$ qubits; $T$ and $W_3$ are covered there. New here: $W_m$ for $m\ge4$ (novelty unchecked)." Add the characterization $\nu(\phi)^2=\sup_\Psi F(\phi\otimes\Psi)/F(\Psi)$ (§1.1): $F(\phi\otimes\cdot)$ is multiplicative iff $\nu(\phi)^2=F(\phi)$. Precision: "the proof of (ii) uses only that the support is affinely independent" should read "...affinely independent support **and equal amplitudes**". For general weights the same proof gives only $\nu(\phi)\le\max_{d}2^{-d/2}\big(\text{sum of the }d{+}1\text{ largest }|\hat\phi(e_i)|\big)$.
- **F2 (S39060, `12-large-m-scalars.md` §1.1, README).** "Extent pinned to within $\frac98$ per block" should read "**exactly** multiplicative for $3\mid m$ ($\xi(W_m)=\frac{4m}9$, by triple planes $\hat p_\pm$), and within $(1+\frac1{2m})^2$ otherwise". The Statement's interval $[\frac{4m}9,\frac{m+1}2]$ stays true.
- **F3 (S39060(iii)).** Note the equality $F(T\otimes\Psi)=\cos^2\frac\pi8F(\Psi)$, using A(iii).
- **F4 (S39062(b)).** Read the refuted law as "for all $\phi$ and all $\Psi$". A law asserted only for $\phi=W_m$ is untouched by $T$.
- **F5 (S39063 title, Description, route §1.4 Reading, §1.7, README).** Label "amplitude accounting on the W tower is a restatement of rank growth" and "**any** conditioning statement ... is TG$'$ at stalls or needs certificates at both heights" as SKETCH. They are precise for certificates of forms (c), (d) with span-independent scalars only.
  - (c) is an instance of S38721.
  - The restricted extent $\xi_V$ (frame (ii) holds with $\xi_V$) and Gram functionals other than $\lambda_{\min}$ are not covered.
  - Add S3796 to `related` (coefficient-norm inequality).
- **F6 (S39063(b) Description, route §1.4).** The extent slack $(\frac{9(m+1)}{8m})^\ell$ becomes $(1+\frac1{2m})^{2\ell}$, and $1$ when $3\mid m$. So extent-form TG$''$/PG$_\theta$ (with $\ell=m^\theta$) are equivalent to the rank forms up to $1+o(1)$, which the old factor did not give.
- **F7 (S39064 Description, route §1.5 and hand-back, README).** "$k(m)\approx4.38\log_2m$" becomes "$k(m)\approx4.82\log_2m$ (the $P_4$ term dominates for $m\ge32$)", and "$\chi(\phi_m)=O(m^{1.74})$" becomes "$O(m^{1.91})$". "$k\approx4.4\log_2m$ matches $\nu,F,\xi,P_4$" becomes "matches $\nu,F,\xi$; $P_4$ needs $\approx4.82\log_2m$".
- **F8 (S39064 Reading 1).** Replace the upper-bound argument with the step-function argument (§1.5): $\chi(\phi_m)\ne\chi(W_m)$ for all but a sparse set of $m$.
- **F9 (S39065 check 3, route §2 check 3).** Replace "fails exactly in the stall world" with: AT$_3$($C$) forces $\chi_3\ge(\frac{4m}9)^{3/(1+C)}$, so it fails whenever $\chi_3<(\frac{4m}9)^{3/(1+C)}$ infinitely often. That includes $\chi_3\le m^{2+o(1)}$, but not every level $m^{2+\epsilon}$.
- **F10 (S39066).** Add S38192 to `uses` (or `related`). The proof is AT$_3$ ⇒ HT$_3$ ⇒ (S38192) TG ⇒ (S38191) TG$'$.
- **F11 (S39064 Reading 3, route §1.5 Reading 3, §1.7).** "A viable scalar law must restrict the base to the W-tower" is not enough. $W_3$-towers with $b\approx2.41\log_2m$ blocks match all four scalars *and* the W-shape $P_4\le F^2$, and are themselves W-towers (§1.5). The law must use $\Psi=W_m^{\otimes j}$ with the same $m$, or $W_m$-structure beyond scalars.
- **F12 (route §1.2, last paragraph).** "Scalar laws meet the heredity requirement of S38641 (use $\omega(1)$ units at once)" cites a heuristic that referee 08 found false as stated (Theorem S reads $\le3$ units). Drop it, or cite S38850 and say only that a scalar law is never asked to prove $W_3$- or $f_4$-growth.

**Proposed cards** (no card is written, since no Statement is wrong; ids S39160–S39189 are free for the coordinator):
- **P1** (theorem, NORM-BASED, PROVED in §1.1): $\nu(\phi)^2=\sup_{R,\Psi\ne0}F(\phi\otimes\Psi)/F(\Psi)$, so $F(\phi\otimes\cdot)$ is multiplicative for every partner iff $\nu(\phi)^2=F(\phi)$.
- **P2** (proposition, PROVED in §1.1): $\xi(W_m)=\frac{4m}9$ for $3\mid m\ge3$, and $\xi(W_m)\le\frac{4m}9(1+\frac1{2m})^2$ for all $m\ge3$. Hence $\xi(W_m\otimes\Psi)=\frac{4m}9\xi(\Psi)$ for every $\Psi$ when $3\mid m$.
- **P3** (theorem, NORM-BASED, PROVED in §1.5): the $W_3$-tower transfer. $\phi'_m=W_3^{\otimes b(m)}$ has $\nu^2,F\le\frac9{4m}$, $\xi\ge\frac{4m}9$, $P_4\le\frac{7m-6}{m^3}$ ($m\ge6$) and $P_4\le F^2$. So any growth law triggered by these scalars and uniform over W-tower bases of every block size gives $\chi(T^{\otimes n})\ge2^{c\sqrt n}$, via S3796 and S0302.

## Hand-back

Referee 15 (line 12, large-$m$ scalars): `attacks/round59-bk-star/15-referee-12.md`. Everything was re-derived by hand: no Bash, no numerics, nothing 2-adic, no web.
- **Verdicts.** S39060, S39061 and S39066 are Correct. S39062, S39063, S39064 and S39065 are Correct with fixes. Nothing is Wrong and there is no Gap, so **no new cards** were written; ids S39160–S39189 are unused.
- **S39060 stands:** $\nu(W_m)=\frac3{2\sqrt m}$, and $F(W_m\otimes\Psi)=\frac9{4m}F(\Psi)$ exactly for every $\Psi$, $m\ge3$.
  - Small cases $m=1,2,3$ check by hand.
  - It is consistent with the general failure of multiplicativity (Heimendahl–Heinrich–Gross for $\xi$, hence for $F$ by duality).
  - The method is the Bravyi et al. 2019 alignment argument, which already covers $T$ and $W_3$; novelty for $m\ge4$ is unchecked.
  - New, proved here: $\nu(\phi)^2=\sup_\Psi F(\phi\otimes\Psi)/F(\Psi)$, and $\xi(W_m)=\frac{4m}9$ for $3\mid m$ (triple planes). So the extent is exactly multiplicative across $W_m$ for $3\mid m$, and within $(1+\frac1{2m})^2$ otherwise; the card says $\frac98$.
- **S39061:** all of it checks ($N_1$ at $m=1..5$; $F(f_4)\ge\frac12-2^{-m/2}$; $\xi\le2+o(1)$).
- **S39062:**
  - RB$^{\rm w}$ (no loss term), $q_T=1$ and $P_4(W_m)=\frac{7m-6}{m^3}$ (multiplicative) are all re-derived.
  - Citing the 3-design property is acceptable: standard, marked, and nothing depends on it.
  - Fix: in (b), quantify $\phi$ universally.
- **S39063:**
  - Statement (a)–(d) is right but elementary; (b) and (d) are identities given S39060, and (c) is an instance of S38721.
  - The "restatement / any conditioning statement" headline is a meta-claim, SKETCH, valid only for span-independent scalars and forms (c), (d). The restricted extent $\xi_V$ and other Gram functionals escape the pinning.
- **S39064:**
  - $k(m)\approx4.82\log_2m$ ($P_4$ dominates), not $4.4$, and $\chi(\phi_m)=O(m^{1.91})$; the "ranks differ" argument is a non sequitur (fixed).
  - The match is one-sided: no $T$-power has W's profile $P_4\approx1.38F^2$.
  - Repair: $W_3^{\otimes b}$ with $b\approx2.41\log_2m$ matches all four scalars and $P_4\le F^2$. So scalar laws uniform over W-tower bases of *any* block size are still circular (via S3796 and S0302).
- **S39065/S39066:** well posed, and the reduction is right. AT$_3$ implies HT$_3$ (S38192's hypothesis), and the converse is unknown, so it is not progress. Fix the wording of check 3; add S38192 to `uses`.
- **Fixes:** F1–F12 in §3. Proposed cards P1 (sup formula for $\nu$), P2 (exact extent of $W_m$) and P3 ($W_3$-tower transfer) are in §3, for the coordinator.
