# Round 58, referee of line 03 (uncertainty on the new block)

Status: DONE. Referee of `03-uncertainty-on-the-new-block.md` and cards S38330-S38336.
- **Correct:** S38330, S38331, S38332 (Theorem RB), S38336.
- **Correct with fixes** (Description/front matter only; no Statement wrong): S38333, S38334, S38335 (well posed, restatement-checked).
- **Strengthened:** the product kill probability is exactly $\frac13(1-2^{-m})$, so product decompositions grow by $\to\frac32$ (S38500).
- **Proposed:** a weaker obstruction BK$^*$ (kills or merges under any admissible map), with reductions (S38501-S38503).
- TG$'$ is not proved, and the window is unchanged.

## 0 Inputs read

`00-brief.md`; `03-uncertainty-on-the-new-block.md` (full); all seven cards in `cards-03/` (S38330-S38336); round 57 `cards-16/S38190`, `cards-16/S38191`, `cards-11/S38016`; line 01 `cards-01/S38252` and `01-near-full-rigidity.md` §1.0-1.4 (Lemma C, Theorems F, S, Prop B); ledger `INDEX.md` row S2303 and `ledger/cards/S2303-...md`; `ledger/TEMPLATE.md`. Everything below was checked by hand; no code, no numerics beyond hand arithmetic.

Working notes (verdicts in §2):
- S38331(i), (ii), (iii): checked line by line, plus exact small cases $m=1,2,3$ (§1.1).
- Exact product kill probability found: $p_t=\frac13(1-2^{-m})$ for every product term (q-binomial count, §1.1), so RB for products gives the factor $\frac{3(1-40/m)}{2+2^{-m}}\to\frac32$, not only $\frac65$.
- S38332 (RB): proof correct; sanity checks pass, including exact equality for a stabilizer $\phi$ in place of $W_m$ (§1.2).

## 1 Checks

### 1.1 S38331 (random stabilizer bras)

**(i) Kill formula.** $|\sigma\rangle\langle\sigma|=2^{-m}\sum_{g\in\hat S_\sigma}g$, so $\|\langle\sigma|_Ct\|^2=2^{-m}\sum_{g\in\hat S_\sigma}\langle t|g\otimes I|t\rangle$, and $\langle t|P|t\rangle=\pm1$ if $\pm P\in G_t$, else $0$. The surviving terms are indexed by $J=S_\sigma\cap L_t$. Is $\chi_\sigma\chi_t$ a character of $J$? Fix Hermitian representatives. For commuting $g,h$, $gh=\omega(g,h)\widehat{gh}$ with $\omega=\pm1$, and $\chi_\sigma(gh)=\omega\chi_\sigma(g)\chi_\sigma(h)$, and the same holds for $\chi_t$. The two cocycles cancel in the product, so it is a genuine character. The sum vanishes iff that character is nontrivial. The stabilizer states with Lagrangian $S$ form a torsor under $\hat S$ ($2^m$ sign choices). Restriction $\hat S\to\hat J$ is onto, so $\chi_\sigma\chi_t|_J$ is uniform on $\hat J$ and trivial with probability $2^{-\dim J}$. The identity $\dim L_t=m-r_t$ is Fattal et al. **Correct.**

**(ii) Bounds.** $\Pr[v\in S]=\frac{1}{2^m+1}$: the Lagrangians containing $v$ correspond to the Lagrangians of $v^\perp/v$. For an isotropic plane $U$, $\Pr[U\subseteq S]=\frac{1}{(2^{m-1}+1)(2^m+1)}$. Both are correct. In the Bonferroni step, two distinct nonzero vectors of $L_t$ span an isotropic plane. Then $\binom{2^\ell-1}2\frac1{(2^{m-1}+1)(2^m+1)}\le x^2$ reduces to $(2^\ell-2)(2^m+1)\le(2^\ell-1)(2^m+2)$, whose difference is $2^\ell+2^m>0$. **True.** For $1\le\ell\le m-1$ we get $x<\frac12$ and $x\ge\frac{2^{-r}}3$, so $p_t\ge\frac x4\ge\frac{2^{-r}}{12}$, and $p_t\le x<2^{-r}$. **Correct.** For $r_t=m$, $J=0$ and $p_t=0$. **Correct.**

