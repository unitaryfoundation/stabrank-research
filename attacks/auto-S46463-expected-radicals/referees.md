# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s47700

### Referee report on S47700 (Theorem R with expected radicals)

Referee: fresh-context agent, 2026-12-09. Proof checked line by line: `attacks/auto-S46463-expected-radicals/README.md#02-proof-theorem-r-star`. Inputs read: the card S47700; the cards S2303, S35820, S36473, S36660, S36750; `attacks/round55-beyond-linear/06-referee-01.md` Section 1.6; `attacks/round55-beyond-linear/09-referee-UC.md` Sections 1.1-1.4. No shell, no numerics beyond hand arithmetic.

**Verdict: Correct with minor fixes.** Every step of the proof is right and the arithmetic checks. But part (a) is a weaker restatement of the refereed card [[S36750]] ($G\le8+\log_2N+12\sqrt{28N\log_2(56N)}$, smaller than $\Lambda^*(N)$ for every $N\ge1$), which the card neither cites nor mentions, and the Description's novelty and "Use" claims are wrong because of it (fix F1). NORM-BASED (through [[S2303]](2)).

#### Checks

1. **Lemma A (re-derived; Correct).** If $t\ge u$, some $u$-dimensional $U\le R$ lies in $V_X$. Gaussian binomial: $\binom du_2=\prod_{i<u}\frac{2^{d-i}-1}{2^{u-i}-1}\le\frac{2^{u(d-u)}}{\prod_{j=1}^u(1-2^{-j})}\le3.47\cdot2^{u(d-u)}$, as $\prod_{j\ge1}(1-2^{-j})>0.2887$ (zero subspaces if $u>d$). $\Pr[U\le V_X]=\binom{w-u}{x-u}_2/\binom wx_2=\prod_{i<u}\frac{2^{x-i}-1}{2^{w-i}-1}\le2^{-u(w-x)}$, each factor being $\le2^{x-w}$ since $x\le w$ (and $0$ if $u>x$). Union bound and $-u^2\le0$: $\Pr[t\ge u]\le3.5\cdot2^{-u(w-x-d)}$. Correct (the bound even holds with an extra $2^{-u^2}$).

