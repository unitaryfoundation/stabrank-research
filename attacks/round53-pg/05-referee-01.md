# Referee of line 01 (round 53): `01-pg-from-E-structure.md` and `cards-01/` (S35220–S35232)

**Status:** DONE. All thirteen cards checked line by line against Sections 1.0–1.7 of the attack file. **No card Statement is wrong**, so no corrected card is written (`cards-05/` unused, ids S35380–S35409 unused). The mathematics holds: the support form, the random-phase shadows, $S_2(K)\le8K^2$, $S_3(K)\le\frac{256}3K^3$, $S_3(K)\le\frac{32}3S_2(2K)^{3/2}$, $N(K)\le\frac{2048}3K^3$, $N_2(K)\le32K^2$, the class bound, both equivalences DL$\Leftrightarrow$PG, and the layer-2 junk tools. Findings: (1) **S35220 duplicates two ledger cards**, [[S0317]] (its $k=1$ clause, refereed) and [[S33171]] (the case $\zeta=0$, proved in Lean); (2) **the minimum-degree normalisation of Section 1.6** (labelled PROVED, repeated in S35227) **has a gap**: a counterexample to the step as written, and a corrected proof, are in Section 2; (3) overclaims and one constant in Descriptions (fixes F1–F11).

## 0 Inputs read

- `00-brief.md`; `01-pg-from-E-structure.md` in full; all 13 cards of `cards-01/`. The file names are not given in the attack file; they were recovered from the vault's recent-files list. Two of them: `S35220-weighted-W-law-weight-one-layer.md`, `S35221-random-phase-shadow-lemma.md`.
- Ledger cards: S0030, S0031, S0311, S0317, S33171, S35180, S34131, S34730, S34731, S34733, S34739, S34740, S1125. INDEX rows S0001–S0049, S32800–S33190, S34137–S34490, S34645–S35212.
- Round 52: `74-pg-goal-chain.md` Sections 1–2. Nothing there conflicts with a polynomial $N(K)$: the wall is about the generic uncertainty statement [[S34255]], not about $N$. `68-bounded-E-multiplicity.md` was not re-read: its normalisation (N1) is reproved inside Lemma 1.0, and the cards S34730, S34731, S34733 were read.
- Line 04 cards S35346 and S35350 (overlaps only).

## 1 Verdicts

### Lemma 1.0, the support form (carded by line 04; used by S35223, S35224, S35232): Correct

$f'=\frac12(1-Z^{\otimes n})f$ has at most $K$ terms and equals $f$ on $\mathrm{Odd}$. For odd $x$, $\frac12(1+i\cdot i^{|x|})$ is $1$ at $|x|\equiv3$ and $0$ at $|x|\equiv1\pmod4$. So $g=f\mathbf 1_M$, which is supported on $M\setminus E=\Lambda_3$ because $f|_E=0$, and $\chi(g)\le2K$ because $S^{\otimes n}$ is Clifford. At layer 2, for even $x$, $\frac12(1-i^{|x|})$ is $1$ at $|x|\equiv2$ and $0$ at $|x|\equiv0$. Both sandwiches $S_k(K)\le N_k(K)\le S_k(2K)$ hold for every $K$. The case $f|_{\Lambda_3}=0$ is trivial.

### S35220, weighted W law: Correct, but a duplicate (do not adopt)

The proof is right. [[S0031]] is stated for an arbitrary vector $\psi$. Its proof writes $\psi$ as $\chi(\psi)$ terms and kills one non-basis term with a Pauli from that term's stabilizer group, so arbitrary nonzero weights are allowed. Case $|a|\ge2$: a point $e_k+a$ has $x_i=0$ only if $k=i$, and $x_j=0$ only if $k=j$, so $\langle00|_{ij}$ kills $Ph$. Case $a=e_i$: $\langle0|_iPh$ is supported on the zero string of the other $n-1$ qubits, which the odd projector kills. Then $\Psi\Pi_{\pm P}h=\frac12\Psi h$, a weight-1 vector with at least $m'-2\ge1$ points. Monotonicity of $g$ gives $g(m)\ge\min(m,1+g(m-2))$, hence $g(m)\ge\lceil m/2\rceil$. With $W_{2K}$ this gives $S_1(K)=2K$.

