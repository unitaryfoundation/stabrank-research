# Round 55, referee of line 04 (global count), ids S36630-S36659

**Status: DONE.** No counterexample to any PROVED claim; nothing in the line leaves the linear regime. S36590 Correct. S36591 Correct with fixes (cite S35940 for S35904; the cap is for the cut $A|B$ only). S36592 Correct (values recomputed; $c_0=0$). Lemma 4 (PMK) Correct; it needs its own card (S36630). S36593 (Q-SK) well posed only after $v(\mathcal L)$ is defined (corrected S36633); not a restatement; not refuted by any configuration I tried. Its product-state case holds with exponent $1$ (new, PROVED, S36631). S36595 Correct as a reduction, with fixes in `uses` (corrected S36634). S36594 well posed, consistent with the checks; one sentence of its Description is false.

I did not write line 04. No Bash, no code; hand checks only. Labels PROVED / SKETCH / OPEN as in the brief.

## 0 Inputs read

- `00-brief.md`; `04-global-count.md` in full; the six cards in `cards-04/`.
- Round 54: `04-operator-uncertainty.md` in full (S35900-S35908), `05-referee-04.md` in full, `cards-05/S35940-graded-sylvester-span-form-nonzero-coefficients.md`.
- Round 53: `10-triple-product.md` Sections 0-1.4 (S35540: Theorem 1.2, Corollary 1.3, the decomposition of $\psi'$).
- Ledger: [[S0030]], [[S1125]], `ledger/TEMPLATE.md`, INDEX rows S0001-S0049.
- Not read: S32800, S32941, S35780, S35500 (only the line's use of them as averages of survival maps is at stake; I spot-check rows, patterns and dimension sums, not the 56-bra count).

## 1 Checks

### 1.1 S36590 (survival cap)

**Lemma 1.** Cliffords act transitively on stabilizer rays and preserve the uniform law, so $\Pr[\langle\theta|\Phi\rangle\ne0]$ is the fraction of rays with a nonzero amplitude at $0^q$, at least the full-support fraction. Full-support rays, normalized by amplitude $1$ at $0$, are exactly $\prod_j\omega_j^{x_j}(-1)^{\sum_{i<j}a_{ij}x_ix_j}$ (diagonal quadratic terms are absorbed in the signs of $\omega_j$): $4^q2^{q(q-1)/2}=2^{(q^2+3q)/2}$, distinct. All rays: $2^q\prod_{k\le q}(2^k+1)=2^{(q^2+3q)/2}\prod_{k\le q}(1+2^{-k})$. Partial products of $\prod(1+2^{-k})$: $1.5,\,1.875,\,2.1094,\,2.2412,\,2.3113,\,2.3474,\,2.3657,\,2.3750,\,2.3796,\,2.3820$ ($k\le10$), tail $\le e^{2^{-10}}$, total $<2.3844<2.385$, so $c_*>0.4193$. Correct.

**Lemma 2.** $\langle y|_{X^c}\mathcal L\Phi=\langle\beta\otimes y|\Pi|\Phi\rangle$ and, $\Pi$ being Hermitian, $\Pi|\beta\otimes y\rangle$ is $0$ or $\kappa\theta$ ($\theta$ stabilizer: each $\frac12(I+P)$ fixes, kills, or maps to $2^{-1/2}\times$ a stabilizer state). $\mathcal L\ne0$ gives a $y$ with $\kappa\ne0$. Correct.

**Theorem 1 (count).** Maps are determined by: per qubit "not in $X$" or one of $6$ bras ($7^n$, overcounting on $Y$); $Y$ among $\sum_{j\le k_1}\binom nj\le(n+1)^{k_1}$ sets; $\beta_Y$ among $\le2.39\cdot2^{(k_1^2+3k_1)/2}\le2^{k_1^2+3k_1}$ rays ($k_1\ge1$; trivial at $k_1=0$); $\Pi$ among $\le(2\cdot4^n+1)^{k_0}\le2^{(2n+2)k_0}$. So $\ln|\mathcal M|\le1.946n+1.387k_0(n+1)+k_1\ln(n+1)+0.694(k_1^2+3k_1)$, strictly below $K/10\ge2n+1.4k_0(n+1)+k_1\ln(n+1)+0.7k_1^2+2.1k_1+0.1$. Chernoff: $D(0.2\|0.419)=0.2\ln0.47733+0.8\ln1.37694=-0.14791+0.25589=0.10798>0.107$; union bound $<e^{-0.007K}$. Second event: $D(0.3\|0.419)=0.3\ln0.71599+0.7\ln1.20482=-0.10023+0.13042=0.03019>0.03$. Joint failure $<e^{-1.4}+e^{-6}<0.25$ at $K\ge200$ ($n\ge10$). Survivor counts are integers, so $\ge0.2K$ means $\ge\lceil K/5\rceil\ge4n$. Correct.

**"What this caps."** Rows $\langle e_j|_B$ and patterns $\langle e_i|_A\langle e_j|_B$ are product bras ($k_0=k_1=0$): covered. Dimension sums: $\ge0.3K\ge6n$ full-support members give $\sum_s(d_s+1)\ge6n(m+1)>m^2/4$, so any inequality $ab\le4\sum(d_s+1)$ at $a=b=m$ is met. The 56-bra count of S32800/S32941 and the items of S35780 I did not re-read; the claim that they are averages of instances of (SV) with $k_0\le1$, $k_1\le3$ is plausible but unchecked by me (Description level only; the Statement of S36590 does not depend on it).

**Verdict S36590: Correct.** The theorem is value-agnostic, as claimed. Note the honest scope: it caps *counts*, not the arguments that also use the values of $\mathcal L\psi$ beyond a number (Section 1.4).

### 1.2 S36591 (survival plus operator picture across $A|B$)

$\Lambda_r=|\Phi_2\rangle^{\otimes r}|00\rangle^{\otimes(m-r)}$: across $A|B$ each Bell pair is split, so $r_s=r$; the $B$-support is $\{y:y_i=0\ (i>r)\}$, $d_B=r$. Checked item by item, reading each inequality as a constraint on the configuration (no coefficients):

- (a) Adding members only adds survivors. Correct.
- (b) Kraft S35902(a), $R_X=1$. For $\rho\in(j-1,j]$, $1\le j\le m$, the terms below $\rho$ include $\Lambda_0,\dots,\Lambda_{j-1}$: $R_X+\sum_{r_s<\rho}2^{r_s}\ge1+(2^j-1)=2^j\ge2^\rho\ge2^\rho/\mathcal B_*(h)$ for every $h$. For $\rho>m$ nothing is high. The check uses only $\mathcal B_*\ge1$, so the round-54 slip S1 ($\mathcal B_*(N)$ for $\mathcal B_*(h)$) cannot enter. Correct.
- (c) S35901: $\Lambda_0=|0^n\rangle$ has $r_s=0$ at every cut, so the hypothesis "all $r_s\ge r$" fails for every $r\ge1$ at every cut; at $r=0$ it reads $\mathcal B_*(N)\ge1$. Correct (and true at all cuts, not only $A|B$).
- (d) S35903(1) at level $D<m$: $\Lambda_{D+1}$ has $d_B=D+1>D$ and $r_s=D+1\le D+\log_2(N+1)$, so the hypothesis fails. At $D\ge m$ no term has $d_B>D$ and the conclusion $N\ge m\lceil m/2\rceil/(D+1)<\lceil m/2\rceil$ holds ($N\ge K\ge40m$). Correct.
- (e) Graded Sylvester. S35904 is wrong as stated (round-54 referee 05: fails when some $c_s=0$); its correction is S35940 (same inequality, hypothesis $c_s\ne0$). The check is the same for both: $\Lambda_m$ twice gives $\sum_s2^{r_s}\ge2^{m+1}>2^m+2^m-1\ge\dim U_A+\dim U_B-\operatorname{rank}$. So the item **survives with S35940 in place of S35904**, and also with the weaker refereed form [[S33090]]. Fix: cite S35940 (S35904 must not be adopted).

Uses of S35901-S35903 against round 54: the referee there found S35901 Correct with wording fixes, S35902's Statement correct (only its Description and file side-claims wrong), S35903 Correct. Line 04 uses only the Statements, and in the safe direction. Correct.

**Scope (fix).** Every item is at the single cut $A|B$ (and (c) at all cuts). The cap does **not** extend as stated to Kraft S35902(a) at all cuts: at $S=\{1..\frac m2\}_A\cup\{1..\frac m2\}_B$ no Bell pair is split, every $\Lambda_r$ has $r_S=0$, $R_X=4$, and for a typical $T^*$ (all members of exponent $\ge m/2$ at this $m|m$ cut) the low mass at $\rho=\min_{T^*}r_S$ is $m+6$ against a demand $2^{\rho}/\mathcal B_*(K)\ge2^{m/2-O(\sqrt{m\log m})}$ (SKETCH: needs a crude Schmidt tail for uniform stabilizer states, and $m$ large). A repair is easy (SKETCH): add random stabilizer states on nested sets $Y_1\subset Y_2\subset\cdots\subset Y_k=[n]$, $|Y_j|=\lceil j\lambda/2\rceil$, $\lambda=\lfloor\log_2\mathcal B_*(K)\rfloor=\Theta(\sqrt{m\log m})$, $|0\rangle$ elsewhere; at every cut their exponents climb from $0$ to the top in steps $\le\lambda/2+O(\sqrt n)<\lambda$ (Schmidt deficits $O(\sqrt n)$ after a union over the $2^n$ cuts; every rung has the $K$ random states above it, so the allowed step is $\ge\log_2\mathcal B_*(K)$); $k=O(\sqrt{m/\log m})$ extra states. So "survival + plain Kraft at every cut" is also $O(m)$, but that is my SKETCH, not the line's theorem. The card's Statement already says "across $A|B$"; the file's reading ("the operator-picture inequalities across the block cut") is accurate; Section 2 item 1 of the file is accurate.

**Verdict S36591: Correct with fixes** (S35940 for S35904 in Statement, `related` and file; say explicitly that the cap is at the block cut). Corrected card: S36632.

### 1.3 S36592 (survival counts see the junk corner), values by hand

Conventions as in S35540: $W=\mathbf 1_{\Lambda_1}$ **unnormalized**, $\sigma=\mathbf 1_{\{|x|\equiv1(4)\}}=\frac12(\mathbf 1_O-iS^{\otimes m}\mathbf 1_O)$ (check: on odd $x$, $-i\cdot i^{|x|}=+1$ for $|x|\equiv1$, $-1$ for $|x|\equiv3$). $\beta=\langle+|^{\otimes(m-1)}\langle-|$, letters $\langle\pm|=(1,\pm1)/\sqrt2$.

1. $\langle\beta|e_j\rangle=2^{-m/2}$ for $j<m$ and $-2^{-m/2}$ for $j=m$, so $\langle\beta|W\rangle=(m-2)2^{-m/2}\ne0$ ($m\ge6$). Correct.
2. $\langle\beta|\mathbf 1_O\rangle=\frac12[\prod(b(0)+b(1))-\prod(b(0)-b(1))]$; the first product contains $\langle-|$ ($0$), the second contains $\langle+|$ ($0$). So $0$. Correct.
3. $\langle\beta|S^{\otimes m}\mathbf 1_O\rangle=\frac12[\prod(b(0)+ib(1))-\prod(b(0)-ib(1))]$, factors $e^{\pm i\pi/4}$ for $\langle+|$ and $e^{\mp i\pi/4}$ for $\langle-|$: $\frac12[e^{i\pi(m-2)/4}-e^{-i\pi(m-2)/4}]=i\sin\frac{\pi(m-2)}4=0$ for $m\equiv2\ (4)$. Correct. (This one vanishes by cancellation, not termwise.)
4. $\langle\beta|J\rangle=\langle\beta|\sigma\rangle-\langle\beta|W\rangle=-\langle\beta|W\rangle$; $\langle\beta|_B\psi'=\langle\beta|W\rangle W_A-\langle\beta|J\rangle J_A=\langle\beta|W\rangle\sigma_A$, rank $\le2$ ($\mathbf 1_O\propto|+\rangle^{\otimes m}-|-\rangle^{\otimes m}$ and $S^{\otimes m}\mathbf 1_O\propto|{+i}\rangle^{\otimes m}-|{-i}\rangle^{\otimes m}$ are stabilizer). $\langle\beta|_B\psi=\langle\beta|W\rangle W_A$ has rank $\lceil m/2\rceil$ ([[S0030]]). Correct.
5. The four-qubit bra $b_F=\langle+|\langle-|\langle+i|\langle-i|$ on $F\subset A$ kills $|\pm\rangle^{\otimes m}$ (each meets its antipode) and $|\pm i\rangle^{\otimes m}$, hence $\mathbf 1_O$ and $S^{\otimes m}\mathbf 1_O$ on $A$ as vectors on $A\setminus F$. S35540's decomposition (Theorem 1.2(a) and its proof) is $\frac12\sigma_A\otimes\delta_B+\frac12\delta_A\otimes\sigma_B$ with $\sigma$ split into $\mathbf 1_O,S^{\otimes m}\mathbf 1_O$ and $\delta=2W-\sigma$ split into pair states and $\sigma$-pieces; every term has $\mathbf 1_O$ or $S^{\otimes m}\mathbf 1_O$ as its $A$-factor or its $B$-factor. $A$-factor: killed by $b_F$. $B$-factor: killed by $\beta$ (items 2, 3). So $\mathcal L=b_F\otimes\beta$ kills every term. Correct.
6. $\mathcal L\psi$: $\langle b_F|0000\rangle=2^{-2}$, and $\langle b_F|e_x\rangle=\frac14\{1,-1,-i,+i\}$ for the four $x\in F$ (from $\langle+|1\rangle=\frac1{\sqrt2}$, $\langle-|1\rangle=-\frac1{\sqrt2}$, $\langle\pm i|1\rangle=\mp\frac i{\sqrt2}$). Their sum is $0$, so **$c_0=0$**: $b_F W_A=\frac14W_{A\setminus F}$ exactly, and $\mathcal L\psi=\frac{m-2}{4}2^{-m/2}W_{A\setminus F}$, rank $\lceil(m-4)/2\rceil$ by S0030 (no weighted law needed). The file's "$c_0|0\rangle+W_{A'}$, $c_0$ a constant" is true with $c_0=0$; say so.
7. Reading. S35540's blindness (Corollary 1.3(i)) is about arguments using the target only off $E_m\times E_m$; the survival value at $\langle\beta|_B$ is computed from $\mathcal L\psi$, which depends on the corner. The claim "survival counts are not of that kind" is right. "The only cap on them is Theorem 1" is a reading, not a theorem (fine as such).

**Verdict S36592: Correct.** Fixes: state that $W$ is the unnormalized indicator; record $c_0=0$; `uses` cites S35540 and round 53 is not in the ledger (adoption dependency).

### 1.4 Lemma 4 (PMK) and its uncertainty step

Setting: $\psi=\sum_{s\in T}c_ss$, $\mathcal L\in\mathcal M(k_0,k_1)$, $\mathcal L\psi\ne0$, $S$ a cut of $X^c$, $\rho\ge0$; every $\mathcal Ls$ is $0$ or a nonzero multiple of a stabilizer state (Lemma 2's argument), so $\mathcal L\psi=\sum_{s\in T_{\mathcal L}}c_s\mathcal Ls$ is a stabilizer decomposition on $X^c$. Split $T_{\mathcal L}$ into low ($r_S(\mathcal Ls)<\rho$, $\ell$ members) and high ($h$ members), $H=\sum_{\rm high}c_s\mathrm{Op}_S(\mathcal Ls)$.

- If $H=0$: the low survivors with $c_s\ne0$ decompose $\mathcal L\psi\ne0$, so $\ell\ge\chi(\mathcal L\psi)$. (Zero coefficients only add members.)
- If $H\ne0$: pad $S|X^c\setminus S$ to $n':n'$ (S35900 §1.0; exponents and the target's singular values unchanged). Each high term with $c_s\ne0$ is a scaled partial Clifford of corank $\le n'-\lceil\rho\rceil$ ($r$ is an integer $\ge\rho$); there are $h'\le h$ of them. Theorem 1 of S35900 (the deficit-graded induction of S2303's proof; refereed Correct by round-54 referee 05, §S35900) gives $\mathrm{sr}(H)\ge2^{\lceil\rho\rceil}/\mathcal B_*(h')\ge2^\rho/\mathcal B_*(h)$, using that $\mathcal B_*$ is nondecreasing (the direction is right: fewer terms, larger lower bound). And $\mathrm{sr}(H)\le\operatorname{rank}H\le R+\sum_{\rm low}2^{r_S(\mathcal Ls)}$ by subadditivity, $H=\mathrm{Op}(\mathcal L\psi)-\sum_{\rm low}c_s\mathrm{Op}(\mathcal Ls)$.

Hypotheses of the uncertainty step, all met: a nonzero sum; at most $h$ summands, each a nonzero multiple of a stabilizer state of exponent $\ge\rho$ across a square (padded) cut; the bound is used with the number of *high* survivors, not $N$ (the slip S1 of round 54 is avoided). The demand uses $\mathcal B_*$ of S2303's file Theorem 4.1(2), which the round-54 referee rechecked.

Convention to add: when $h=0$ the Kraft side is undefined ($\mathcal B_*(0)=0$); but then $H=0$ and the first alternative holds, and for configurations (SV) gives $\ell=|T_{\mathcal L}|\ge v(\mathcal L)$. So PMK should be stated for $h\ge1$ only, or with "Kraft side false at $h=0$".

**Verdict Lemma 4: Correct (PROVED, NORM-BASED).** It is coefficient-free as a constraint, as claimed. It is not carded on its own (S36593 is a question card; S36595 cites "the proof file's Lemma 4"); I card it as S36630 so that the reduction can cite a proved card. Adoption needs S35900 (round 54, refereed Correct, not yet in the ledger).

**The SKETCH "$T^{**}$ fails PMK".** At $\mathcal L=\langle e_m|_B$: $v=\lceil m/2\rceil$, $\mathcal L\psi=W_A$ (unnormalized), $R=2$ at a cut $S$ of $A$ with $0<|S|<m$. Among the ladder only $\Lambda_m$ survives (pair $m$ of $\Lambda_r$, $r<m$, is $|00\rangle$), twice, with image $2^{-m/2}|e_m\rangle_A$ of exponent $0$ (the file says $\le1$; it is $0$). Survivors of $T^*$: $\ge K/5$; conditioned on survival the image of a uniform state is uniform on $A$ (Cliffords on $A$ commute with $\langle e_m|_B$). At $\rho=\min$ of their exponents at a balanced cut: $\ell=2<\lceil m/2\rceil$, and Kraft needs $4\ge2^\rho/\mathcal B_*(h)$, false once $\rho>2+\log_2\mathcal B_*(K)$. With $\log_2\mathcal B_*(K)=O(\sqrt{m\log m})$ and $\rho\ge m/4$ (crude tail), this holds for large $m$ (with the constants of $\mathcal B_*$, roughly $m\gtrsim10^6$). It also needs $T^*$ chosen with one more probabilistic event. **Correct as SKETCH.** Note that at the identity map $T^{**}$ *passes* PMK at every cut (where no Bell pair is split, $\ell\ge m+2\ge v$; elsewhere the $\Lambda_r$ form a step-one ladder), so a deep map such as the row is the right witness. The "exponentially many orders" for Bell-ladder repairs is plausible as SKETCH. It does not rule out other repairs; see 1.5.

### 1.5 Q-SK (S36593) and the reduction S36595

**(a) Well posed? Not quite: $v(\mathcal L)$ is undefined in general.** S36593 sets $v(\mathcal L)=$ "the weighted-W-law lower bound for $\chi(\mathcal L\psi)$". For $\mathcal L$ with a projector, or with an entangled $\beta_Y$ meeting both blocks, $\mathcal L\psi$ is not a (product of) weighted W vectors, and no value is specified. The truth of Q-SK depends on $v$ (larger $v$ makes admissibility harder). A safe explicit choice, with a proof that $v\le\chi(\mathcal L\psi)$:

> For $\mathcal L=\langle b|_X$ a product of single-qubit stabilizer bras ($k_0=0$, $Y=\emptyset$) put $p_A=|A\setminus X|$ if no letter on $X\cap A$ is $\langle1|$, else $p_A=0$; same for $B$; $v(\mathcal L)=\max(1,\lceil p_A/2\rceil,\lceil p_B/2\rceil)$. For every other $\mathcal L$ with $\mathcal L\psi\ne0$, $v(\mathcal L)=1$.

*Proof that $v\le\chi(\mathcal L\psi)$ (PROVED).* $\mathcal L\psi=\alpha_A\otimes\alpha_B\ne0$. If $X\cap A$ has no $\langle1|$, every letter has $b(0)\ne0$ and $\alpha_A=\kappa(W_{A\setminus X}+c|0\rangle)$ with $\kappa=\prod b_x(0)^*\ne0$. The Pauli projector $\frac12(I-Z^{\otimes(A\setminus X)})$ maps stabilizer states to multiples of stabilizer states or $0$ and sends $\alpha_A$ to $\kappa W_{A\setminus X}$, so $\chi(\alpha_A)\ge\chi(W_{p_A})=\lceil p_A/2\rceil$ ([[S0030]]). A basis bra $\langle\gamma|$ on $B$ with $\langle\gamma|\alpha_B\rangle\ne0$ maps decompositions of $\alpha_A\otimes\alpha_B$ to decompositions of a multiple of $\alpha_A$. Same for $B$. $\square$

This $v$ agrees with the line's values on every map it actually uses (rows, $\mu_X$-bras, the maps of S36592). Corrected question card: S36633.

**(b) Other details.** $h=0$ convention as in 1.4. "Every cut of the uncontracted qubits" includes trivial cuts, where PMK is trivially true. Fine.

**(c) Not a restatement (rule 8): agreed.** Q-SK $\Rightarrow\gamma(m,m)\ge m^{1+\epsilon}$ (below), and nothing gives the converse: admissible configurations need not sum to $\psi$. Q-SK is a *relaxation* lower bound (like an LP bound), possibly false while S1125 is true. It is not S35783 (it uses exact orthogonality and post-map Schmidt data), and it asserts nothing about lonely terms (the brief's warning).

**(d) Three structural facts (PROVED here).**

1. *Admissibility is upward closed.* Adding a member $s$: if $\mathcal Ls=0$ nothing changes; if $r_S(\mathcal Ls)<\rho$ then $\ell$ and the low mass grow; if $r_S(\mathcal Ls)\ge\rho$ then $h$ grows and $2^\rho/\mathcal B_*(h)$ does not increase ($\mathcal B_*$ nondecreasing). (SV) only gains. So Q-SK asks for the minimum of an up-set, and admissible configurations can be assembled map class by map class.
2. *PMK is automatic on shallow configurations.* Suppose every image $\mathcal Ls\ne0$ has $r_S\le1$ at every cut, and every member has even multiplicity. Then PMK $\Leftarrow$ (SV). For $\rho>1$ all survivors are low: $\ell=|T_{\mathcal L}|\ge v$. For $0<\rho\le1$: if $h=0$ the same; else $h\ge2$ (copies have equal images) and $2^\rho/\mathcal B_*(h)\le2/\mathcal B_*(2)=2/5<1\le R$. For $\rho=0$: $R\ge1\ge1/\mathcal B_*(h)$. $\square$
3. *Product configurations are shallow.* For a product state $p$ and one projector, $\Pi p=\frac12(p+Pp)$ is a sum of two product states; contracting with $\beta$ keeps a sum of two products (a product state contracted on $Y$ is a scalar times a product). So $r_S\le1$ everywhere, and a doubled product configuration is admissible iff it satisfies (SV).

So on product configurations Q-SK is about (SV) alone, and there it is **true with exponent $1$**:

**Proposition R1 (PROVED; card S36631).** Let $P$ be a multiset of product stabilizer states on $A\cup B$, $|A|=|B|=m$, such that for every $x_0\in B$ and every $b\in\{\langle0|,\langle\pm|,\langle\pm i|\}^{B\setminus x_0}$ at least $\lceil m/2\rceil$ members $p$ have $(\langle1|_{x_0}\otimes\langle b|)p\ne0$. Then $|P|\ge\frac{125}{256}m\lceil m/2\rceil$.

*Proof.* $\mathcal L_{x_0,b}=\langle1|_{x_0}\otimes\langle b|$ on $B$ is in $\mathcal M(0,0)$ and $\mathcal L_{x_0,b}\psi=\kappa W_A$, $\kappa=\prod_{y\ne x_0}b_y(0)^*\ne0$; so every decomposition, and every admissible configuration, satisfies the hypothesis ($v=\lceil m/2\rceil$). Write $p=\bigotimes_x\phi_x$, $N(p)=\{y\in B:\phi_y\ne|0\rangle\}$. The letter $|0\rangle$ is orthogonal to no bra of the alphabet; every other single-qubit stabilizer state is orthogonal to exactly one ($|1\rangle\perp\langle0|$, $|\pm\rangle\perp\langle\mp|$, $|\pm i\rangle\perp\langle\mp i|$). So $\mathcal L_{x_0,b}p\ne0$ iff $x_0\in N(p)$ and $b_y\ne\phi_y^\perp$ for all $y\in N(p)\setminus x_0$. For uniform $b$: $\mathbb E_b\#\{p:\mathcal L_{x_0,b}p\ne0\}=\sum_p\mathbf 1[x_0\in N(p)](4/5)^{|N(p)|-1}\ge\lceil m/2\rceil$. Sum over $x_0$: $\sum_pf(|N(p)|)\ge m\lceil m/2\rceil$, $f(t)=t(4/5)^{t-1}$; $f(t+1)/f(t)=\frac{4(t+1)}{5t}\ge1$ iff $t\le4$, so $\max f=f(4)=f(5)=\frac{256}{125}$. $\square$

Consistent with the product decomposition $\{e_i\otimes e_j\}$ ($m^2$ terms). The same count gives $O(1)$ per member for $X$-basis GHZ states $(|+\rangle^{\otimes Y}-|-\rangle^{\otimes Y})\otimes|0\rangle$: survival of $\mathcal L_{x_0,b}$ needs $x_0\in Y$ and no $\langle-|$, or no $\langle+|$, on $(Y\cap B)\setminus x_0$, so $\sum_{x_0}\Pr\le2t(4/5)^{t-1}\le\frac{512}{125}$, $t=|Y\cap B|$. Shallow configurations of both kinds need $\Omega(m^2)$ members. (Fact 2 extends: if all images have $r_S\le e$ and all multiplicities are $\ge M$ with $\mathcal B_*(M)\ge2^e$, PMK $\Leftarrow$ (SV); same proof.)

**(e) Is Q-SK refuted by an easy configuration? No, as far as I can see.**

- *Random states* $T^*$: (SV) yes; PMK fails at the row map (1.4, SKETCH). $T^{**}$ likewise (the line's SKETCH, checked in 1.4).
- *Look-alike* decomposition of $\psi'=W\otimes W-J\otimes J$ (S35540): fails (SV) at $b_F\otimes\beta$ (1.3).
- *Padding* (a decomposition of $W_{m'}\otimes W_{m'}$, $m'<m$, tensored with $|0\rangle$): fails (SV) at the rows $\langle e_j|_B$, $j>m'$ (no member has $e_j$ in its $B$-support). Padding with the products $|0\rangle$ and $e_j$ on the extra coordinates is a decomposition of a smaller instance only.
- *Cut and carving pairs* (S36090): these are local two-term cancellation patterns inside a decomposition; they produce no configuration of size $o(m^2)$ by themselves, and every decomposition is admissible anyway, so they cannot refute Q-SK unless a cheap decomposition exists.
- *Product and GHZ configurations*: $\Omega(m^2)$ (R1 and the remark after it).
- *Multisets of $|0^n\rangle$*: survive every bra without $\langle1|$ with exponent $0$, so they satisfy PMK's first alternative at those maps for free (multiplicity $\ge v$); they die at every map with a $\langle1|$, in particular the rows. This is exactly why R1's maps carry the weight.

**(f) How far can Q-SK go? (SKETCH, heuristic.)** By (d)1 one may build witnesses class by class. For the row-type maps $\mathcal L_{x_0,b}$ (and the mirror maps on $A$), here is a candidate admissible sub-configuration. Take $T^*$ for survival. For the PMK ladders on $A$ add rungs $g_A^{(j)}\otimes u_B$, where $g_A^{(j)}$ is a random stabilizer state on $Y_j\subset A$ ($Y_1\subset Y_2\subset\cdots$, $|Y_j|=j\lambda/2$) with $|0\rangle$ elsewhere, and $u_B$ is uniform on $B$. A rung survives any full-$B$ bra with probability $\ge c_*$ (Lemma 1), and its image $g_A^{(j)}$ is a ladder at every cut of $A$. A union bound over the $\le m5^{m}$ maps needs $O(m)$ copies per level, so about $m^2/\lambda$ rungs. With $\lambda=\log_2\mathcal B_*(|T|)=\Theta(\sqrt{|T|\log|T|})$, the size solves $|T|\approx m^2/\lambda$, i.e. $|T|=m^{4/3+o(1)}$. I did not check the maps with a projector or an entangled $\beta_Y$, so this is not a theorem. If it extends, Q-SK can hold at best with $\epsilon\le\frac13$, so it cannot reach [[S0338]], and the line's hoped-for route via SE (S36594) would give at most $m^{4/3}$. The constructions I tried all pay $m^{4/3}$ or more, through the rows. This is consistent with a yes to Q-SK for small $\epsilon$; it is the first quantitative target to test.

**(g) S36595 (reduction).** Every decomposition $T$ of $\psi$ is admissible. (SV): survivors with $c_s\ne0$ decompose $\mathcal L\psi$, so $|T_{\mathcal L}|\ge\chi(\mathcal L\psi)\ge v(\mathcal L)$, *provided $v\le\chi$*, which needs the explicit $v$ of (a). (PMK): Lemma 4 with $\chi\ge v$. So Q-SK gives $\gamma(m,m)\ge m^{1+\epsilon}$ for $m\ge m_0$. Then $\chi(D^n_2)\ge\chi(D^{2\lfloor n/2\rfloor}_2)\ge\gamma(\lfloor n/2\rfloor,\lfloor n/2\rfloor)$ by [[S0314]] (odd $n$) and [[S0320]], and $\lfloor n/2\rfloor^{1+\epsilon}\ge(n/3)^{1+\epsilon}\ge n^{1+\epsilon/2}$ once $n^{\epsilon/2}\ge3^{1+\epsilon}$. That is [[S1125]] with $\epsilon/2$. **Correct.** Card fixes: `uses` lacks S0314 and should cite the proved PMK card (S36630) instead of "the proof file's Lemma 4"; `assumes` should point to the corrected question S36633 (explicit $v$). Corrected reduction card: S36634. Format is right (`kind: theorem`, `assumes`/`concludes`, open cards not in `uses`).

### 1.6 S36594 (conjecture SE)

**Well posed.** $\mu_X$, "support flat projects onto $\mathbb F_2^U$", the survival probability and "Schmidt exponent across some bipartition" are all defined; $c$ and $O(1)$ are absolute. The hypothesis is for every $X\subseteq[n]$ (including $X\supseteq U$).

**The checks.**
- $|+\rangle^{\otimes u}$: each $|+\rangle$ is orthogonal to $\langle-|$ only, so survival of $\mu_U$ is $(4/5)^u$, $\kappa\approx0.32u$, and SE asks for exponent $\ge c/0.32-O(1)$: consistent. Correct.
- $\mathbf 1_O\propto|+\rangle^{\otimes u}-|-\rangle^{\otimes u}$: survives only if not both $\langle+|$ and $\langle-|$ occur, probability $\le2(4/5)^u$ ($\langle0|,\langle\pm i|$ meet both components, e.g. $\langle+i|\pm\rangle=\frac{1\mp i}2$). Same for $S^{\otimes u}\mathbf 1_O$ with $\langle\pm i|$. Correct.
- Random states: the line quotes Lemma 2, which bounds $\Pr_\Phi$ for a fixed map. SE needs $\Pr_b$ for a fixed state. By Fubini $\mathbb E_\Phi\Pr_b[\cdot]\ge c_*$ for each $X$, so a typical state survives each fixed $X$ with constant probability. "For every $X$" simultaneously is not shown. As a consistency check it is fine; as stated it conflates the two probabilities.
- My own test: graph states of stars (cut rank $1$ everywhere, $u$ leaves free) survive with probability $\le2(4/5)^{u}$ up to local Cliffords. A leaf whose two branch states are $|0\rangle,|1\rangle$ is not free. Consistent. I found no counterexample. A stabilizer state $s$ on $n$ qubits with $\langle b|s\rangle\ne0$ for *every* $\mu$-bra $b$ on all $n$ qubits is $|0^n\rangle$ (PROVED: if the support $V\ni0$ is not $\{0\}$, $V$ is linear; take a minimal-weight $v\in V$ with support $Q$; setting the other letters to $\langle0|$ leaves $s(0)+s(v)\prod_{y\in Q}\bar\omega_y$, which vanishes for a choice of $\omega_y\in\{\pm1,\pm i\}$; if $0\notin V$, all $\langle0|$ kills $s$). So survival with probability $1$ forces $u=0$, the $\kappa=0$ end of SE.

**One false sentence (Description and file 1.4).** "Bras in $\mu_X$ never kill $W_A\otimes W_B$" and "product bras that never kill $\psi$ are those with no $\langle1|$, or one $\langle1|$ per block" are false when $X$ contains a whole block. Counterexample: $b=\langle+|\langle-|\langle0|^{\otimes(m-2)}$ on all of $B$ gives $\langle b|W_B\rangle=\frac12-\frac12=0$. Correct form: a $\mu_X$-bra keeps $\psi\ne0$ when $X$ misses a coordinate of each block; if $X\supseteq B$, iff $\sum_{x\in B}\bar\omega_x\ne0$ ($\omega_x\in\{0,\pm1,\pm i\}$ the letter ratio $b_x(1)/b_x(0)$). The W-law value $\lceil\max(|A\setminus X|,|B\setminus X|)/2\rceil$ holds when $\psi$ survives. SE itself is unaffected (it is about $s$, not $\psi$).

**Verdict S36594: well posed, OPEN, consistent with the checks.** Fix the false sentence; say "on average over states" for the random-state check. SE is not used by any proved claim, and nothing is derived from it (as the line says).

### 1.7 Cards against the file; labels

- S36590: Statement = Lemmas 1, 2 and Theorem 1 plus the full-support event (file text after Theorem 1; card adds $n\ge10$). Match. `uses: [S0001]` fine.
- S36591: Statement = Theorem 2 (a)-(e). Match; cites S35904 (fix). `uses: [S36590]` fine; S35901-S35904 in `related` though the proof checks their inequalities (acceptable, as they are only evaluated, not used).
- S36592: Statement = Proposition 3 + the paragraph after it. Match. `uses: [S0030, S35540]`; S35540 not in the ledger.
- S36593: kind question, status stated; Statement matches file Q-SK but with the undefined $v$ (1.5(a)). `uses: [S0001, S36590]`, no open card. It should mention S35900 for $\mathcal B_*$.
- S36594: kind conjecture; Statement matches file SE. Fine.
- S36595: reduction format right; `uses` misses S0314 and the PMK lemma (no card); `uses` has S35900 (not in the ledger, refereed Correct in round 54).
- Labels: the file's PROVED/SKETCH/OPEN labels are honest. One exception: Section 2.3's "PROVED" for full-block bras covers only the survival part (the $B$-range of a twisted $|\Phi_2\rangle^{\otimes m}$ is everything); "with the ladder they still give $O(m)$" is a one-line consequence and is fine.

### 1.8 Does anything leave the linear regime?

No. The PROVED results are a cap (S36590, S36591), a visibility fact (S36592), a proved dichotomy (PMK) and a reduction from an open question. The only superlinear statements are OPEN (Q-SK, SE). My R1 is quadratic, but only for product configurations, which no cheap decomposition uses. By the line's own S36590 and the brief's rule 9, the line correctly stops with an obstruction and an open statement.

## 2 Verdicts per card

| card | verdict | reason (section) |
|---|---|---|
| S36590 | **Correct** | count, Chernoff exponents $0.10798$, $0.03019$, $c_*>0.4193$ rechecked (1.1) |
| S36591 | **Correct with fixes** | all five items rechecked; S35904 $\to$ S35940 (same inequality, survives); cap is at $A\vert B$ only, and fails as stated for Kraft at cuts splitting no Bell pair (repair SKETCH) (1.2); corrected card S36632 |
| S36592 | **Correct** | all values by hand; $c_0=0$; $W$ unnormalized; every S35540 term has a $\sigma$-piece factor (1.3) |
| Lemma 4 (PMK, in S36593) | **Correct** | uncertainty step = S35900 Theorem 1 with $h$ high terms, padding, $\mathcal B_*$ monotone; $h=0$ convention needed (1.4); carded as S36630 |
| SKETCH "$T^{**}$ fails PMK" | **Correct as SKETCH** | row map, image of $\Lambda_m$ has exponent $0$; needs a crude Schmidt tail and $m\gtrsim10^6$ (1.4) |
| S36593 (Q-SK) | **Needs a fix: $v(\mathcal L)$ undefined** for maps with a projector or an entangled $\beta_Y$; with the explicit $v$ of 1.5(a) it is well posed, OPEN, not a restatement, not refuted by $T^*$, $T^{**}$, padding, look-alikes, product/GHZ configurations; product case true with exponent $1$ (R1) | 1.5; corrected card S36633 |
| S36594 (SE) | **Well posed, OPEN, consistent** | one false Description sentence ($\mu_X$-bras can kill $\psi$ when $X\supseteq B$) (1.6) |
| S36595 | **Correct (reduction)** with `uses` fixes | add S0314 and the PMK card; point `assumes` at S36633 (1.5(g)); corrected card S36634 |

## 3 Fixes

- (F1) S36591, Statement/related/file Theorem 2(e) and hand-back: replace S35904 by S35940 (S35904 is wrong with zero coefficients and must not be adopted). Add "at the cut $A|B$" to the reading sentence and note that plain Kraft at other cuts is not covered by $T^{**}$ (1.2). Corrected card: S36632.
- (F2) File 1.4 and S36593: state PMK for $h\ge1$ (at $h=0$ the first alternative holds automatically). Card Lemma 4 separately: S36630.
- (F3) S36593: define $v(\mathcal L)$ explicitly (1.5(a)); otherwise Q-SK is not well posed and the reduction's (SV) step ($v\le\chi$) has no content. Corrected card: S36633, which also records upward closure and the shallow-configuration facts in its Description.
- (F4) S36595: `uses` += S0314 and S36630; `assumes` = S36633. Corrected card: S36634.
- (F5) File 1.4 sketch: the image of $\Lambda_m$ under $\langle e_m|_B$ has exponent $0$, not "$\le1$"; the sketch needs one extra probabilistic event in the choice of $T^*$ and a crude Schmidt tail.
- (F6) File 1.3 and card S36592: $W$ is the unnormalized indicator; $c_0=0$ in $\mathcal L\psi$.
- (F7) File 1.4 and card S36594 Description: delete "bras in $\mu_X$ never kill $W_A\otimes W_B$" and "product bras that never kill $\psi$ are those with no $\langle1|$, or one $\langle1|$ per block"; use the correct form of 1.6. Say "on average over states" for the random-state check of SE.
- (F8) Adoption dependencies: S36592 needs S35540 (round 53); S36595, S36630 need S35900 (round 54, refereed Correct by round-54 referee 05). Neither round is in the ledger.
- (F9) Reading for the coordinator (SKETCH, 1.5(f)): a multiscale construction suggests admissible configurations of size $m^{4/3+o(1)}$ for the row-type maps. If that extends to all of $\mathcal M(1,3)$, Q-SK can give at most $\epsilon=\frac13$. The first concrete test for Q-SK is whether the row-type ladders can be made cheaper than $m^2/\lambda$.

## Hand-back

Referee of line 04 (`05-referee-04.md`). No PROVED claim fails; nothing leaves the linear regime.
- S36590 Correct (state counts, union bound, Chernoff $D(0.2\|0.419)=0.108$, $D(0.3\|0.419)=0.030$, $c_*>0.4193$).
- S36591 Correct with fixes. With S35940 in place of the wrong S35904 the Sylvester item survives (same inequality; $\Lambda_m$ twice gives $2^{m+1}$). The cap is at $A|B$ only. $T^{**}$ fails plain Kraft at cuts splitting no Bell pair; a nested-random ladder of $O(\sqrt{m/\log m})$ states should repair it (SKETCH).
- S36592 Correct; every value recomputed. $\mathcal L\psi=\frac{m-2}42^{-m/2}W_{A\setminus F}$ exactly ($c_0=0$).
- Lemma 4 (PMK) Correct, NORM-BASED through S35900 with the high count $h$; needs the $h=0$ convention; carded S36630. The "$T^{**}$ fails PMK" SKETCH is right (row map; image exponent $0$).
- S36593 (Q-SK): $v(\mathcal L)$ is undefined beyond product-bra maps. Fixed with an explicit $v\le\chi$ (S0030 + odd projector). Then it is well posed, not a restatement, and not refuted by $T^*$, $T^{**}$, padding, look-alikes or shallow configurations. Admissibility is upward closed. PMK is automatic on shallow configurations. NEW PROVED (R1): product configurations satisfying the row-type survival counts need $\frac{125}{256}m\lceil m/2\rceil$ members. SKETCH: a multiscale construction suggests $m^{4/3+o(1)}$ admissible states, i.e. $\epsilon\le\frac13$ at best.
- S36594 (SE) well posed, consistent; the Description's "$\mu_X$-bras never kill $\psi$" is false for $X\supseteq B$ ($\langle+|\langle-|\langle0|^{m-2}$).
- S36595 Correct as a reduction; add S0314 and the PMK card to `uses`, assume the corrected Q-SK.
Cards in `attacks/round55-beyond-linear/cards-05/`: `S36630-per-map-kraft-dichotomy-PMK.md`, `S36631-product-configurations-need-quadratic-size.md`, `S36632-survival-and-operator-picture-cap-at-block-cut-corrected.md`, `S36633-Q-SK-with-explicit-W-law-values.md`, `S36634-QSK-explicit-implies-second-layer-superlinear.md`.
