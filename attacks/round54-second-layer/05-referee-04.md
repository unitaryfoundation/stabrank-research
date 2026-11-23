# Round 54 referee of line 04 (operator uncertainty)

Status: complete. 9 cards checked. Correct: S35900, S35903, S35905, S35907, S35908. Correct with fixes: S35901 (wording), S35902 (Statement correct; Description and three file claims wrong, same monotonicity slip), S35906 (well posed; equivalent to a Schmidt-free form, Description misleading). Wrong as stated: S35904 (fails when a coefficient is $0$; corrected card `cards-05/S35940-graded-sylvester-span-form-nonzero-coefficients.md`), and in any case a duplicate of the first step of the refereed [[S33090]].

Referee of `04-operator-uncertainty.md` and of the cards S35900-S35908 in `cards-04/`. I did not write the work. Every verdict records what I checked line by line. No Bash, no code; hand checks only.

## 0 Inputs read

- `00-brief.md`; `04-operator-uncertainty.md` in full; the nine cards in `cards-04/`.
- [[S2303]] and `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` Sections 1-4 (Lemmas 1.1-1.3, 2.1, Theorem 2.2, the deficit items 1-4 of Section 3, Theorem 3.1, Theorem 4.1). INDEX rows of S2300-S2306.
- [[S0338]], [[S0339]], [[S1125]], [[S32940]], [[S33090]], [[S33091]], `ledger/TEMPLATE.md`; INDEX rows of S0030, S0314, S0317, S0318, S0320, S32800-S32807, S32860-S32875, S33090-S33098.

## 1 Verdicts per card

### S35900 (Theorem 1, corank uncertainty): Correct

Checked:
1. **Lemma 0.** With the bipartite normal form $s=(U_A\otimes U_B)(|\Phi_2\rangle^{\otimes r}|0\rangle_A^{\otimes(n-r)}|0\rangle_B^{\otimes(n-r)})$: $\mathrm{Op}(\alpha\otimes\beta)=|\beta\rangle\langle\bar\alpha|$ gives $\mathrm{Op}((U_A\otimes U_B)w)=U_B\,\mathrm{Op}(w)\,U_A^T$, $\mathrm{Op}(|\Phi_2\rangle)=2^{-1/2}\mathbb 1_2$, $\mathrm{Op}(|00\rangle)=|0\rangle\langle0|$, so $\mathrm{Op}(s)=2^{-r/2}U_B\Pi_{n-r}U_A^T$, and $U_A^T=\overline{U_A^\dagger}$ is Clifford (conjugation preserves the Pauli group). The converse formula is right. So for $|A|=|B|=n$ every stabilizer state is, as a map $A\to B$, a nonzero multiple of a partial Clifford, and conversely. For $|A|\ne|B|$ this holds only after padding (Section 1.0), which preserves $r_s$ and the singular values of the target; the card's Statement concerns square operators only, which is consistent.
2. **Induction.** The claim $P(t)$ ("$\le t$ unit stabilizer states of deficit $\le a$ give $\Lambda_{\mathcal M}^2\le2^ab_t\|\cdot\|^2$, all $a$") is exactly the statement proved inside S2302's file ("inducting on $t$ simultaneously over all deficits", proof of Theorem 3.1). I re-ran both branches: no-large-cluster branch via Lemma 4.4 (Pauli translates of a deficit-$\le a$ member give an orthonormal basis of deficit $\le a$) and Lemma 4.2, bound $2^a(2K)^{2r-3}\le2^aD$; large-cluster branch via $v=Pv+2\mathbb E_gQ_gv$, $\mathbb E_g\|Q_gv\|^2=\frac12\|(\mathbb 1-P)v\|^2$, Lemma 4.3 (deficit $+1$), Jensen, Cauchy-Schwarz: $2^{a/2}\sqrt{D+4b_{t-r}}$. Recurrence $b_t=D+4b_{t-r}$ solves to $D\frac{4^{\lfloor t/r\rfloor+1}-1}3$; one-at-a-time $b_t=1+4b_{t-1}$, $b_0=0$, gives $\frac{4^t-1}3$. The remark on $a>n$ is harmless (the induction is on $t$).
3. **$\Lambda_C=\Lambda_{\mathcal M}$**: deficit-$0$ unit stabilizer states are exactly the $|C\rangle\rangle$ (Lemma 0 at $c=0$), and $X\mapsto|X\rangle\rangle$ is linear with $\||X\rangle\rangle\|^2=2^{-n}\|X\|_F^2$; $\|X\|_{\mathrm{op}}\le\Lambda_C(X)$.
4. **$\mathcal B_*$** is exactly the function of S2303's file Theorem 4.1(2); $\mathcal B_*\le\mathcal B$ is that file's computation (I rechecked both regimes $k\le8L$, $k>8L$). Monotonicity: every candidate at $k+1$ is at least a candidate at $k$ (the new $r=k+1$ candidate is $5(2k+2)^{4k+4}>\frac{4^k-1}3$). Correct.
5. **Tightness at $k=1$.** $\Pi_c=2^{-c}\sum_{S\subseteq[c]}Z_S$ has $\Lambda_C=1=\|\Pi_c\|_{\mathrm{op}}$, $\|\Pi_c\|_F^2=2^{n-c}$, $\mathcal B_*(1)=1$: both inequalities are equalities, for every $c$. So the factor $2^c$ cannot be lowered at $k=1$. (Nothing is claimed for $k\ge2$; the sentence "nothing else replaces it" in the file is not a claim and should be dropped.)