**Products: exact value.** By Clifford transitivity, $p_t=\Pr[\langle\sigma|0^m\rangle=0]$. We need the number of stabilizer states $\sigma$ with $0\in F_\sigma$. The support is a linear $k$-space ($\binom mk_2$ choices). Normalising $\sigma(0)=1$ leaves $4^k2^{\binom k2}$ phases. The Gaussian binomial theorem $\sum_k\binom mk_2 2^{\binom k2}z^k=\prod_{i=0}^{m-1}(1+2^iz)$ at $z=4$ gives $\prod_{i=2}^{m+1}(2^i+1)$. Dividing by $N_m=2^m\prod_{i=1}^m(2^i+1)$:
$$\textstyle 1-p_t=\frac{2^{m+1}+1}{3\cdot2^m},\qquad p_t=\frac{2^m-1}{3\cdot2^m}=\frac13(1-2^{-m})\quad(r_t=0).$$
Checks: $m=1$ gives $\frac16$, since only $|1\rangle$ of the 6 states is orthogonal to $|0\rangle$. $m=2$ gives $\frac14$: of the 60 states, 32 have full support, 24 codimension 1 and 4 codimension 2, so $\mathbb E2^{-c}=\frac{32+12+1}{60}=\frac34$. $m=3$ gives $\frac7{24}$: of the 1080 states, the counts are $512,448,112,8$, and $\mathbb E2^{-c}=\frac{765}{1080}$. The card's $\frac16\le p_t<0.59$ is **correct** but loose; its "limit $\frac13$" is the $m\to\infty$ value of this formula.

**(iii) $\Pr[\langle\sigma|W_m\rangle=0]\le40/m$.** Checked step by step:
- Given the codimension $c$, the support is uniform: $\mathrm{AGL}_m$ acts transitively on flats and preserves the measure.
- Given the support $F$, the phase is uniform on the torsor of $\mathbb Z_4$-quadratics on $F$. Restricting $c+\ell\cdot x+2q(x)$ through an affine map keeps that form, by $\bigoplus_kz_k\equiv\sum z_k-2\sum_{k<k'}z_kz_{k'}\pmod 4$.
- The unit vectors are affinely independent, so the rows $(1,y^{(i)})$ are independent mod 2. Some maximal minor is then odd, hence a unit mod 4, so the map is onto $\mathbb Z_4^s$. Up to a global phase the values are i.i.d. uniform in $\{\pm1,\pm i\}$.
- $u=a+b$ and $v=a-b$ are independent fair signs, so $\Pr[\sum=0\mid s]=(\binom s{s/2}2^{-s})^2\le\frac2{\pi s}$.
- For distinct $x,y$, $\Pr[x,y\in F]=2^{-c}\frac{2^{m-c}-1}{2^m-1}\le2^{-2c}$. This holds because $2^m-2^c\le2^m-1$, and it gives $\mathrm{Var}\,s\le\mu_c$.
- Chebyshev gives the conditional bound $(4+\frac4\pi)2^c/m$.
- $\Pr[c]/\Pr[0]=2^{-c-\binom c2}\binom mc_22^{-c(m-c)}\le3.47\cdot2^{-c(c+1)/2}$, using $\prod_{j\ge1}(1-2^{-j})^{-1}\approx3.4627$.
- The total is $\frac{5.28\cdot2.32}m\sum_c2^{c(1-c)/2}\approx\frac{12.25\cdot2.642}{m}<\frac{33}m$.

**Correct.** Small cases: $m=1$ gives $\frac16$ and $m=2$ gives $\frac14$ ($W_2$ is a stabilizer state). Both are trivially within $40/m$.

**Small cases of (i), (ii).** Take $m=2$ and $t=\Phi^+_{c_1y}\otimes|0\rangle_{c_2}$, so $r_t=1$ and $L_t=\langle Z_{c_2}\rangle$. The formula gives $p_t=\frac12\cdot\frac15=\frac1{10}$. Directly, $\langle\sigma|_Ct=0$ iff $\sigma(\cdot,0)\equiv0$ iff $\sigma=\phi\otimes|1\rangle$: 6 of the 60 states, so $\frac1{10}$. This lies in $[\frac1{24},\frac12]$. ✓ For $m=1$ and a Bell pair across the cut, $r_t=m$ and $p_t=0$: $\langle\sigma|_c\Phi^+=\bar\sigma_y\ne0$. ✓ A product with $m=1$ gives $p_t=\frac16$ (exact, and the lower bound is attained). ✓

### 1.2 S38332 (Theorem RB)