The statement is already in the ledger twice:
- [[S0317]] (refereed), last clause of its Statement: "for $k=1$, $\chi(\sum_{i\le m}\alpha_i|e_i\rangle)\ge\lceil m/2\rceil$ for nonzero $\alpha_i$";
- [[S33171]] (proved, Lean `Dicke.W.Lower.w_weighted_lower`): the same bound with an arbitrary origin term $\zeta|0^m\rangle$ added.

The file cites the Lean lemma but not these cards. Line 04's S35346 states the same bound as S33171 (up to idle qubits), so the same applies to it. Fix F1.

### S35221, random-phase shadows: Correct

Checked:
- *Links.* $\langle1|_ig$ is supported on $\Lambda_{k-1}$ of the other qubits, with support exactly $H_i$ and rank $\le K$. The same holds for $\langle11|_{ij}g$ (codegrees).
- *Rank after $\Phi$.* A product of single-qubit stabilizer bras sends a stabilizer state to a multiple of a stabilizer state or to $0$, so $\chi(\Phi g)\le K$. Also $(\langle0|+\omega\langle1|)|z\rangle=\omega^z$, so the displayed formula for $(\Phi g)(y)$ is right.
- *Projectors* (on $L$-weights $0,\dots,k$). For $k=2$, $j=1$: a Pauli projector, at no cost. For $k=3$, $j=1$: on odd $y$, $\frac12(1-i\cdot i^{|y|})$ is $1$ at $|y|=1$ and $0$ at $|y|=3$. For $k=3$, $j=2$: on even $y$, $\frac12(1-i^{|y|})$ is $0$ at $|y|=0$ and $1$ at $|y|=2$. The rank grows by at most a factor $2$.
- *Value at $\mathbf 1_\rho$.* The sum runs over $\sigma\in H$ with $\sigma\cap L=\rho$. Setting $\tilde\omega_l=0$ on $L$ encodes the condition $\sigma\setminus\rho\subseteq R$ exactly. Distinct $\sigma\supseteq\rho$ give distinct monomials $\prod_{l\in\sigma\setminus\rho}\tilde\omega_l$, so $P_\rho\ne0$ iff $\rho\in\partial_jH$.
- *Schwartz–Zippel.* Induct on the degree, taking $l_0$ from a monomial of top degree. Each value of $\tilde\omega_l$ has probability $\le\frac12$ ($0$ with probability $\frac12$, each phase with $\frac18$). The event $\{\rho\subseteq L\}$ is independent of $(\tilde\omega_l)_{l\notin\rho}$. So $\mathbb E|\operatorname{supp}\Pi_j\Phi g|\ge2^{-k}|\partial_jH|$, and some realisation reaches the mean. That realisation is a nonzero $\Lambda_j$-vector on $L$ of rank $\le K$ (layer 2) or $\le2K$ (layer 3). The numbers $8K$, $32K$ and $8S_2(2K)$ follow.

Fix F2 (the `uses` field) only.

### S35222, support laws: Correct

- Part 1: $2|H|=\sum_{i\in V}|H_i|\le8K\cdot2K$.
- Part 2: $3|H|\le32K\,S_2(K)$. Lemma 1.5a: $H_i$ is a graph on $N_G(i)$ with edges in $G=\partial_2H$. So $|H_i|\le\min(\frac12d^2,e)\le d\sqrt{e/2}$: if $\frac12d^2\le e$, use $\frac d2\le\sqrt{e/2}$; otherwise use $e\le\frac12d^2$. Summing gives $|H|\le\frac{\sqrt2}3e^{3/2}$, and $\frac{\sqrt2}3(8S_2(2K))^{3/2}=\frac{32}3S_2(2K)^{3/2}$. The final clause has constant $C^{3/2}2^{3\beta/2}$, which is right.
- Exponents: $\beta_2\ge1$ because $S_1\le S_2$ (tensor with $|1\rangle$) and $S_1(K)=2K$.