The proof in the file is complete modulo the refereed lemmas it cites. PROVED stands.

### S35901 (Corollary 2, Schmidt-separated decompositions): Correct with fixes (wording only)

Checked:
1. **Main inequality.** After padding to $n=\max(|S|,|S^c|)$ every term $c_s\mathrm{Op}(s)$ with $c_s\ne0$ is a scaled partial Clifford of corank $n-r_s\le n-r$; $\mathrm{Op}(v)\ne0$; Theorem 1 with $c=n-r$, $k=N$ gives $\sigma\ge2^r/\mathcal B_*(N)$. Then $\log_2\mathcal B_*\le12\sqrt{N\log_2 2N}$ and $\mathcal B_*(N)\le\frac{4^N-1}3<4^N$ give the two consequences. Correct.
2. **Item (1).** $\sigma=1$. From $144N\log_2(2N)\ge r^2$: if $N<r^2$ then $\log_2(2N)<2\log_2r+1$, so $N>r^2/(288\log_2r+144)$; if $N\ge r^2$ the bound is trivial. Correct for $r\ge2$.
3. **Item (2).** $\sum_{|x|=2}|x\rangle=\delta_S|0\rangle+W_SW_{S^c}+|0\rangle\delta_{S^c}$ (unnormalized). Left factors have weights $2,1,0$ on $S$, right factors $0,1,2$ on $S^c$: both triples orthogonal, so this is an SVD with singular values $\sqrt{\binom p2},\sqrt{p(n-p)},\sqrt{\binom{n-p}2}$, all nonzero for $2\le p\le n-2$. $\sigma=\binom n2/\max\le3$; at $p=n/2$ the max is $p^2$ and $\sigma=2-\frac2n$. Correct.
4. **Item (3).** With the card's definition (isometries $J_\nu$ on the odd sector $\mathcal O_a$, each $s_\nu=\sum_o|o\rangle\otimes J_\nu|o\rangle$ a multiple of a stabilizer state), $\operatorname{rank}\mathrm{Op}(s_\nu)=\dim\mathcal O_a=2^{a-1}$, and $\sum_\nu c_\nu s_\nu=\kappa\sum_o\langle W_a|o\rangle|o\rangle\otimes|W_b\rangle=\kappa\,W_a\otimes W_b$ ($W_a$ is real and odd), of stable rank $1$ across $L|R$. So $\mathcal B_*(N)\ge2^{a-1}$, $N=\Omega(a^2/\log a)$, independent of $b$. At $a=3$: $\mathcal B_*(2)=5\ge4$, so vacuous for $N\ge2$, as stated. Correct.