**Proof.** Take $\sigma$ with $\langle\sigma|W_m\rangle\ne0$. Then $(\langle\sigma|_C\otimes I)(W_m\otimes\Psi)=\langle\sigma|W_m\rangle\Psi$, and each $\langle\sigma|_Ct$ is a stabilizer state or $0$. So $\Psi$ lies in the span of the survivors and $N(\sigma)\ge\chi(\Psi)$. This holds for any spanning set, with or without $c_t\ne0$. Averaging: $\sum_t(1-p_t)=\mathbb EN\ge\mathbb E[N\mathbf 1_{\ne0}]\ge g\Pr[\ne0]$. For the "moreover" part, $\max_{\sigma:\ne0}(K-N)\ge\mathbb E[\mathbf 1_{\ne0}(K-N)]\ge\sum p_t-K\Pr[=0]$. **Correct.** The proof never uses that the left factor is $W_m$, except through $\Pr[\langle\sigma|W_m\rangle\ne0]$. So for every vector $\phi$ on $C$:
$$\chi(\phi\otimes\Psi)\ \ge\ q_\phi\,\chi(\Psi)+\sum_tp_t,\qquad q_\phi=\Pr_\sigma[\langle\sigma|\phi\rangle\ne0]\qquad(\text{generalized RB}).$$

**Sanity checks (all pass).**
- (a) $\phi=s_0$, a stabilizer state, with the decomposition $\{s_0\otimes\psi_t\}$: $q=1-p^{\rm prod}_m$ and every $p_t=p^{\rm prod}_m$, so RB reads $g\ge(1-p)g+pg$. *Equality*: the averaging is lossless there.
- (b) $\chi(T^{\otimes2})=\chi(T)$ ($m=1$, $\phi=\Psi=T$). $T$ is orthogonal to none of the 6 one-qubit stabilizer states, so $q_T=1$ and RB forces $\sum p_t=0$. Both terms must then be maximally entangled across the cut, and indeed $T^{\otimes2}=(|00\rangle+i|11\rangle)+e^{i\pi/4}(|01\rangle+|10\rangle)$. There is a one-line direct proof: a product term $|s\rangle_c\otimes t'$ is killed by $\langle s^\perp|_c$, which is not orthogonal to $T$, and that would give $\chi(T)\le1$. The same argument applies to $\chi(T^{\otimes6})=\chi(T^{\otimes5})=6$: no term of a 6-term decomposition of $T^{\otimes6}$ is a product across any single qubit. RB is the quantitative average of this kill argument.
- (c) $\Psi$ a stabilizer state: RB gives $\lceil m/2\rceil\ge(1-\frac{40}m)+\sum p_t$. For the pair decomposition, $\frac m2\ge1+\frac m6(1-2^{-m})$. ✓
- (d) Pair decomposition $\otimes$ optimal: $K=\frac m2g\ge\frac32g$. ✓
- (e) Line 01's unkillable family $t_\pi$ (Prop B(i), $r=m$): $p=0$, consistent.
- (f) Uniformity: RB gives growth only through the low-entanglement mass $\sum_tp_t$. It never forces growth for maximally entangled decompositions, so it does not give the uncapped uniform TG that S38190 check (5) flags as too strong. There is no conflict with $\chi(T^{\otimes N})\le2^{0.3963N}$, with junk codes, or with S37700.

**Corollaries.** RB1 is correct. The exact $p^{\rm prod}_m$ of §1.1 strengthens it to
$$K\ \ge\ \frac{3(1-40/m)}{2+2^{-m}}\,\chi(\Psi)\ \longrightarrow\ \tfrac32\chi(\Psi)\qquad(\text{all terms products across }C|R),$$
written as the new card S38500. RB2 is correct. Its side claim "$r_t\ge1$ for all but a $24(\delta+\frac{40}m)$ fraction" is true but loose: by the exact product value, products are at most a $\frac{\delta+40/m}{p^{\rm prod}_m}\le3(1+2^{1-m})(\delta+\frac{40}m)$ fraction.

The route file's added remark has a gap: "the slices of almost every term over the unit vectors are related by nontrivial twists" does not follow from $r_t\ge1$. An affine $\tau_t$ can be constant on the odd-weight hyperplane, which is the affine hull of $E$, while nonconstant on $P_t$. It follows when $r_t\ge2$ and the unit vectors in $P_t$ affinely span a hyperplane of $P_t$ or all of it. Near-fullness alone is not enough, because $n_t\ge(1-\eta)m$ unit vectors span a flat of codimension up to $\eta m+1$ in $P_t$. For near-full terms the statement holds instead by line 01's Theorem F(c),(e), a separate argument through untwisted triples. This remark is not on any card.