Lemma 1.5a is a weak, Lovász-type form of Kruskal–Katona. It is asymptotically sharp on complete 3-graphs. Fix F2.

### S35223, PG at exponent 3: Correct, with fixes

$N(K)\le S_3(2K)\le\frac{256}3\cdot8K^3=\frac{2048}3K^3$ and $N_2(K)\le S_2(2K)\le32K^2$. I checked the comparison with [[S34730]]. At $K=3$: $a_3=13$, $\theta_2=52$, $R_3=112$, and $(2^3-1)\beta(115)=7\cdot253576=1775032$, against $18432$. At $K=1,2$ the values $26$ and $2502$ are better. No card in the ledger claims that $N$ is super-polynomial, so there is no conflict.

Fix F3: the Description and the hand-back say the bound "replaces" S34730. It does so only for the clause $|G|\le K$. The general Statement of S34730 allows at most $K$ large terms plus $m'$ terms of odd dimension $<D_1$, with $m'$ unbounded, and S35223 does not imply it. Nor does S35223 imply the main Statement of [[S34731]]. Also add line 04's support-form card to `uses` (F2).

### S35224, class bound: Correct, with fixes

Each triple has $\sum_if_{G_i}(y)=1$, so some group is nonzero there. The $E$-components of an $M$-decomposition are cancelling groups: the terms through a point of $E$ are pairwise joined, and the whole sum vanishes on $E$. Then use $\sum|G_i|^3\le\max_i|G_i|^2\,|T|$. The corollaries hold, with two fixes:
- F4: the layer-2 corollary gives $\max_i|G_i|\ge\binom n2/(32|T|)\ge(n-1)/(64C)$, not $n/(64C)$.
- F5 (novelty): the inequality $\sum_iN(|G_i|)\ge\binom n3$ and the overlapping-groups bound $|T|\ge\binom n3/(R\,N(K))$ are already variants in the Description of [[S34731]]. S35224 is that variant with S35223 inserted. The superquadratic consequence for components of polynomial size is new to the ledger. "Enlarges the growing-$K$ variant" is right for groups bounded in total size. The main class of S34731 (at most $K$ large terms, unboundedly many small ones) is incomparable with S35224 and not covered by it.

### S35225, Q PG$_2$: well-posed. It duplicates line 04's S35347; merge (F6).

### S35226, reduction: Correct

(a) $\binom n2\le S_2(\chi(D^n_2))$, and $\frac2\beta>1$ gives [[S1125]]. (b) $N(K)\le S_3(2K)\le\frac{32}3S_2(4K)^{3/2}\le\frac{32}3C^{3/2}4^{3\beta/2}K^{3\beta/2}$. The remark $\langle1|_n\delta_{n,3}=\delta_{n-1,2}$ is right. Part (a) overlaps line 04's S35350 (F6).

### S35227, Q DL$_2$: well-posed; Description fixes F7, F8

- F7: the minimum-degree normalisation fails as written (Section 2). Also the card says "half the average", while the file says $|H|/(2|V|)$, which is a quarter of the average degree. The corrected procedure in Section 2 gives half the average.
- F8: "$W_m\otimes W_m$ (superlinear $\gamma(m,m)$, the superlinear form of [[S0338]])". Superlinear $\gamma(m,m)$ is not a form of S0338. It is a statement about one cell. Since $\gamma(m,m)\le\chi(D^{2m}_2)$ ([[S34130]]), it implies S1125. Reword.

### S35228, DL$_2\Leftrightarrow$PG$_2$: Correct