Fixes:
- (F1) The file's proof of item (3) takes "Schmidt exponent $a-1$" from S32940's Description, which treats $a=3$ only. Use the card's definition of encoder (isometry on $\mathcal O_a$ whose graph state is stabilizer) in the file too; then the exponent is $\operatorname{rank}J_\nu=2^{a-1}$, no citation needed.
- (F2) "growing-$a$ pure case of [[S32940]]" is a generalization, not a case: S32940 is at $a=3$ and asks for a $b$-dependent bound; item (3) is $b$-independent. Say "the analogue for general $a$".
- (F3) Description: "[[S35902]] shows that one lower-rank term undoes it" should read "one term of exponent in $[\rho-\log_2\mathcal B_*(|T_{\ge\rho}|),\rho)$ satisfies the threshold inequality" (see slip S1 under S35902).

### S35902 (Lemma 3, Kraft-gap): Statement correct; Description and three claims of the file wrong (one slip)

Checked, correct:
- **(a)** $H_\rho$ has $|T_{\ge\rho}|$ terms of corank $\le n-\lceil\rho\rceil$, so $\mathrm{sr}(H_\rho)\ge2^{\lceil\rho\rceil}/\mathcal B_*(|T_{\ge\rho}|)$; and $\mathrm{sr}\le\operatorname{rank}H_\rho\le R_X+\sum_{r_s<\rho}2^{r_s}$ by subadditivity. "Automatic when $T$ is optimal": a vanishing sub-sum over $T_{\ge\rho}\ne\emptyset$ could be deleted. Correct.
- **(b)** LHS of (a) $\le R_X+N2^{\rho-g}\le(N+1)2^{\rho-g}$ and $\mathcal B_*(|T_{\ge\rho}|)\le\mathcal B_*(N)$ (right direction: a lower bound on sr is weakened). Correct.
- **(d) / card (c)** $(\mathbb 1+Z_1Z_2CZ_{12})/2=|00\rangle\langle00|$ (checked on $00,01,10,11$: exponents $0,1,1,3$); the product over $t$ pairs expands into $2^t$ diagonal Cliffords (common coefficient $2^{-t}$, irrelevant for sr) with sum of stable rank $1$ on $2t$ qubits, so $\beta(2^t)\ge4^t$ and $\beta(k)\ge4^{\lfloor\log_2k\rfloor}>k^2/4$. Correct.

**The slip (S1).** The bound in (a) is $2^\rho/\mathcal B_*(h)$ with $h=|T_{\ge\rho}|\le N$. Since $\mathcal B_*$ is nondecreasing, $2^\rho/\mathcal B_*(h)\ge2^\rho/\mathcal B_*(N)$: replacing $h$ by $N$ makes the demand *smaller*, so every statement of the form "a low term of exponent $\rho-\log_2\mathcal B_*(N)$ (or $\rho-\lambda(N)$, or $\rho-2\log_2N+2$) meets (a)" is wrong when $h\ll N$. Three places use it:

1. **File Lemma 3(c), first sentence** ("(a) holds as soon as one term has $r_s\ge\rho-\log_2\mathcal B_*(N)$"; proof "contributes $2^{r_s}\ge2^\rho/\mathcal B_*(N)$"). Counterexample to the numerical claim: $h=1$, $N=2$, $R_X=1$, the low term at $\rho-\log_25$; demand $2^\rho/\mathcal B_*(1)=2^\rho$, supply $1+2^\rho/5$. Also the term must have $r_s<\rho$ (a high term contributes nothing to the left side). Correct form: *one term with $\rho-\log_2\mathcal B_*(|T_{\ge\rho}|)\le r_s<\rho$ meets (a).* The second sentence ("in particular for one-term decompositions") is a non sequitur: a one-term decomposition need not consist of product states; it satisfies the system for the separate reason in Proposition 6(3).
2. **File Lemma 3(d), consequence** ("(a) is met by a single term with $r_s\ge\rho-2\log_2N+2$: Schmidt ranks up to $N^2/4$ are invisible"). Same counterexample with $\beta(1)=1$, which is admissible ($\mathrm{sr}$ of one unitary is $2^n$). Correct form: *a term with $\rho-2\log_2h+2\le r_s<\rho$, $h=|T_{\ge\rho}|$*; i.e. "a sum of $h$ terms is invisible at thresholds $2^\rho\le h^2/4$". The card's Description sentence "no improvement of Sinha-Lovitz can see terms of Schmidt rank below $N^2/4$" must be changed accordingly: the example shows $2^t$ terms of Schmidt rank $4^t$ summing to stable rank $1$; the invisible quantity is the ratio $2^\rho/(\text{low mass})$ up to $h^2/4$, not a Schmidt rank below $N^2/4$.
3. **"The warning, checked": the ladder** ("a ladder of $\lceil r_{\max}/\lambda(N)\rceil$ terms already satisfies every instance of (a)"). **Wrong.** One term per rung at $r_{\max},r_{\max}-\lambda,\dots$ with $\lambda=\lambda(N)\ge2$ violates (a) at $\rho=r_{\max}$: $h=1$, demand $2^{r_{\max}}/\mathcal B_*(1)=2^{r_{\max}}$, supply $R_X+\sum_{j\ge1}2^{r_{\max}-j\lambda}<R_X+2^{r_{\max}-1}$. (This is plain rank subadditivity: a single top term must be cancelled by rank mass $\ge2^{r_{\max}}-R_X$.) A profile that does satisfy every instance (my check): $h_0$ terms at $\ell_1=r_{\max}$, then single terms at $\ell_{j+1}=\ell_j-\log_2\mathcal B_*(h_0+j-1)$ down to $0$; for $\rho\in(\ell_{j+1},\ell_j]$ the demand is $\le2^{\ell_j}/\mathcal B_*(h_0+j-1)=2^{\ell_{j+1}}$. With $\log_2\mathcal B_*(h)\ge\min(2h-2,\,4\sqrt2\sqrt{h\log_2 2h}-2)$ (AM-GM on each candidate) and $h_0\approx r_{\max}^{2/3}$ this has $O(r_{\max}^{2/3})$ terms. So the *conclusion* "the graded system bounds nothing beyond order $m^{2/3}$" survives, as SKETCH, but the stated ladder and the phrase "a ladder satisfies" in the hand-back and in the card's Description are false.