**Comparison with line 01 (S38252).** Line 01 proves $|T|-g\ge\frac17\sum2^{-r_t}-\frac{3|T|}{7(m-1)}$. It averages $\langle e_i|$ (weight $\frac37$) and the two-point bras $\langle e_i|+\alpha\langle e_i+e_j+e_k|$ (weight $\frac47$, $Q=I$). Both are stabilizer bras on $C$ that are never orthogonal to $W_m$. So line 01's Theorem S is another instance of the same method (a bra distribution on $C$ fixed in advance), and the two laws are the same theorem up to constants:

| | entangled terms | products | loss |
|---|---|---|---|
| line 01 | $\frac172^{-r}$ (better) | $\frac76$ | $\frac{3K}{7(m-1)}$ (better: no $\Pr[\perp W]$ term, since the bras avoid $W^\perp$) |
| line 03 | $\frac1{12}2^{-r}$ | $\frac65$ as stated, $\to\frac32$ exact | $\frac{40}m\,g$ |

Neither contradicts the other. The best combined statement takes the better bound for each regime. Notation clash for the coordinator: line 01's $L_t$ is the frame (a Lagrangian on $R$) and its $\kappa_t$ is a collision count, while line 03's $L_t$ is the $C$-local group and its $\kappa_t$ a constant. Line 01's twisted maps $F_{i,x,Q,\alpha}$ with $Q\ne I$ act on $R$ as well, so they lie **outside** the class covered by line 03's sharpness proposition S38334 (§1.5).

### 1.3 S38330 (normal form)

By S38016(a), which is a general statement about a stabilizer state on $A\cup R$ and needs none of that card's $\Psi$-hypotheses, all slices $\langle x|_Ct$ with $x\in P_t$ are nonzero and share one Lagrangian $M_t$ up to signs. Each slice is therefore a multiple of an eigenbasis vector $U_t|\lambda\rangle$.

Then $(I\otimes U_t^\dagger)t$ is a stabilizer state with exactly one nonzero entry per column $x\in P_t$. Its support is an affine flat that is the graph of a map over the flat $P_t$, and such a map is affine. The phase is a $\mathbb Z_4$-quadratic on the flat, hence on $P_t$.

Schmidt rank: rows with different $\tau$-values have disjoint supports, and rows with the same value are proportional. So the rank is $|\tau(P_t)|=2^{\dim\mathrm{Im}}$, which gives $\mathrm{rank}\,\tau_t=r_t$. **Correct.**

- (a) Any function on an $r$-dimensional affine flat is a combination of $2^r$ characters of its direction space. Pulled back through $\tau$, these give $(-1)^{\xi\cdot\tau}$. ✓
- (b) $\overline{(U_t^\dagger b)(\tau(x))}$ is $\mathbf 1_\Lambda(\tau x)$ times a $\mathbb Z_4$-quadratic in $\tau(x)$. Composition with an affine map keeps both forms (the mod-4 identity of §1.1). The phase extends from a flat to $\mathbb F_2^C$, and $\mathbf 1_F$ of codimension $c$ is $2^{-c}$ times a sum of $2^c$ signed characters. ✓
- (c) On the image flat $\lambda_0+D$, $\mathbf 1[\mu=\lambda]=2^{-r}\sum_{\xi}(-1)^{\xi\cdot(\mu-\lambda)}$, with $\xi$ running over representatives of $\mathbb F_2^R/D^\perp$. The resulting $R$-factors $U_t\sum_{\lambda\in\lambda_0+D}(-1)^{\xi\cdot\lambda}|\lambda\rangle$ are stabilizer states, and so are the $C$-factors $e_{t,\xi}$. ✓

$r_t=0$ iff $\tau$ is constant iff $t$ is a product. ✓ The lemma is the standard affine form of a stabilizer state's Schmidt decomposition; it is correct as stated. Hygiene: `uses` lists S2303, which the Statement does not use (it belongs in `related`). S38016 is a round-57 card that has not been adopted yet.

### 1.4 S38333 (Proposition U)

**(a)** Pairing with a stabilizer $b$ gives $\langle b|\Psi\rangle W_m=\sum_tc_t\langle b|_Rt$. Each nonzero piece is a stabilizer function of support codimension $c_t(b)$, and by S38330(b) it is a combination of $2^{c_t(b)}$ full-support $\mathbb Z_4$-quadratic phases. S2303(2) gives $m=|\mathrm{supp}W_m|\ge2^m/\mathcal B(s)$, i.e. $12\sqrt{s\log_2(2s)}\ge m-\log_2m$. Since $s\mapsto s\log_2(2s)$ is increasing, $s\ge s_0(m)$. The displayed lower bound for $s_0$ follows from the case split $s\le m^2$ / $s>m^2$. **Correct.**