Both directions and both parameter sets check: $\beta=\max(\frac2{1+\epsilon},2-\eta)$, and $\epsilon=\frac{2-\beta}{2\beta}$ from $\frac{2-\eta}\beta=\frac{2+\beta}{2\beta}$.

### S35229, layer-2 essential junk: Correct

- $V$ is an even code, and $V_\tau$ is the kernel of the projection onto $\tau$, so $\dim V_\tau\ge d-2$.
- $|\mathbf 1_\tau+v|=2+|v|$.
- $q(v)=\frac{|v|}2\bmod2$ is a quadratic form whose polar form is the dot product. If the polar rank is $2r\ge2$, then $q$ has $\ge2^{d'-1}-2^{d'-r-1}\ge2^{d'-2}$ zeros. If $r=0$, it has $\ge2^{d'-1}$ zeros.

Minor: Chevalley–Warning is not needed, since $2^{d'-2}\ge2$ once $d'\ge3$.

### S35230, layer-2 junk budget: Correct

- The even projection keeps the decomposition, the agreement on $M^{(2)}$, and every $|A_s\cap E^{(2)}|$.
- $\beta^{(2)}(D)\le\frac{(D+2)^2}2$ and $d_s\le\log_2(1+J_s)+4$.
- $u''<0$ for $x\ge1$, because $\lambda\ge6>\frac1{\ln2}$.
- The bound is monotone in $|T|$, since $v(y)-yv'(y)\ge v(0)$.
- In the junk-free case the bound is $11$.

### S35231, Q DL$_3$: well-posed

F9: add [[S34138]] ($\chi(W_m^{\otimes3})\ge m^{1+\epsilon}$?) to `related`. It is a special case of DL$_3$, with $3m$ vertices and $m^3\ge(3m)^{3-\eta}$ triples for large $m$.

### S35232, DL$_3\Leftrightarrow$PG$(\beta<3)$: Correct

The proof is the same as for S35228, with $32K$ vertices and $S_3\le N\le S_3(2\cdot)$.

## 2 The gap: the minimum-degree normalisation (Section 1.6, "Normalisation (PROVED)"; S35227 Description)

**The step as written.** Delete vertices of degree $<e/(2m)$ one at a time, where $e$ and $m$ are the *original* edge and vertex counts. The result $g'$ has minimum degree $\ge e/(2m)$. The class it is meant to land in requires minimum degree $\ge e'/(2m')$ for $g'$ itself. Nothing forces $e'/m'\le e/m$.

**Counterexample to the step.** Take unit weights. Let $a$ be large and divisible by $48$, and take three disjoint pieces:
- $K_a$ on a set $A$;
- a vertex $v$ joined to $a/6$ vertices of $A$;
- an $(a/8)$-regular graph $R$ on $a$ further vertices.

Then $m=2a+1$ and $e=\frac{9}{16}a^2-\frac a3$, so for large $a$ the threshold satisfies $\frac a8<e/(2m)<\frac{9a}{64}$. The vertices of $R$ have degree $\le\frac a8$ throughout, so all of $R$ is deleted. The vertex $v$ keeps degree $\frac a6>\frac{9a}{64}$, and the vertices of $A$ keep degree $\ge a-1$, so the process stops at $g'=K_a+v$. This $g'$ has minimum degree $\frac a6$, but $e'/(2m')\to\frac a4$. So $g'$ is not in the minimum-degree class. The density hypothesis $e\ge m^{2-\eta}$ holds for every $\eta>0$ and large $a$.

**Corrected statement and proof (PROVED here).** *If DL$_2$ holds with $(\eta,\epsilon,c)$ for all $g$ whose minimum degree is $\ge|H(g)|/|V(g)|$ (half the average degree), then DL$_2$ holds for all $g$ with $\eta''=\min(\eta,\frac\epsilon{2(1+\epsilon)})$, $\epsilon''=\frac\epsilon2$ and the same $c$.*

Proof. Let $g$ satisfy $e\ge m^{2-\eta''}$. While some vertex has degree $<e_{\rm cur}/m_{\rm cur}$, delete it by $\langle0|_j$. This does not increase $\chi$, and the result is still supported on $\Lambda_2$. Deleting a vertex of degree $d<e/m$ gives $\frac{e-d}{m-1}>\frac{e-e/m}{m-1}=\frac em$, so the ratio $e_{\rm cur}/m_{\rm cur}$ strictly increases. The process ends with $g'\ne0$ whose minimum degree is $\ge e'/m'$, and $e'/m'\ge e/m\ge m^{1-\eta''}$. From $e'\le m'^2/2$ we get $m'\ge2e'/m'\ge2m^{1-\eta''}$, and $e'\ge m'\,m^{1-\eta''}\ge m'^{2-\eta''}\ge m'^{2-\eta}$. So $g'$ is in the class, and
$$\chi(g)\ge\chi(g')\ge c\,m'^{1+\epsilon}\ge c\,m^{(1-\eta'')(1+\epsilon)}\ge c\,m^{1+\epsilon/2}.$$
The last step uses $(1-\eta'')(1+\epsilon)\ge1+\epsilon-\frac\epsilon2$. $\square$

The file's parameters ($\eta''=\min(\frac\eta2,\frac\epsilon{1+\epsilon})$ and the factor $\frac12$ in $e'>e/2$) become unnecessary. The conclusion of the remark survives; its proof does not.

## 3 Labels in the attack file

- Section 1.1, "Group lemma at layer 2": unlabelled and not written out. It should be **SKETCH**. It is superseded by S35223 in any case.
- Section 1.6, Normalisation: **PROVED is not justified as written**. It is PROVED with the correction of Section 2.
- Section 1.7(c), "PROVED remark": **REMARK**. "Every inequality the method produces" is not a defined class of statements. The precise facts in it are true: every $\Lambda_1$-image of $\delta_{m,2}$ under the maps of 1.2–1.4 has support $\le m$, and every $\Lambda_2$-image lives on $\le m$ qubits. The sentence about ancilla isometries is speculation.
- Section 1.7(d), "PROVED remark": the precise content is proved. That is: $\beta_2\ge1$ together with $\beta_3\le\frac32\beta_2$ never yields $\beta_3<\frac32$; Lemma 1.5a is tight on complete 3-graphs; and $\beta_2=1$ gives exactly $\chi(W_m^{\otimes3})\ge cm^2$. "Needs a genuinely three-dimensional gain" is a REMARK. One sentence is vacuous: "if $\chi(D^m_2)$ and $\chi(D^m_3)$ are both of order $m^2$, then no inequality beats $\frac32$". If $\chi(D^m_3)=O(m^2)$, then $S_3(Cm^2)\ge\binom m3$ already gives $\beta_3\ge\frac32$, so S35211 is simply false.
- Every other PROVED label has its complete proof in the file. The $E^{(2)}$-components are handled by reference to [[S34732]]; that argument is two lines and I checked it at layer 2.

## 4 Fixes (none touches a Statement)

- **F1** (S35220): do not adopt it as a new card. It is [[S0317]] at $k=1$ (refereed) and [[S33171]] at $\zeta=0$ (Lean-proved). Record $S_1(K)=2K$ as a one-line consequence, citing S0317/S33171 and [[S0030]], for instance in the Description of S35222. Line 04's S35346 states the bound of S33171 (up to idle qubits); keep only its $S_1$, $N_1$ consequences (the coordinator's own note on S35346 asks this).
- **F2** (`uses`): in S35221 and S35222, replace S35220 by S0317 (or S33171). In S35223, S35224 and S35232, add line 04's support-form card (S35341, as cited by S35346 and S35350) once it is adopted.
- **F3** (S35223 Description; status line and hand-back of the file): change "replaces $72\cdot2^KK^{3K}$ of S34730" to "replaces the $|G|\le K$ clause of S34730". The large/small-term Statement of S34730 and the main class of S34731 are not implied.
- **F4** (S35224, and the last consequence bullet in file Section 1.5): the layer-2 component has at least $(n-1)/(64C)$ terms, not $n/(64C)$.
- **F5** (S35224 Description): say that $\sum_iN(|G_i|)\ge\binom n3$ and the overlapping-groups form are variants already listed in S34731, and that the polynomial-size consequence is what is new. Say that S34731's large-term class is incomparable with S35224.
- **F6** (merges across lines): S35225 = S35347; S35226(a) = S35350; S35220 = S35346 = S33171.
- **F7** (S35227 Description; file Section 1.6): replace the normalisation by the corrected statement and proof of Section 2 (adaptive threshold, minimum degree $\ge|H|/|V|$).
- **F8** (S35227 Description): reword "the superlinear form of S0338". Superlinear $\gamma(m,m)$ implies S1125 through S34130.
- **F9** (S35231): add [[S34138]] to `related` as a special case of DL$_3$.
- **F10** (file labels): Section 1.1, the layer-2 group lemma, becomes SKETCH. Section 1.7(c) becomes REMARK. In 1.7(d), split the proved content from the remark, and drop or reword the vacuous sentence.
- **F11** (S35229 Description, optional): Chevalley–Warning is not needed.