Also: "Pigeonhole over coranks (PROVED that it fails ...)" is a statement about a method, not a theorem; the arithmetic ($m/(N+1)>\lambda(N)$ iff $N=O((m^2/\log m)^{1/3})$, resp. $O(m/\log m)$ with $\lambda\ge2\log_2N-2$) is right. Relabel SKETCH.

Verdict: the card's Statement (a), (b), (c) is correct and PROVED; the card's Description must be fixed (F4)-(F6) before adoption.

### S35903 (Theorem 4, high Schmidt or low dimension): Correct

Checked:
1. $r_s\le d_s$: the $B$-marginal of $s$ is supported on $\mathrm{span}\{|y\rangle:y\in\mathrm{proj}_B\mathrm{supp}\,s\}$, of dimension $2^{d_s}$.
2. Elimination of $H=\{d_s>D\}$: if $Y_H\ne0$, Theorem 1 ($k=|H|\le N$, corank $\le n-\rho_H$; $\mathcal B_*(|H|)\le\mathcal B_*(N)$ is the right direction here) gives $\mathrm{sr}(Y_H)\ge2^{\rho_H}/\mathcal B_*(N)$, while $Y_H=\mathrm{Op}(v)-\sum_Lc_s\mathrm{Op}(s)$ has rank $\le R_X+|L|2^D\le(N+R_X)2^D$, with $R_X=1$ for $W_m\otimes W_m$ across $A|B$ and $R_X=3$ for $D^n_2$ at $2\le|S|\le n-2$ (S35901(2)). Contradiction with the strict hypothesis; so $\sum_Lc_ss=v$.
3. Rows: $\langle e_j|_B(W_m\otimes W_m)=m^{-1/2}W_m$; $\langle e_j|_Bs$ is $0$ or a multiple of a stabilizer state, nonzero iff $e_j\in\mathrm{proj}_B\mathrm{supp}\,s$; [[S0030]] forces $\lceil m/2\rceil$ terms of $L$ per row. Distinct unit vectors are affinely independent over $\mathbb F_2$ (an even nonempty set sums to its nonzero indicator), so an affine space of dimension $d$ contains at most $d+1$ of them. Summing: $m\lceil m/2\rceil\le\sum_L(d_s+1)\le N(D+1)$. For $D^n_2$: $\langle e_j|_{S^c}\delta_n=W_S$ (weight-$1$ part on $S$), rank $\lceil|S|/2\rceil$, $|S^c|$ rows. Correct. No optimality used; zero coefficients harmless.
4. "Reading": the contrapositive (fewer than $m\lceil m/2\rceil/(D+1)$ terms forces a wall term) and $\lambda(N)=O(m^{(1+\kappa)/2}\sqrt{\log m})\ll m^{1-\kappa}$ iff $\kappa<1/3$ are right.