**(b)** Contracting with $\langle e_1|$ gives $\Psi=\sum c_ts_t(e_1)\psi_t\in V_R$, so $D\ge g$. The map $f\mapsto(c_tf(\psi_t))_t$ is injective on $V_R^*$ once terms with $c_t=0$ are dropped (the Statement should say $c_t\ne0$, or drop such terms first). It maps $\{f:f(\Psi)=0\}$, of dimension $D-1$, into the relations of the $s_t$, which have dimension $K-d$. $W_m\in\mathrm{span}\{s_t\}$ gives $d\ge\chi(W_m)=\lceil m/2\rceil$; this uses **S0030**, which is missing from `uses`. The full-support case follows from S2303(2). **Correct.**

The "Reading" is heuristic, as the route file says ("at best"), and the title's "is additive" is an interpretation, not a theorem. The card's sentence "[[S38332]], which supersedes (b)" is **false as a comparison**: (b) gives $g+\lceil m/2\rceil-1$, which beats $\frac32g$ (exact RB1) for $g<m$. The full-support form $g+s_0(m)-1$ beats it for $g\lesssim2s_0(m)=\Theta(m^2/\log m)$, which includes the bottom of the window $[m^{4/3},m^{2+\epsilon})$. Fix: "RB1 supersedes (b) only for $\chi(\Psi)\gtrsim m$ (general products) or $\gtrsim m^2/\log m$ (full-support products)".

With $c_t=0$ terms allowed, the Statement still holds: dropping $z$ zero terms lowers $K$ by $z$ and $d$ by at most $z$. **No Statement fix is needed.**

### 1.5 S38334 (sharpness)