## Hand-back

Referee of line 01 (round 53). All 13 cards (S35220–S35232) and Sections 1.0–1.7 checked line by line. No card Statement is wrong; no corrected card, so `cards-05/` and S35380–S35409 are unused.
- Correct: Lemma 1.0 (support form, both layers); S35221 (random L/R split, bras $\langle0|+\omega\langle1|$, the mod-4 projectors, Schwartz–Zippel over $\{0,\pm1,\pm i\}$ with atoms $\le\frac12$, rank $\le K$ or $2K$, nonzero realisation); S35222 ($8K^2$, $\frac{256}3K^3$, $\frac{32}3S_2(2K)^{3/2}$, exponents); S35223 ($N\le\frac{2048}3K^3$, $N_2\le32K^2$; beats S34730 from $K=3$, checked numerically); S35226, S35228, S35232 (both directions and parameters); S35229, S35230.
- S35220: Correct, but a **duplicate** of [[S0317]] ($k=1$, refereed) and [[S33171]] ($\zeta=0$, Lean `w_weighted_lower`). Do not adopt. Line 04's S35346 states the same bound as S33171.
- S35224: Correct with fixes. The layer-2 constant is $(n-1)/(64C)$. The inequality $\sum N(|G_i|)\ge\binom n3$ is already a variant in S34731; what is new to the ledger is the polynomial-size consequence (components $\le n^{1/2-\epsilon}$ force $n^{2+2\epsilon}$). S34731's large-term class is not covered.
- **Gap** (S35227 Description, file 1.6 "Normalisation (PROVED)"): deleting vertices of degree $<e/(2m)$ with a fixed threshold need not land in the class "min degree $\ge|H'|/(2|V'|)$". Counterexample: $K_a$, plus a vertex joined to $a/6$ of it, plus a disjoint $(a/8)$-regular graph on $a$ vertices. Corrected: adaptive deletion while some degree is $<e_{\rm cur}/m_{\rm cur}$ gives min degree $\ge$ half the average, with $(\eta'',\epsilon'')=(\min(\eta,\frac\epsilon{2(1+\epsilon)}),\frac\epsilon2)$. Proof in Section 2.
- Overclaims: "replaces S34730" holds only for its $|G|\le K$ clause (F3). Sections 1.7(c) and (d) are remarks, not PROVED (F10). The layer-2 group lemma in 1.1 is an unlabelled sketch.
- Merges across lines: S35225 = S35347, S35226(a) = S35350. Questions S35225, S35227 and S35231 are well-posed; add S34138 to S35231 `related`.
- File: `attacks/round53-pg/05-referee-01.md`.