Remarks (no change to the verdict): the row count $\sum_s(d_s+1)\ge m\lceil m/2\rceil$ holds for *every* decomposition of $W_m\otimes W_m$ and is the $W\otimes W$ analogue of round 53's block dimension reach (S35500); cite it. The card's `uses` lists S35902, which the proof does not use (only S35900). The "Several cuts" and "Round-52 Schmidt-rank-4 terms" paragraphs are correct as SKETCH (the product state $|+\rangle^{\otimes K}|0\rangle$ and the X-basis GHZ factor check out).

### S35904 (Lemma 5, graded Sylvester): Wrong as stated (zero coefficients); duplicate of [[S33090]]

**Counterexample.** $|A|=|B|=2$, $v=|00\rangle_A|00\rangle_B$, $T=\{s_1=|0000\rangle,\ s_2=|\Phi_2\rangle_{A_1B_1}|\Phi_2\rangle_{A_2B_2}\}$, $c_1=1$, $c_2=0$. Then $\sum_s2^{r_s}=1+4=5$, but $U_A=U_B=\mathbb C^4$ and $\operatorname{rank}\mathrm{Op}(v)=1$, so the right side is $4+4-1=7$. The proof breaks at "factor $c_s\mathrm{Op}(s)=Q_sP_s^\dagger$ with $Q_s,P_s$ of full column rank $2^{r_s}$", impossible when $c_s=0$. With all $c_s\ne0$ the proof is correct (I checked: $\operatorname{rank}[Q_s]_s=\dim U_B$, $\operatorname{rank}[P_s]_s=\dim U_A$, Sylvester with inner dimension $\sum_s2^{r_s}$). Corrected card: `cards-05/S35940-graded-sylvester-span-form-nonzero-coefficients.md`.

**Duplicate.** The refereed [[S33090]] (round 52) states $\sum_s\mathrm{SR}(s)\ge\chi(\mathrm{Col}_A\psi)+\chi(\mathrm{Col}_B\psi)-\mathrm{SR}(\psi)$, and its proof is exactly this Sylvester step followed by $\dim U\ge\chi(\mathrm{Col})$. Lemma 5 is that first step; its consequences in the file ($\dim U_A\ge\lceil m/2\rceil$, "only $m-1$", "product decompositions: $N\ge\dim U_A+\dim U_B-1$") are S33090's Description and [[S33091]]. The file did not cite S33090. Recommendation: do not adopt S35904; adopt S35940 only if the span form is wanted separately (it cites S33090).

**Circular sub-goal.** For product decompositions $\dim U_A\le N$ and $\dim U_B\le N$, so "a superlinear lower bound on $\dim U_A+\dim U_B$" (card Description; file Section 2, last paragraph) is equivalent to the superlinear term bound up to a factor $2$. It is a restatement, not a reduction; delete "would therefore give" / "Lemma 5 reduces it to".

### S35905 (Proposition 6, spectral barrier): Correct

Checked:
1. For $\alpha_A\otimes\beta_B$ the Schmidt decomposition across $S_A\cup S_B$ is the product of the two. $W_m$ across $p=|S_A|$: coefficients $(\sqrt{p/m},\sqrt{1-p/m})$, rank $2$ for $0<p<m$; $\mathrm{GHZ}_m$: $(2^{-1/2},2^{-1/2})$; both rank $1$ at $p\in\{0,m\}$; equal spectra iff $p\in\{0,m/2,m\}$. Hence equal ranks at every cut, equal spectra on the doubly balanced family. Off it the ratio of stable ranks per side is $2\max(p/m,1-p/m)<2$, as stated.
2. $\psi_3$: for $2\le|S|\le n-2$, $\{|0_S\rangle,|1_S\rangle,|+_S\rangle\}$ and the same on $S^c$ are independent, rank $3$ = rank of $\delta_n$ (S35901(2)). For $|S|=1$: left factors span $\mathbb C^2$, right factors independent ($n-1\ge2$), rank $2$; $\delta_n=|0\rangle\delta_{n-1}+|1\rangle W_{n-1}$ has rank $2$. The case $|S|=n-1$ is the same by symmetry (not written; add). Trivial cut: rank $1$. $\chi(\psi_3)\le3$.
3. Item (3) is immediate from (1), (2): $F(W_m^{\otimes2})=F(\mathrm{GHZ}_m^{\otimes2})\le1$, $F(D^n_2)=F(\psi_3)\le3$. The "Concretely" checks (one-term $\{\mathrm{GHZ}^{\otimes2}\}$: $R_X=2^{r_s}$ and flat $\sigma=2^{r_s}$; three product terms of $\psi_3$: Lemma 3 vacuous at $r_s=0$) are right.