- $\mathrm{Sp}_{2m}(\mathbb F_2)$ is transitive on nonzero vectors, so a uniform isotropic $L$ of dimension $\ell$ contains a fixed $v\ne0$ with probability $\frac{2^\ell-1}{4^m-1}$.
- For each $\sigma$, $\Pr_L[S_\sigma\cap L\ne0]\le\mathbb E_L|(S_\sigma\cap L)\setminus0|=(2^m-1)\frac{2^\ell-1}{4^m-1}=\frac{2^\ell-1}{2^m+1}$.
- Averaging over $\mathcal D$ and picking $L$ below the mean is valid. ✓
- Realization: $\bigotimes_{k\le r}\Phi^+_{c_ky_k}\otimes|0\rangle$ has $C$-local group exactly $\langle Z_c:c\notin\{c_k\}\rangle$. Any product involving a Bell generator is nontrivial on some $y_k$, and $Z_{y'}$ with $y'\ne y_k$ cannot cancel it.
- Cliffords on $C$ are transitive on isotropic subspaces. Pauli conjugation realizes every sign character of $L$, because $P\mapsto\langle P,\cdot\rangle|_L$ is onto $L^*$.
- Kill implies $S_\sigma\cap L\ne0$ by S38331(i). **Correct.**

**Scope (wording fix, not a math error).**
1. The statement is a **per-term** worst case. For each fixed $\mathcal D$ there is *a term* of entanglement $r$ that it kills with probability $<2^{-r}$. It does not show that RB's inequality is nearly attained by any actual decomposition of $W_m\otimes\Psi$, since the bad terms must also sum to $W_m\otimes\Psi$. Line 01 Prop B(ii) has the same character. "RB is sharp" should read: "the per-term guarantee $\frac1{12}2^{-r}$ of the uniform distribution is optimal up to the factor 12 among bra distributions on $C$ fixed before $T$, as a function of $r_t$ alone".
2. The class is $\langle\sigma|_C\otimes I_R$ with stabilizer $\sigma$. Admissible maps that also act on $R$ are not covered: line 01's $F_{i,x,Q,\alpha}$ with $Q\ne I$, and controlled-Pauli Cliffords followed by a bra (line 01 Lemma C, Remark 1).
3. S38335 check 2's "by Proposition S, $\mathcal D$ must depend on $T$" overstates in the same way. Read: "a fixed $\mathcal D$ whose per-term guarantee depends only on $r_t$ cannot exceed $2^{-r_t}$".

### 1.6 S38335 (BK) and S38336 (BK $\Rightarrow$ TG$'$)

**S38336.** If $\chi(W_m^{\otimes(j+1)})\ge m^{2+\epsilon}$, the minimum is at most the left side. Otherwise, contracting $\sum c_tt=W_m^{\otimes(j+1)}$ with $\langle\sigma|_C$ gives $\langle\sigma|W_m\rangle W_m^{\otimes j}\ne0$ as a combination of at most $(1-\delta')|T|$ stabilizer states. So $\chi(W_m^{\otimes(j+1)})\ge\frac1{1-\delta'}\chi(W_m^{\otimes j})=(1+\delta)\chi(W_m^{\otimes j})$. The $j$-range, $\epsilon\in(0,1]$ and $m_0$ match S38190 verbatim. S38191 then gives S0023 (refereed in round 57). **Correct.** Card hygiene: S38191 and S0023 are cited in the Description; `uses: [S0001, S0004]`, `assumes: [S38335]`, `concludes: [S38190]` are right.

**S38335, well-posedness and restatement checks.** The Statement is well posed: an existential over optimal decompositions, blocks and stabilizer $\sigma$, with the same constants as TG$'$.
- Check 1 (BK is not TG$'$; the converse is unknown): correct. Growth can come with $N(\sigma)=|T|$ for every $\sigma$ if the contracted decompositions are wasteful.
- Check 2 (averaged form): correct, with the overstatement of §1.5(3).
- Check 3 (CP): verified. If $\epsilon g\otimes I\in G_t$ and $\epsilon g\sigma=-\sigma$, then $\langle\sigma|_Ct=-\langle\sigma|_Ct=0$. The $(-1)$-eigenspace of $\epsilon g$ is a stabilizer code spanned by its stabilizer states, and $\Pi_-W_m\ne0$, so some such $\sigma$ has $\langle\sigma|W_m\rangle\ne0$.
- Check 3 (LE): **slightly off**. RB's kill bound is $\frac1{12}\sum_{t:r_t<m}2^{-r_t}-\frac{40}m|T|$, and terms with $r_t=m$ are never killed. (LE) must sum over $r_t<m$, or carry the slack $+\frac{2^{-m}}{12}$. The same slip is in the route file's hand-back line "Window: ... closed".
- Check 4 (the $T^{\otimes2}$ analogue fails): correct.
- Check 5 (uncapped uniform version too strong): correct.
- Citation slip: the claim "a counterexample must have, for every block, almost all terms entangled at level $\to\infty$" follows from RB's *moreover* clause applied with $\delta'\to0$, not from S38332(b), which concerns $K<(1+\delta)\chi(\Psi)$.

**Attempts to break BK.**

(1) *Constructions.* BK is existential over **optimal** decompositions. A construction can refute it only if it is proved optimal, and no tower decomposition in the window is. For the record:
- *Product decompositions* (tensor products of per-block decompositions of $W_m$): every term is a product across every block. With pair states, $\sigma=|e_1\rangle$ kills a $1-1/\lceil m/2\rceil$ fraction. For any product family, RB's moreover clause with the exact $p^{\rm prod}_m$ gives a $\frac13-o(1)$ kill fraction. BK's conclusion holds.
- *Code trees / junk codes* (S38090, S38222, line 04 S38370): leaves are products across registers. When $C$ is a register, every term is a product across $C|R$, and the same $\frac13-o(1)$ applies. When $C$ is inside a larger register, the answer depends on the leaf decompositions; S38090 is at $m=3$, where BK is not asked.
- *Spread and box decompositions*: not read, since their exact paths are not available; line 04 did not read them either. By S38190 check (6) they multiply by about $m/2$ per factor, so they are far from any stagnating step, and are irrelevant to BK unless proved optimal.
- *Line 01's $t_\pi$ family*: unkillable, but not a decomposition.

(2) *Structural risk (the real one).* BK fails for a decomposition all of whose terms have trivial $C$-local group on every block, as both terms of $T^{\otimes2}$ do. For $(j+1)m$ qubits with $j\ge1$, generic stabilizer states are of this kind. Nothing known excludes optimal tower decompositions made of them: RB2 and line 01 F(e) push stagnating decompositions *towards* this regime, and line 01 Prop B(ii) shows the kill inequalities alone are satisfiable there. So BK may fail even if TG$'$ holds, whenever growth comes from wasteful contractions rather than kills. **BK is not known even below $m^{4/3}$, where TG$'$ is proved**: S37700's descent produces no kill bra. A natural calibration target is BK at $j=1$ ($W_m^{\otimes2}$, rank $\le m^2/4$).

(3) *A weaker sufficient form.* The proof of S38336 uses only that the contraction is admissible (stabilizer states go to stabilizer states or $0$), that its image of $W_m^{\otimes(j+1)}$ has rank $\ge\chi(W_m^{\otimes j})$, and that the number of **distinct rays** among the nonzero images is at most $(1-\delta')|T|$.
- *Merges count as much as kills.* Product decompositions show that merges are the natural mechanism. Every $\langle\sigma|_C$ maps all $\lceil m/2\rceil$ terms $s_a\otimes s_b$ with the same $b$ to multiples of $s_b$, even for a full-support $\sigma$ that kills nothing. This is exactly the "sharing of factors" behind the factor $m/2$, and BK as stated does not see it.
- *Admissible maps acting on $R$* (line 01's twisted contractions) can be allowed too.

This gives Conjecture BK$^*$ (card S38501). It is implied by BK (S38503), it implies TG$'$ (S38502), and it is still false for the $T^{\otimes2}$ analogue, where no admissible map collapses the two maximally entangled terms. I recommend BK$^*$ as the open card in place of, or beside, BK.

## 2 Verdicts per card

| card | verdict | reason |
|---|---|---|
| S38330 normal form | **Correct** | Standard affine Schmidt form; (a)-(c) checked (§1.3). Hygiene: S2303 belongs in `related`, not `uses`. |
| S38331 random bras | **Correct** | (i) character-sum criterion, (ii) both bounds, (iii) $<33/m$, all checked line by line, plus exact cases $m=1,2,3$ (§1.1). The product bound $\frac16\le p_t<0.59$ is loose; the exact value is $\frac13(1-2^{-m})$ (new card S38500). |
| S38332 Theorem RB | **Correct** | The averaging proof is airtight; it holds for any $\phi$ in place of $W_m$, with $q_\phi$ (§1.2). It is exact for stabilizer $\phi$ and reproduces $\chi(T^{\otimes2})=\chi(T)$, with both terms forced to be maximally entangled. RB1 can be improved to factor $\to\frac32$ (S38500). Same theorem as line 01's S38252 up to constants; no contradiction. |
| S38333 Prop U | **Correct with fixes** | (a) and (b) are proved. Fixes: add S0030 to `uses`; the Description's "S38332 supersedes (b)" is false for $\chi(\Psi)\lesssim m$ (general) and $\lesssim m^2/\log m$ (full support); the title's "is additive" is an interpretation. |
| S38334 sharpness | **Correct with fixes** (wording) | The math is right. "Sharp" means a per-term worst case among $C$-only stabilizer-bra distributions fixed before $T$, as a function of $r_t$ alone. It does not cover maps acting on $R$ (line 01's twisted contractions), and it does not show RB is attained by any decomposition. |
| S38335 Conj BK | **Correct as a conjecture** (well posed, restatement-checked), with fixes | Check 3 (LE) needs $\sum_{r_t<m}$ or a $2^{-m}/12$ slack. Check 2 overstates "must depend on $T$". The counterexample claim cites (b) instead of the moreover clause. Risk: BK can fail for kill-free optimal decompositions even if TG$'$ holds, and it is unknown even below $m^{4/3}$. A weaker form, BK$^*$ (kills or merges, admissible maps), is proposed (S38501-S38503). |
| S38336 BK $\Rightarrow$ TG$'$ | **Correct** | Verbatim match of constants and range with S38190; S38191 then gives S0023. |

Route file (`03-uncertainty-on-the-new-block.md`): all PROVED labels stand. Two remarks overstate:
- "slices over the unit vectors are related by nontrivial twists" (§1.2 of this report);
- "$r_t\ge1$ for all but a $24(\delta+\frac{40}m)$ fraction" is true but loose; $3(1+2^{1-m})(\delta+\frac{40}m)$ holds.

Window statement: unchanged unconditionally. **Correct.**

## 3 Fixes

No Statement is wrong, so no card is superseded. The fixes are to Descriptions and front matter, which the coordinator can apply at adoption, plus four new cards.

1. **S38330**: move S2303 from `uses` to `related`.
2. **S38331**: Description may add the exact product value $p_t=\frac13(1-2^{-m})$ (S38500), which replaces "$\frac16\le p_t<0.59$" in every use.
3. **S38332**: Description, "products give $\frac65$" becomes "$\frac65$; exactly $\frac{3\cdot2^m}{2^{m+1}+1}(1-\frac{40}m)\to\frac32$ by S38500". Add the remark that the proof holds for any $\phi$ on $C$ with $q_\phi=\Pr[\langle\sigma|\phi\rangle\ne0]$ (S38500(b)). Add line 01's S38252 to `related`.
4. **S38333**: add S0030 to `uses`. Replace "which supersedes (b)" with "which supersedes (b) only for $\chi(\Psi)\gtrsim m$ (general products) or $\chi(\Psi)\gtrsim m^2/\log m$ (full-support products)".
5. **S38334**: in the Description, "[[S38332]] is the full content of that method" becomes "the per-term guarantee of [[S38332]] is optimal up to the factor 12, as a function of $r_t$ alone, among stabilizer-bra distributions on $C$ fixed before $T$; maps acting on $R$ (line 01's twisted contractions) are not covered, and nothing shows RB is attained by an actual decomposition".
6. **S38335**: in (LE), replace $\sum_t$ by $\sum_{t:r_t<m}$; "by [[S38332]](b) a counterexample must have" becomes "by the last clause of [[S38332]] a counterexample must have"; add `related: S38501`. The route file's check 2 sentence "$\mathcal D$ must depend on $T$" becomes "a $T$-independent $\mathcal D$ with a guarantee depending only on $r_t$ cannot exceed $2^{-r_t}$".
7. **Route file**: weaken the unit-vector twist remark (§1.2) and the $24(\ldots)$ fraction as in §2.
8. **Coordinator, merging lines 01 and 03**: S38252 and S38332 are one theorem, a fixed bra distribution on $C$, with different constants. Keep both or state the combined best:
   - entangled terms $\frac17 2^{-r}$ with loss $\frac{3K}{7(m-1)}$ (line 01);
   - products $\to\frac32$ (S38500).
   Resolve the $L_t$ / $\kappa_t$ notation clash (§1.2).

**New cards** (in `cards-08/`):
- S38500 (theorem, proved here): exact product kill probability $\frac13(1-2^{-m})$; the generalized random-bra count for any $\phi$; product decompositions of $\phi\otimes\Psi$ have $|T|\ge\frac{3\cdot2^m}{2^{m+1}+1}q_\phi\chi(\Psi)$, and $q_{W_m}\ge1-\frac{40}m$.
- S38501 (conjecture): BK$^*$, the kill-or-merge form under admissible maps; weaker than BK.
- S38502 (reduction, proved): BK$^*\Rightarrow$ TG$'$.
- S38503 (reduction, proved): BK $\Rightarrow$ BK$^*$.

## Hand-back

**Verdicts.**
- S38330 normal form: Correct.
- S38331 random bras: Correct. (i) is a character-sum criterion, (ii) both bounds hold, (iii) gives $<33/m$; checked at $m=1,2,3$ and on a Bell pair across the cut.
- S38332 Theorem RB: Correct, and holds for any $\phi$ in place of $W_m$. It is lossless for stabilizer $\phi$, forces both terms of $\chi(T^{\otimes2})=\chi(T)$ to be maximally entangled, and contradicts nothing known. It is the same theorem as line 01's S38252 up to constants: line 01 has the better constant for entangled terms, line 03 the better one for products.
- S38333: Correct with fixes. "Supersedes (b)" is false for $\chi(\Psi)\lesssim m$ (general products) and $\lesssim m^2/\log m$ (full-support products); S0030 is missing from `uses`.
- S38334: Correct with fixes. The sharpness is a per-term worst case among $C$-only stabilizer-bra distributions; maps acting on $R$ are not covered.
- S38335 BK: Correct as a conjecture, with fixes: (LE) must sum over $r_t<m$; one citation and one sentence overstate. Risk: BK can fail for kill-free optimal decompositions even if TG$'$ holds, and it is unknown even below $m^{4/3}$.
- S38336: Correct.

**Cards written** (in `cards-08/`):
- `S38500-exact-product-kill-probability-one-third-and-product-decompositions-grow-by-three-halves.md` (proved): $p^{\rm prod}=\frac{2^m-1}{3\cdot2^m}$; generalized count; product factor $\frac{3\cdot2^m}{2^{m+1}+1}(1-\frac{40}m)\to\frac32$.
- `S38501-Conj-BK-star-kill-or-merge-under-an-admissible-map-on-an-optimal-W-tower-decomposition.md` (stated).
- `S38502-BK-star-implies-TG-prime.md` (proved reduction).
- `S38503-BK-implies-BK-star.md` (proved reduction).