2. **Lemma B (re-derived; Correct).** I checked the R1(ii) argument in 06 §1.6 and 09 §1.2. The hypothesis $M\cap R=0$ enters only at one line: "$L\cap R\le M\cap R=0$". Everything after (the count of $r$-spaces $L\le V_P$ with $\beta(L,L)=0$, $L\cap R=0$; $\Pr[L\le V_X]\le2^{-r(w-x)}$; conditional uniformity of $M/L$ in $V_P/L$ given its dimension; $L^\perp/L$ of codimension $r$, which uses that $L$ is isotropic and the functionals $\beta(l,\cdot)$ are independent because $L\cap R=0$; $\mu\ge\mu_0$) uses only properties of $L$, never of $M\cap R$. On $\{\rho'\ge r\}$ an $r$-dimensional $L\le\mathrm{rad}(\beta|_M)$ with $L\cap R=0$ exists (an $r$-subspace of a maximal one still meets $R$ trivially), and it satisfies $L\le M\le V_X$, $\beta(L,L)=0$, $M\le L^\perp$. First moment: $\le3.5\cdot2^{r(\dim V_P-r+x-w)-r\mu_0-\binom r2}\le3.5\cdot2^{-\binom r2}$ since $\mu_0\ge\dim V_P+x-w-r$. So only an $r$-dimensional $L$ inside $\mathrm{rad}(\beta|_M)$ meeting $R$ trivially is needed, as claimed. Correct.

3. **Lemma C (re-derived; Correct).**
   - $\rho\le t+\rho'$: $\mathrm{rad}(\beta|_M)\le M\le V_X$, so $\mathrm{rad}(\beta|_M)\cap R\le V_X\cap R$ has dimension $\le t$; a complement $L$ of it inside $\mathrm{rad}(\beta|_M)$ has $L\cap R=L\cap(\mathrm{rad}(\beta|_M)\cap R)=0$ and $\dim L\ge\rho-t$. Correct.
   - $2^\rho\le2^t2^{\rho'}=\sqrt{4^t4^{\rho'}}\le\frac12(4^t+4^{\rho'})$. Correct.
   - $\mathbb E[4^Y]=1+\sum_{u\ge1}(4^u-4^{u-1})\Pr[Y\ge u]=1+\sum_{u\ge1}3\cdot4^{u-1}\Pr[Y\ge u]$ (Abel summation, $Y\ge0$ integer). Correct.
   - $\mathbb E[4^t]\le1+\sum_u3\cdot4^{u-1}\cdot3.5\cdot2^{-3u}=1+\frac{10.5}4\sum_u2^{-u}=3.625$, using $w-x-d\ge3$. Correct.
   - $\mathbb E[4^{\rho'}]\le1+10.5\sum_{r\ge1}2^{2r-2-\binom r2}$ and $2r-2-\frac{r(r-1)}2=\frac{(r-1)(4-r)}2$. Terms $r=1..9$: $1,2,2,1,\frac14,\frac1{32},2^{-9},2^{-14},2^{-20}$; tail from $r=8$ is $<2^{-13}$; sum $=6.2833\ldots<6.29$; $1+10.5\cdot6.29=67.045\le67.1$. Correct.
   - $\frac12(3.625+67.1)=35.36<36$. Correct.

4. **Theorem, part (a) (re-derived; Correct).**
   - Face: as in 06/09 ($W=C\cap\{x_k=x_l=1\}$, $D_W=D-2$, identity on all of $W$). $P_j\cap W$ has codimension $\le2$ in $P_j$; [[S35820]](a) gives $\dim\mathrm{Inv}\le D-G+2$, (b) gives $\dim R_j\le D-G+3=D_W-G+5$. Correct.
   - $x=G-8\ge1$ and $x\le D-8<D_W$ (the hypothesis forces $G\le D$), so $V_X$ exists. $w-x-\dim R_j\ge D_W-(G-8)-(D_W-G+5)=3$. Correct.
   - $V_P=V_j\le V_W$, $M=V_j\cap V_X$; Lemma C applies piece by piece with the same random $V_X$; linearity of expectation needs no independence. $\mathbb E[\sum_j2^{\rho_j}]\le36N$, so some $V_X$ has $s\le36N$ (an integer bound, $N$ being an integer). Correct.
   - Restricted piece: $P_j\cap X$ is a coset of $V_j\cap V_X$ and the form of a restriction is the restricted form, independent of the base point (09 §0), so its radical has dimension exactly $\rho_j$. Correct.
   - Uncertainty: by [[S35820]](c) (with $W'=X\cong\mathbb F_2^x$) the transform of piece $j$ is a stabilizer function supported on a coset of $\mathrm{rad}^\perp$, codimension $\rho_j$. Writing the indicator of a codimension-$c$ flat as $2^{-c}$ times a sum of $2^c$ characters gives $\le2^{\rho_j}$ full-support $\mathbb Z_4$-phases. This step is right, but it is **not** in the Statement of S35820, which has only (a), (b), (c): the "(d)" cited is missing (fix F2; the same miscitation is in S36660's Description).
   - $\lambda\ne0$ forces at least one piece to meet $X$, so the number $s'$ of phases is $\ge1$, $s'\le s\le36N$, and $\delta_0$ is a nonzero combination of them. [[S2303]](2), support form with $|\mathrm{supp}\,\delta_0|=1$: $2^x\le\mathcal B(s')\le\mathcal B(36N)$ ($\mathcal B$ increasing), so $x\le12\sqrt{36N\log_2(72N)}=72\sqrt{N\log_2(72N)}$, as $\sqrt{36}=6$ and $2\cdot36N=72N$. $G=x+8\le\Lambda^*(N)$. Correct.

5. **Part (b) and Size.**
   - (b): Corollary R2 (06 §1.6, re-checked in 09 §1.6) uses only (a) for the case-(C) instance of S36473 ($I=I_B$, $D=\dim C$, $G=G_k$, $1\le N'\le K-1$ pieces, $\dim\pi_{I_B}(C)\ge\frac p2+1\ge2$) and monotonicity: $G_k\le\Lambda^*(N')\le\Lambda^*(K)$. $\Lambda^*$ is strictly increasing on $N\ge1$. Correct.
   - $\nu$ bound: $\Lambda^*(\nu)\ge G$ gives $\nu\ge(G-8)^2/(5184\log_2(72\nu))$, $72^2=5184$. The right side contains $\nu$ itself (written "$N$" in the file); to conclude $\Omega(G^2/\log G)$ one needs $\nu(G)\le G^2$, which holds since $\Lambda^*(G^2)\ge72G\ge G$. Correct, but should say so (fix F3).
   - Crossover: $\Lambda^*<\Lambda$ follows from $36N\log_2(72N)<s_N\log_2(2s_N)$, i.e. $2^{\sqrt{2\log_2(16N)}}\log_2(2s_N)>18\log_2(72N)$ (the extra $\log_2N$ in $\Lambda$ only helps). At $N=32$: $2^{\sqrt{18}}=18.93$, $s_{32}=1211.6$, $\log_2(2423)=11.24$, left $212.8$; right $18\log_2 2304=201.1$. Matches "213 against 201". Both sides grow and the ratio increases, so it holds for all $N\ge32$. By hand: at $N=28$ the sufficient inequality already holds ($201.8>197.6$); at $N=24$ it fails, and directly $\Lambda(24)\approx1157.6<\Lambda^*(24)\approx1164.8$. So the crossover is between 24 and 28; "about $N=32$" is loose but not false.

6. **Statement against proof.** (a) is the Statement of S36660(a) with $\Lambda$ replaced by $\Lambda^*$, and the proof proves exactly that (with $G\le8$ trivial). (b) is S36660(b) with $\Lambda^*$, proved. `uses` [S0001, S2303, S35820, S36473, S36660] cover what is used. The tag NORM-BASED is right. **Duplicate:** the refereed card [[S36750]] (`ledger/cards/S36750-UC-with-order-G-squared-over-log-G.md`, proof in `09-referee-UC.md` §1.4) has the same hypotheses as S47700(a) and the bound $8+\log_2N+12\sqrt{28N\log_2(56N)}$. That bound is below $\Lambda^*(N)=8+12\sqrt{36N\log_2(72N)}$ for every $N\ge1$: at $N=1$ it is $\approx161$ against $\approx187$, and for large $N$ the ratio of the square-root terms is $\sqrt{36/28}\approx1.13$, which swamps $\log_2N$. So S47700(a) follows from S36750, and S47700(b) is a one-line corollary of S36750 by the R2 argument. The proof here differs from 09's (it avoids requiring $V_X$ to miss every radical, so drops the $\log_2N$, at the price of the constant 36), but the result is weaker. Also, [[S36900]] already carries $\Lambda^\#=\min(\Lambda,\Lambda^*_{S36750})$ into Lemma Q and S36821(b).

#### Fixes needed

- **F1 (duplication; Description and frontmatter).** Add [[S36750]] (and [[S36900]]) to `related`. In the Description, replace "The new bound is the smaller one from about $N=32$ on" with a sentence saying that (a) is implied by S36750, whose bound is smaller for all $N\ge1$, and that this card's contribution is part (b) with an $O(\sqrt{N\log N})$ bound plus a second proof of the order $\sqrt{N\log N}$ by expected radicals. The "Use" sentence about S47580/S47581 should point to S36750 (already refereed) instead of to this card. The coordinator may instead deprecate S47700 with `superseded_by` a card stating (b) with S36750's bound. The Statement itself is true and need not change.
- **F2 (citation).** "[[S35820]](d)" in the proof (uncertainty step) and in the Description's tail does not exist; the Statement of S35820 has (a)-(c). Cite S35820(c) for the support and give the one-line expansion ($\mathbf 1_{\text{codim-}c\text{ flat}}=2^{-c}\sum$ of $2^c$ characters), or cite `09-referee-UC.md` §1.4 where it is re-derived.
- **F3 (Size paragraph, cosmetic).** Write $\nu(G)\ge(G-8)^2/(5184\log_2(72\nu(G)))$ and add "and $\nu(G)\le G^2$", so the $\Omega(G^2/\log G)$ follows. Optionally replace "about $N=32$" by "for every $N\ge28$ (and $\Lambda$ is smaller at $N=24$)".

NORM-BASED.

**Verdict: Correct with minor fixes.**

# 05-referee-s47701

## Referee report on S47701 (peak bound with expected radicals, Friedrichs floor)

Referee: fresh-context agent, 2026-12-09. No shell, hand arithmetic only. Read: the card S47701 (Statement, Description); `README.md#04-proof-peak-star`; Lemmas A-C and Theorem R\* in `README.md#02-proof-theorem-r-star`; `referees.md#03-referee-s47700`; `attacks/auto-S46463-intermediate-states/README.md` sections 02 (S47580) and 03 (S47581) and its `referees.md`; the Statements of S2303, S35820, S36660, S36750, S47700, and S46460, S46461 (via `dossier-S46463.md`). I could not open the card files of S47580 and S47581 (no directory listing, and the `INDEX.md` of this worktree stops at S47140). I took their Statements from the Theorems in the README, which their referee confirmed match the cards.

**Verdict: Correct.** The proof establishes the Statement; it even gives the strict inequality in (a). The remarks below are optional and none touches the Statement. NORM-BASED (through [[S2303]](2)).

### Checks

1. **Steps 1-2 of S47580 against Step 3\*.**
   - Steps 1-2 are unchanged. They give $t=5$, $\ell=n+\lfloor\log_2p\rfloor-5\le n-5$, and $G=d+\ell-n$. On $\mathbb F_2^\ell$ the identity is $\gamma\mathbf 1+\hat h=\sum_jc_j\hat g'_j$, with $\sum_u|\hat h(u)|^2=2^\ell\|h\|^2\le2^{\ell+1-t}|\gamma|^2$.
   - Each nonzero $\hat g'_j$ is a stabilizer function on a flat $P_j$ ([[S35820]](c)). Its invariance space has dimension at most $\ell-G$, so $\dim R_j\le\ell-G+1$ ([[S35820]](b)). This is what Step 3\* assumes.
   - $x=G-4$: when $G\ge5$, $x\ge1$. Since $d\le n$ ($N\ge1$, so some flat of dimension at least $d$ exists in $\mathbb F_2^n$), $G\le\ell$ and $x\le\ell-4$, so $V_X$ exists.
   - $w-x-\dim R_j\ge\ell-(G-4)-(\ell-G+1)=3$. Lemma A is monotone in $d$, so the upper bound on $\dim R_j$ is enough.
2. **Lemma C with $V_W=\mathbb F_2^\ell$ and $V_P=V_{P_j}$.**
   - $\beta_j$ is the symmetric bilinear form of $\hat g'_j$ on $V_{P_j}\le\mathbb F_2^\ell$ ([[S35820]] setting), with radical $R_j$. These are Lemma C's hypotheses.
   - Lemma C is applied to all $j$ with one random $V_X$. Only linearity of expectation is used, so no independence is needed.
   - $\rho_j$ depends only on $V_X$. Since $w_0$ is independent of $V_X$, the marginal law of $V_X$ is still uniform. Given $V_X$, each $y$ lies in $X$ with probability $2^{x-\ell}$.
   - I re-checked the proofs of Lemmas A-C (as in `referees.md#03-referee-s47700`): the Gaussian-binomial count, the isotropic count with the conditional uniformity of $M/L$, $\mathbb E[4^t]\le3.625$, the series $1,2,2,1,\frac14,\frac1{32},2^{-9},\ldots$ with sum below $6.29$, and $\frac12(3.625+67.1)<36$.
3. **The two Markov steps.**
   - $\Pr[\sum_j2^{\rho_j}>144N]\le36N/(144N)=\frac14$.
   - $\mathbb E\|e\|_X^2\le2^{x-\ell}2^{\ell+1-t}|\gamma|^2=2^{x-4}|\gamma|^2$, so $\Pr[\|e\|_X^2>2^{x-2}|\gamma|^2]\le\frac14$.
   - By a union bound both hold with probability at least $\frac12$, so a good $X$ exists. Correct.
4. **The restricted piece.**
   - $P_j\cap X$ is a coset of $V_{P_j}\cap V_X$. The form of a restriction is the restricted form, whatever the base point, so the radical has dimension exactly $\rho_j$.
   - Under an affine identification $X\cong\mathbb F_2^x$, [[S35820]](c) gives a transform supported on a flat of codimension $\rho_j$.
   - The flat's indicator is $2^{-c}$ times a sum of $2^c$ characters $(-1)^{u\cdot z}=i^{2u\cdot z}$. Each character times the extended phase is a $\mathbb Z_4$-quadratic phase $i^{m\cdot z+2q(z)}$, which is the class of [[S2303]](2). So the transform has at most $2^{\rho_j}$ terms.
   - Pieces with $P_j\cap X=\emptyset$ contribute nothing. $F(0)\ne0$ forces $1\le s\le144N$.
5. **[[S2303]](2) and the arithmetic.**
   - $|\hat e(0)|\le2^{x/2}\|e\|_X\le2^{x-1}|\gamma|$, so $|F(0)|\ge2^{x-1}|\gamma|$.
   - $\mathbb E|F|^2\le2^{1-x}(2^{2x}+2^{2x-2})|\gamma|^2=\frac52\,2^x|\gamma|^2$.
   - $2^{2x-2}\le3\cdot2^x\mathcal B(s)$ gives $2^x\le12\,\mathcal B(144N)$, since $\mathcal B(k)=2^{12\sqrt{k\log_2(2k)}}$ is increasing.
   - $12\sqrt{144N\log_2(288N)}=144\sqrt{N\log_2(288N)}$, and $4+\log_212=7.585<7.6$. So $G\le\Lambda_P(N)-0.415$.
   - Case $G\le4$: $G<8\le\Lambda_P(N)$.
   - End: $\lfloor\log_2p\rfloor=G+5-d<\Lambda_P(N)+5-d$, so $\log_2p<\Lambda_P(N)+6-d$.
   - Case $\ell\le0$: $\log_2p<6-n\le6-d<\Lambda_P(N)+6-d$.
   - All correct.
6. **Part (b).** In S47581, $\Lambda$ enters only in Step 1, through S47580 with $N=k\ge1$ and $d=m$. Step 2 (mutually unbiased bases, $\|u\|^2\ge(1-2\epsilon_0)\sum\|u_\sigma\|^2$, Cauchy-Schwarz) and Step 3 (the floor through the definition in [[S46461]]) do not involve $\Lambda$. Replacing S47580 by (a) gives $\theta_P$ exactly as stated. Correct.
7. **Size paragraph.**
   - For $r\le n/30$: $|K_r|=2\binom n{\le r}\le2^{h(1/30)n+1}$ and $\epsilon_0=|K_r|2^{-n/2}\to0$.
   - For $1\le k\le n^2$ and $n\ge288$: $288k\le n^3$, so $\log_2(288k)\le3\log_2n$.
   - $k=o(n^2/\log n)$ gives $k\log_2n=o(n^2)$, hence $\Lambda_P(k)=o(n)$.
   - For $k\le cn^2/\log_2n$: $\Lambda_P(k)\le8+144\sqrt{3c}\,n$. Then $\log_2\theta_P\le-(\beta-h(1/30)-144\sqrt{3c})n+O(1)$, which is $-\Omega(n)$ when $144\sqrt{3c}<\beta-h(1/30)$.
   - The admissible $c$ is tiny ($c<(0.79/144)^2/3\approx10^{-5}$), but the claim is right and covers $k=\Theta(n^2/\log n)$.
   - Example: a product state has $\ell_\sigma=n-a_\sigma$, so $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$ has $\beta=2/3$.
   - Correct.
8. **Statement against proof, and prior cards.**
   - (a) is proved with $<$, so the Statement's $\le$ holds. (b) is proved as stated.
   - `uses` covers what is used. [[S36660]] enters as the source of the R1(ii) count re-derived in Lemma B. Lemmas A-C are reached through the second `proofs` pointer. That pointer is legitimate, although its card S47700 is deprecated, because the Lemmas were refereed in `referees.md#03-referee-s47700`.
   - Prior cards: [[S36750]] and [[S36900]] (Lemma Q with $\Lambda^\#$), [[S36820]] and [[S39402]] are exact-cancellation forms or support forms on a face or on all of $C$. None bounds $\max|g|^2/\|g\|^2$ for an approximate identity. [[S39402]] and [[S47580]] carry $\Lambda=N^{1/2+o(1)}$. [[S47340]]'s peak route pays $\sum_j2^{\mathrm{codim}}$, which is exponential for intermediate states.
   - None of them implies S47701 as a black box. An approximate (peak) identity cannot be fed into an exact-cancellation theorem.
   - I scanned the `INDEX.md` rows S36470-S37140 and S39400-S39602 without grep. Cards S47141-S47699 are not in this worktree's `INDEX.md`, and I saw only the S46463 rounds among them (S47340-S47580). No card with a peak form of order $\sqrt{N\log N}$ turned up.

### Fixes

None required. Optional:
- **R1 (Size paragraph, wording).** "$\theta_P=2^{-(\beta-h(1/30))n+o(n)}$" is an upper bound. Write "$\theta_P\le$". The same applies to the card Description.
- **R2 (non-integer $d$).** If $d$ is not an integer, $x=G-4$ need not be one. Replace $d$ by $\lceil d\rceil$ at the start, which only strengthens the bound. This is inherited from S47580 (its referee made the same remark).
- **R3 (small $N$).** $\Lambda_P(N)$ is larger than the old $\Lambda(N)$ for small $N$: $\Lambda_P(1)\approx420$ against $\Lambda(1)\approx107$, and the crossover is around $N\approx2^{15}$ by a rough estimate. Both bounds hold, so the Description could say "with $\min(\Lambda,\Lambda_P)$". This matters only for constants, not for the asymptotic Size claims.
- **R4 (constant, optional).** Using the missed-radical event of [[S36750]] (subflat of dimension $G-O(1)-\lceil\log_2N\rceil$) with the error term would likely give a smaller constant than 144. This needs no change.

NORM-BASED.

**Verdict: Correct.**