Fix (F7): the sentence in Section 1.3, "Everything in 1.1-1.2 sees the target only through its cut ranks and stable ranks (Proposition 6 ... cannot give more than $1$)", is false for Lemma 5, whose use needs $\chi(\mathrm{Col}_A\psi)$ (non-spectral) and yields rank mass $m-1$. Restrict it to Theorem 1, Corollary 2 and Lemma 3.

### S35906 (TS, wall removal): well posed, not a restatement of the target; Correct with fixes (Description)

Well posed: $d_s$, $r_s$, $\mathcal B_*$, the level $\lfloor m'^{1-\kappa}\rfloor\ge1$ and all quantifiers are defined; $|T'|\le C|T|$ bounds $m'$ (Theorem 4). I add one equivalence that changes how the card should be read.

**Remark R (PROVED here).** For a stabilizer decomposition $T'$ of $W_{m'}\otimes W_{m'}$ and $D\ge0$ write $\gamma_D(m')$ for the least size of a decomposition all of whose terms have $B'$-support dimension $\le D$. Then
(i) $T'$ wall-free at level $D$ $\Rightarrow$ the terms with $d_s\le D$ alone decompose $W_{m'}\otimes W_{m'}$; hence the least size of a wall-free decomposition at level $D$ equals $\gamma_D(m')$;
(ii) TS is equivalent to **TS$_0$**: there are $C,\kappa,m_0$ with $\min_{m'\ge m/C}\gamma_{\lfloor m'^{1-\kappa}\rfloor}(m')\le C\,\gamma(m,m)$ for all $m\ge m_0$.
*Proof.* (i) is the first step of Theorem 4(1) applied to $T'$ (it needs only the wall-free hypothesis with $N=|T'|$): $Y_H=0$, so $L$ decomposes. Conversely a decomposition with all $d_s\le D$ is wall-free (no term has $d_s>D$). (ii) TS for all $T$ is TS for an optimal $T$ ($|T|=\gamma(m,m)$), since larger $|T|$ only weakens $|T'|\le C|T|$; by (i) a wall-free $T'$ with $|T'|\le C|T|$ exists iff $\gamma_D(m')\le C|T|$. $\square$

Consequences for the card. (a) The Schmidt-exponent clause of TS is decorative: any highly entangled terms of a wall-free decomposition sum to zero, so TS is a pure dimension-restriction statement ("restricting the dictionary to $B$-dimension $\le m'^{1-\kappa}$ costs a constant factor, after a constant rescaling of $m$"), and Proposition 7 then needs only the row count. The Description's "the smallest statement ... that would let the operator picture finish" and "a proof would be a new exchange step: replace a high-dimensional, low-Schmidt-rank term by highly entangled or low-dimensional terms" overstate the role of the operator picture: highly entangled replacement terms can never help; the exchange must produce low-dimensional terms only. State TS$_0$ in the Description. (b) Not a restatement: TS$_0$ is implied by [[S0338]] (Proposition 8) and implies superlinear $\gamma(m,m)$ (Proposition 7); it is equivalent to S0338 iff $\gamma_{\lfloor m^{1-\kappa}\rfloor}(m)=\Theta(m^2)$, which is open (the row count gives only $\ge m^{1+\kappa}/4$; splitting $B$ into blocks $B_k$ of size $\le D$ gives $\gamma_D(m)\le\sum_k\gamma(m,|B_k|)$, which is $\ge m^2/4$ if [[S0339]] holds, so blocks do not help). Neither strictness nor equivalence is proved; the file's wording "sits between" is correct, the card's "not vacuous for decompositions of size between $m^{1+\epsilon}$ and $o(m^2)$" has no precise content and should be replaced by TS$_0$.

Also: "By [[S35902]](c), no stable-rank inequality can ever see such terms" (card Description) is heuristic; wall terms with $r_s\le D$ escape any threshold above $D$ for the trivial reason that they lie below it. Keep as heuristic or drop.

### S35907 (Proposition 7, TS gives superlinear rank): Correct

Checked: apply TS to an optimal $T$; Theorem 4(1) to $T'$ (its hypothesis is exactly wall-freeness with $N=|T'|$; no optimality needed); $m'\lceil m'/2\rceil/(\lfloor m'^{1-\kappa}\rfloor+1)\ge\frac{m'^2/2}{2m'^{1-\kappa}}=m'^{1+\kappa}/4$ since $m'^{1-\kappa}\ge1$; $C\gamma(m,m)\ge(m/C)^{1+\kappa}/4$ gives $\gamma(m,m)\ge m^{1+\kappa}/(4C^{2+\kappa})$. Then $\chi(D^n_2)\ge\chi(D^{2\lfloor n/2\rfloor}_2)\ge\gamma(\lfloor n/2\rfloor,\lfloor n/2\rfloor)$ by [[S0314]] and [[S0320]] (balanced bipartition), $\ge n^{1+\kappa/2}$ for large $n$. Reduction card form (`assumes` S35906, `concludes` S1125) is right. By Remark R the proof uses only the row count after (i); the Description may say so.

### S35908 (Proposition 8, S0338 gives TS): Correct

Checked: $T'=(\sum_i\sigma_i)\otimes(\sum_j\sigma_j)$ is a stabilizer decomposition of $W_m\otimes W_m$ with $\lceil m/2\rceil^2\le(m+1)^2/4\le m^2\le|T|/c_0$ terms (for $m\ge1$, $m\ge m_0$); every term has $B$-support $\{e_{2j-1},e_{2j}\}$ (an affine line) or $\{e_m\}$, so $d_s\le1\le\lfloor m^{1-\kappa}\rfloor$ and wall-freeness is vacuous. $m'=m$, $C=\max(1,1/c_0)$, same $m_0$, every $\kappa\in(0,1)$. Correct. (In the language of Remark R: $\gamma_1(m)\le\lceil m/2\rceil^2$.)

## 2 List of fixes

- (F1) File Corollary 2(3) proof: define the encoder for general $a$ as in card S35901 (isometry on $\mathcal O_a$ with stabilizer graph state); drop the reliance on S32940's $a=3$ Description.
- (F2) S35901 Description and file: "growing-$a$ pure case of S32940" becomes "general-$a$ analogue of S32940".
- (F3) S35901 Description: "one lower-rank term undoes it" becomes "one term of exponent in $[\rho-\log_2\mathcal B_*(|T_{\ge\rho}|),\rho)$ satisfies (a)".
- (F4) File Lemma 3(c): replace $\mathcal B_*(N)$ by $\mathcal B_*(|T_{\ge\rho}|)$ and require $r_s<\rho$; replace "in particular for one-term decompositions" by "and one-term decompositions satisfy it by Proposition 6(3)". Same fix in "The warning, checked" ("one low term of exponent $\rho-12\sqrt{N\log_2(2N)}$" becomes $\rho-\log_2\mathcal B_*(|T_{\ge\rho}|)$).
- (F5) File Lemma 3(d) consequence and Section 2 ("Schmidt ranks up to $N^2/4$ / below $|T|^2/4$ are invisible"): replace $N$ by $h=|T_{\ge\rho}|$ and "Schmidt ranks" by "the ratio $2^\rho/$(low mass)"; card S35902 Description likewise.
- (F6) File "The warning, checked", hand-back line 3, card S35902 Description: delete "a ladder of $\lceil r_{\max}/\lambda(N)\rceil$ terms satisfies every instance of (a)" (false: fails at $\rho=r_{\max}$); replace by the top-cluster ladder of Section 1 (S35902, item 3), of size $O(r_{\max}^{2/3})$, labelled SKETCH. Relabel "Pigeonhole ... PROVED that it fails" as SKETCH.
- (F7) File Section 1.3 first sentence: exclude Lemma 5 from "sees the target only through cut ranks and stable ranks".
- (F8) S35904: do not adopt (wrong with zero coefficients; first step of the refereed S33090). If wanted, adopt `cards-05/S35940-graded-sylvester-span-form-nonzero-coefficients.md`. Delete the product-case "span sub-goal" as a reduction (it is a restatement up to a factor $2$, since $\dim U_A,\dim U_B\le N$), in the card and in file Section 2.
- (F9) S35906 Description: add TS$_0$ (Remark R) and drop "new exchange step ... highly entangled" and "not vacuous between $m^{1+\epsilon}$ and $o(m^2)$". S35907 Description: note that after Remark R(i) only the row count is used.
- (F10) S35903: cite round 53's S35500 for the row-count/dimension-reach analogue; drop S35902 from `uses`. Prop. 6(2) proof: add the case $|S|=n-1$ (symmetric).
- (F11) File Theorem 1 answer: drop "nothing else replaces it" (no claim behind it).

Labels after review: PROVED stands for Lemma 0, Theorem 1, Corollary 2, Lemma 3(a)(b) and the bound $\beta(k)>k^2/4$, Theorem 4, Proposition 6, Propositions 7 and 8, and Lemma 5 under $c_s\ne0$. Lemma 3(c) and the consequence sentence of 3(d) are wrong as written and true after (F4), (F5). The ladder claim is wrong; its corrected form and the pigeonhole paragraph are SKETCH. The "necessary sub-goal" of Section 2 is heuristic ("any proof must ...") and its product-case reduction is circular (F8).

## Hand-back

Referee of line 04 (`05-referee-04.md`). No counterexample to any main theorem; one wrong card statement, one recurring slip, one duplicate, one reformulation of TS.
- S35900 Correct: the deficit-graded induction of S2302's proof, re-run; partial Cliffords = Op of stabilizer states on $n:n$ (padding otherwise); $\mathcal B_*$ is S2303's file Theorem 4.1(2); $2^c$ exact at $k=1$ ($\Pi_c$, both inequalities equal).
- S35901 Correct with wording fixes (encoder for general $a$; "analogue", not "case", of S32940). Item (1), $\sigma\le3$ and $\sigma=2-2/n$ for $D^n_2$ checked.
- S35902 Statement correct. Slip: the demand in (a) is $2^\rho/\mathcal B_*(|T_{\ge\rho}|)$, and the file replaces $|T_{\ge\rho}|$ by $N$ in the wrong direction, so 3(c), the 3(d) consequence ("ranks up to $N^2/4$ invisible") and the ladder are wrong. The one-term-per-rung ladder fails (a) at $\rho=r_{\max}$ (it violates rank subadditivity). A top-cluster ladder of $O(r_{\max}^{2/3})$ terms does satisfy every instance, so the order-$m^{2/3}$ conclusion holds, as SKETCH.
- S35903 Correct (elimination of the high part, rows, affine independence of unit vectors); cite S35500, drop S35902 from uses.
- S35904 Wrong as stated: it fails when some $c_s=0$ ($|A|=|B|=2$, $|0000\rangle+0\cdot$two Bell pairs: $5<7$). It is also the first step of the refereed S33090, which the file does not cite. Do not adopt it. Corrected card: `attacks/round54-second-layer/cards-05/S35940-graded-sylvester-span-form-nonzero-coefficients.md`. The product-case "span sub-goal" is circular ($\dim U_A\le N$).
- S35905 Correct (add the case $|S|=n-1$); the Section 1.3 claim "all of 1.1-1.2 is spectral" excludes Lemma 5.
- S35906 Well posed, not a restatement. But (proved in my file, Remark R) TS is equivalent to TS$_0$: $\min_{m'\ge m/C}\gamma_{\lfloor m'^{1-\kappa}\rfloor}(m')\le C\gamma(m,m)$, with $\gamma_D$ the rank over terms of $B$-dimension $\le D$. Reason: the highly entangled terms of a wall-free decomposition sum to zero. So the Schmidt clause is decorative, and the "exchange to highly entangled terms" reading in the Description is misleading; it equals S0338 iff $\gamma_{m^{1-\kappa}}(m)=\Theta(m^2)$, which is open.
- S35907, S35908 Correct as reduction cards (constants, S0314/S0320 step, product decomposition with $d_s\le1$ checked).
Fixes F1-F11 are in Section 2 of my file.
