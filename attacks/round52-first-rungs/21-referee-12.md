# Referee line 21: review of line 12 (superadditivity), cards S33090–S33098

Status: DONE. S33090–S33094 Correct (text fixes only); S33095 and S33098(i) Wrong as stated (dependent $X$-parts; counterexamples), Correct with an independence fix; S33096/S33097 inherit the defect. Fix cards S33190–S33193.

Referee: line 21 of round 52 (did not write `12-superadditivity.md`). Fix-card ids S33190–S33209 in `cards-21/`.

## 0 Inputs read

- Briefs `00-brief.md`, `00-brief-wave2.md`; the object `12-superadditivity.md` (all) and its nine cards `cards-12/S33090`–`S33098`.
- Background: `cards-03/` S32860, S32873, S32874, S32875; `07-referee-03.md` (F6.1 and the small-cell table, by Grep); `03-d2-slope.md` Section 1.7 line on the small-cell check (by Grep).
- Ledger: [[S0030]], [[S0311]], [[S0314]], [[S0316]], [[S0320]], [[S0328]], [[S0350]], [[S0363]] and [[S0364]] (Statements), [[S0370]], [[S0371]], [[S0373]]; `ledger/TEMPLATE.md`. [[S0318]], [[S0321]] by Grep ($\gamma(3,3)=3$).
- Greps of `ledger/cards/` for `n-3`, `n+3`, `(n-3)`, `(n+3)`, `{n-3}`, `{n+3}`, `-3}_2`, `+3}_2`, `row step`, `step of length`, `three restrictions`, `round 21`, `round21`; of the whole repository for `D^{n-3}`, `D^{n+3}`, `\chi_{n-3}`. Results in Section 3.

Everything below was re-derived from the definitions; no step was taken from the author's prose without rechecking. Conventions as in `12`: $\delta_n=\sum_{|x|=2}|x\rangle$, $\chi_n=\chi(D^n_2)$, $\chi_0=\chi_1=0$, $E_m$ the even-weight subspace, $O_m$ the odd-weight strings.

## 1 S33093: row step of length three (priority 1)

**Step 1 (directions are $X$-parts of Lagrangian elements).** Checked. On $p+V$ with affine coordinates $y$ and phase $i^{q(y)}$, $q=\ell\cdot y+2\sum_{j<k}b_{jk}y_jy_k$: with $(y\oplus w)_k=y_k+w_k-2y_kw_k$, the linear part changes by $\ell\cdot w-2\sum_k\ell_ky_kw_k$, and since $2z\bmod4$ depends on $z\bmod2$ the quadratic part changes by $2\sum b_{jk}(y_jw_k+w_jy_k+w_jw_k)$. So $q(y\oplus w)-q(y)=c_w+2\lambda_w(y)$, $\lambda_w$ affine; then $s(x+u)=\theta(-1)^{b\cdot x}s(x)$ on all of $\mathbb F_2^n$ (both sides vanish off $p+V$ because $u\in V$), and $(X^uZ^bs)(x)=(-1)^{b\cdot(x+u)}s(x+u)=(-1)^{b\cdot u}\theta\,s(x)$. The Hermitian normalisation $\sigma_{(u,b)}=i^{u\cdot b}X^uZ^b$ has $s$ as an eigenvector, eigenvalue $\pm1$. Standard (the $X$-parts of the stabilizer group of $s$ are exactly $V_s$).

**Step 2 (the projection and three restrictions).** Checked, and this is the point the brief asks about.
- *The killed term disappears.* With $\sigma s=\lambda s$, $\lambda=\pm1$, and $\epsilon=-\lambda$, $\Pi_{\epsilon\sigma}s=\frac12(1+\epsilon\lambda)s=0$. The restriction $R$ is applied after the projection, so $R\Pi_{\epsilon\sigma}s=R(0)=0$. Nothing else is needed; the linear map $R\Pi_{\epsilon\sigma}$ is applied to the identity $\delta_n=\sum_tc_tt$.
- *No junk.* $R\Pi_{\epsilon\sigma}\delta_n=\frac12R\delta_n+\frac\epsilon2R\sigma\delta_n$. $R\delta_n=\delta_{n-3}$ on the other $n-3$ qubits. For $x$ with $x_{p_1}=x_{p_2}=x_{p_3}=0$, $(\sigma\delta_n)(x)=i^{u\cdot b}(-1)^{b\cdot(x+u)}\delta_n(x+u)$ and $x+u$ has ones at $p_1,p_2,p_3$, weight $\ge3$, so $\delta_n(x+u)=0$ for every such $x$: $R\sigma\delta_n=0$ identically. Image exactly $\frac12\delta_{n-3}$.
- Each $R\Pi_{\epsilon\tau}t$ is a stabilizer state or $0$ ((P1), (P2); [[S0373]] item 1 for the restriction). So $\frac12\delta_{n-3}$ lies in the span of at most $|T|-1$ stabilizer states: $\chi_{n-3}\le|T|-1$. For $n=3,4$ the target $\delta_0=\delta_1=0$ and the bound is trivial. No optimality of $T$ is used.

Hand check at $n=5$ (the unique optimal decomposition $\delta_5=\frac12(s-t)$, $s=\mathbf 1_{E_5}$, $t=(-1)^{e_2(x)}\mathbf 1_{E_5}$, $e_2(x)=\binom{|x|}2\bmod2$). Take $u=11110\in E_5$, $b=0$, $\sigma=X^u$, $\lambda=+1$, $\epsilon=-1$, $P=\{1,2,3\}$. On the slice $x=(0,0,0,a,a')$ only $a=a'$ survives in $t$; $t(00000)=1$, $t(00011)=-1$; $x+u$ has weight $4$ for both, so $(X^ut)(x)=+1$ at both. Hence $R\Pi_{-X^u}t=\frac12(t-X^ut)|_{\rm slice}=-|11\rangle$, and the image of $\delta_5$ is $-\frac12\cdot(-|11\rangle)=\frac12|11\rangle=\frac12\delta_2$. Correct, and $\chi_5=2=\chi_2+1$ is tight.

**Step 3 (no direction of weight $\ge3$).** Checked. If $\dim V\ge3$, take three rows of a reduced echelon basis with pivots $p_1,p_2,p_3$; each has a $1$ at its own pivot and $0$ at the other two, so their sum has ones at $p_1,p_2,p_3$: weight $\ge3$. So $\dim V_s\le2$, $|\operatorname{supp}s|\le4$. Every $x\in\Lambda_2$ has $\delta_n(x)=1\ne0$, so it lies in the support of some term: $4|T|\ge\binom n2$. (The value $4$ is attained, e.g. $V=\langle e_1+e_2,e_3+e_4\rangle$, $p=e_1+e_3$, four edges; so the count cannot be improved termwise.)

**Step 4 (comparison).** Checked. For $n\ge5$ and optimal $T$ in the second case: $|T|\ge\lceil n(n-1)/8\rceil\ge n(n-1)/8>(n-2)^2/8\ge\chi_{n-3}$, using $(n-2)^2<n(n-1)\iff3n>4$ and [[S33092]] at $n-3\ge2$. Two integers with $|T|>\chi_{n-3}$ give $|T|\ge\chi_{n-3}+1$. For $n=3,4$: $\chi_3=\chi_4=2>0=\chi_{n-3}$.

**Small $n$ against the table.** $n=3,4$: $2\ge1$. $n=5$: $2\ge\chi_2+1=2$ (tight). $n=6$: $3\ge\chi_3+1=3$ (tight). $n=7,8$: $\ge3$ (known $\ge5$). $n=9$: $\chi_9\ge\chi_6+1=4$ (known $\ge5$). $n=10$: $\chi_{10}\ge\chi_7+1$, the new content. Against the upper bounds $\chi_9\le8$ ([[S0370]]), $\chi_{10}\le9$ ([[S0760]]) and $\chi_7\le6$: consistent.

**Verdict S33093: Correct.** The statement, both cases and the corollary hold as stated, for every $n\ge3$. Only a text fix (novelty, Section 3).

## 2 S33092: the cap

Recurrence. $\delta_{m+4}=\delta_4\otimes e_0+W_4\otimes W_m+e_0\otimes\delta_m$ (edges inside the $4$-block, across, inside the $m$-block), subadditivity of $\chi$, $\chi(\alpha\otimes\beta)\le\chi(\alpha)\chi(\beta)$, $\chi_4=2$, $\chi(W_4)=2$, $\chi(W_m)=\lceil m/2\rceil$ ([[S0030]]): $\chi_{m+4}\le\chi_m+2+2\lceil m/2\rceil$ for $m\ge1$. Checked.

Induction. Even $m$, $\chi_m\le m^2/8$: $\chi_{m+4}\le m^2/8+2+m=(m+4)^2/8$. Odd $m$, $\chi_m\le(m+1)^2/8$: $\chi_{m+4}\le(m+1)^2/8+m+3=(m+5)^2/8$, since $(m+5)^2/8-(m+1)^2/8=m+3$. Bases: $\chi_4=2=16/8$, $\chi_6=3\le4.5$ (even chain $4,8,\dots$ and $6,10,\dots$); $\chi_3=2=16/8$, $\chi_5=2\le4.5$ (odd chains). Even $n$: $n^2/8\le(n+1)^2/8$, and $\chi_2=1\le9/8$. All checked.

Citation precision (no effect on truth). (i) $\chi_3=2$ is not a cell of [[S0371]] as stated ($1\le k\le n/2$ excludes $(3,2)$); it is $\chi(D^3_1)=\lceil3/2\rceil$ of that card transported by $X^{\otimes3}$. (ii) [[S0320]] states the edge split only for equal halves; the $(4,m)$ split used here is the same one-line argument, not that card's Statement. Both are Description-level.

The bound is tight at $n=3,4$ and is used in S33093 only at $n-3\ge2$, where it is valid.

**Verdict S33092: Correct.**

## 3 Novelty of S33093 against the ledger

Grep of `ledger/cards/` for `n-3` and `n+3` (and the variants listed in Section 0): every hit is unrelated to a row step of $\chi(D^n_2)$. They are exponents $3^{(n-3)/4}$ ([[S0331]], [[S0362]]), $2^{n-3}$ ([[S1345]], [[S4477]]), $\binom{n+3}3$ ([[S4503]]), $\mathbb F_2^{n-3}$ ([[S4480]]), $\lfloor(n-3)/4\rfloor$ ([[S4488]], [[S4496]]), codimension-3 flats ([[S3321]], [[S3334]], [[S3672]]), and a $\log$ denominator in [[S3421]]. No card states $\chi(D^n_2)\ge\chi(D^{n-3}_2)+1$ or $\chi(D^{n+3}_2)\ge\chi(D^n_2)+1$ in any notation, and no ledger card cites round 21 for it (the only "round 21" hit, [[S0065]], is about single-flat clusters). In the whole repository the forms `D^{n-3}` / `D^{n+3}` occur only in `12-superadditivity.md` and the card S33093. The nearest ledger statements are row steps for $\gamma$ ([[S0363]], [[S0364]], [[S0366]]) and the single-qubit monotonicity [[S0314]], none of which gives a strict increase of $\chi(D^n_2)$ over a gap of three.

**Conclusion.** S33093 is new to the ledger. It is not new to the project: per the brief, round 21 (September 2026, files not in this repository) recorded the same recursion $\chi(D^{n+3}_2)\ge\chi(D^n_2)+1$. I could not compare proofs, since those files are absent.

Text fixes (Description and History only, Statement unchanged): in S33093 replace any claim of novelty by "new to the ledger; the same recursion was recorded in round 21 (September 2026, files not in this repository), so it is a re-derivation with a complete proof here"; the hand-back line of `12` "PROVED (S33093, new, unconditional)" should read "new to the ledger". S33094 inherits the same attribution remark for its corollaries (a) and (b), which follow from the recursion alone.

## 4 S33090 and S33091

### 4.1 S33090 (Sylvester bound across a cut)

Re-proof. Drop zero-coefficient terms (the left side only decreases). For a term $s$ the columns $s(\cdot,y)$ are restrictions to $x_B=y$, so stabilizer states or $0$; choose $m_s=\mathrm{SR}(s)$ of them, $U_s=[u_{s,1},\dots,u_{s,m_s}]$, a basis of $\mathrm{Col}(M_s)$. Every column is in their span, so $M_s=U_sW_s^T$ for a unique $W_s$; $U_s$ has full column rank, so $\mathrm{Col}(M_s^T)=\mathrm{Col}(W_s)$, a space spanned by the rows $s(x,\cdot)$, again stabilizer states or $0$. With $X=[c_sU_s]_s$ and $Y=[W_s^T]_s$ stacked, $M_\psi=\sum_sc_sM_s=XY$, inner dimension $R=\sum_sm_s$. Sylvester: $\operatorname{rank}XY\ge\operatorname{rank}X+\operatorname{rank}Y-R$. $\operatorname{rank}X=\dim\sum_s\mathrm{Col}(M_s)=:p$ (all $c_s\ne0$), and this space contains $\mathrm{Col}(M_\psi)$ and is spanned by stabilizer states, so it has a basis of $p$ stabilizer states and $\chi(\mathrm{Col}_A\psi)\le p$; likewise $\chi(\mathrm{Col}_B\psi)\le q=\operatorname{rank}Y$. Correct.

Sharpness: at $\psi=s$, $T=\{s\}$, $\mathrm{SR}(s)=2^e$: $\chi(\mathrm{Col}_As)=2^e$ (a $2^e$-dimensional space needs $2^e$ spanning vectors and its columns provide them), so both sides are $2^e$. The $\alpha\otimes\beta$ corollary: $\mathrm{SR}(\psi)=1$, $\chi(\mathrm{Col}_A)=\chi(\alpha)$, $\chi(\mathrm{Col}_B)=\chi(\beta)$. Correct.

**Verdict S33090: Correct.** (Elementary; I know no ledger card with it. Not checked against the literature.)

### 4.2 S33091 (second layer across a cut; cross-CZ form)

(a) $M_{\delta_{a+b}}=\delta_ae_0^T+W_aW_b^T+e_0\delta_b^T$; for $a,b\ge2$ the left vectors $\delta_a,W_a,e_0$ have disjoint nonempty supports (weights $2,1,0$), likewise the right ones, so rank $3$ and $\mathrm{Col}_A=\langle\delta_a,W_a,e_0\rangle$. Claim $\chi(\mathrm{Col}_A)\ge\chi_a+1$: a spanning set $S$ with $|S|\le\chi_a$ contains $\delta_a$ in its span, so $|S|=\chi_a$; if $S$ were dependent a proper subset would span the same space; so $\delta_a=\sum_{s\in S}c_ss$ with all $c_s\ne0$ is an optimal decomposition. [[S0316]] ($0<2<a$, $a\ge3$) puts every term on even weight, so $W_a\notin\operatorname{span}S$; at $a=2$, $S=\{c|11\rangle\}$. Theorem 1 gives $(\chi_a+1)+(\chi_b+1)-3$. Correct.

(b) $\Pi^A_+$ keeps $\delta_a\otimes e_0$ and $e_0\otimes\delta_b$ ($Z^A=+1$) and kills $W_a\otimes W_b$ ($Z^A=-1$); $D_K$ is trivial when $x_A=0$ or $x_B=0$. So the images form a decomposition of $\delta_a\oplus\delta_b$, rank $2$, $\mathrm{Col}_A\ni\delta_a$, $\mathrm{Col}_B\ni\delta_b$: $\sum\mathrm{SR}\ge\chi_a+\chi_b-2$. Equality at $(3,3)$, $K=0$: the two product terms $\mathbf 1_{E_3}\otimes\mathbf 1_{E_3}$ and $(-1)^Q\mathbf 1_{E_3}\otimes(-1)^Q\mathbf 1_{E_3}$ of [[S32875]] are fixed by $\Pi^A_+$; the three terms of an optimal decomposition of $W_3\otimes W_3$ ($\gamma(3,3)=3$, [[S0321]]) live on (odd, odd) by [[S0316]] and are killed. The sum is $2=2+2-2$, and the decomposition of $\delta_6$ has $5$ terms as claimed. Correct.

(c) Subtracting $|T|$: correct (killed terms contribute $-1$ to the second sum, consistent with $\mathrm{SR}(0)=0$).

Remark 2 (frame-$K$ Schmidt rank $2^{\operatorname{rank}(B_s+K)}$ on $E_a\times E_b$ for full-support terms): checked; the character matrix of a bilinear form of rank $r$ is, after a change of basis, $r$ Hadamard factors tensored with all-ones blocks, and the product phases $i^{q_A}i^{q_B}$ do not change the rank; $x_A^T\mathbf 1y^Tx_B=|x_A|(y\cdot x_B)=0$ on $E_a$.

Text fix (Description of S33091, not its Statement): "$S_n$-symmetric terms are products in every frame" is wrong in letter. A symmetric full-support term has $B_s\in\{0,J\}$, which vanishes on $E_a\times E_b$, so it is a product in the frame $K=0$ across every split; in a frame $K$ its Schmidt rank is $2^{\operatorname{rank}K|_{E_a\times E_b}}$, not $1$. Replace by "products in the frame $K=0$, across every split".

**Verdict S33091: Correct** (with the Description wording fix above).

## 5 S33094: consequences

(a) $\chi_{a+b}\ge\chi_a+\lfloor b/3\rfloor$. With $k=\lfloor b/3\rfloor$, S33093 is applied at $n=a+b-3j$, $0\le j<k$, each $\ge a+3\ge3$, giving $\chi_{a+b}\ge\chi_{a+b-3k}+k$; then $a+b-3k\ge a$ and [[S0314]] (for $n\ge3$; trivial below, $\delta_0=\delta_1=0$). Correct for all $a,b\ge0$.

(b) $\lfloor b/3\rfloor\ge\chi_b-1$ for $b=1,\dots,6$: $0\ge-1$, $0\ge0$, $1\ge1$, $1\ge1$, $1\ge1$, $2\ge2$, from $\chi_1,\dots,\chi_6=0,1,2,2,2,3$ ([[S0371]]; $\chi_3$ via $D^3_1$, Section 2). Correct; tight at $(3,3)$ since $\chi_6=3=2+2-1$. The restriction $a\ge1$ is not needed.

(c) $\chi_{10}\ge\chi_7+1$ is S33093 at $n=10$. The cell $(3,7)$ of the small-cell check asks $\chi_{10}\ge\chi_3+\chi_7-1=\chi_7+1$, which by `07` F6.1 was open only when $\chi_7=6$; it is now closed in every case, and without [[S0328]]. Every cell with $\min(a,b)\le6$ holds by (b) and symmetry, so every cell with $a+b\le13$. The first cell of the conjecture's own range $a,b\ge7$ is $(7,7)$. Arithmetic of the comparison: $(7,7)$ asks $\chi_{14}\ge2\chi_7-1$, which is $\ge9$ only under $\chi_7\ge5$ ([[S0328]]; status `proved`, referee verdict "Not established", see `07` F5.3), while [[S32860]] gives $\chi_{14}\ge8$ and S33093 gives $\chi_{14}\ge\chi_{11}+1\ge\chi_8+2\ge7$ (the last step again uses [[S0328]] through $\chi_8\ge5$). The card's wording "at least $9$ if $\chi(D^7_2)\ge5$" is correctly conditional.

(d) $\chi_{m+3k}\ge\chi_m+k\ge\frac{m+3k}2+t-\frac k2$. Correct; it shows the step never moves the slope.

**Verdict S33094: Correct.** Text remark: the card's `uses` should list [[S0328]] only if the conditional "$\ge9$" sentence is kept as a claim; as written it is a conditional and the Statement does not depend on S0328. Novelty attribution as in Section 3.

## 6 S33095, S33096, S33097, S33098

### 6.1 S33095 (code steps): the failing step

The proof expands $\prod_i\frac12(1+\epsilon_i\sigma_i)=2^{-k}\sum_S(\prod_{i\in S}\epsilon_i)\sigma_S$ and says every $S\ne\emptyset$ summand vanishes on $\delta_n$ over the slice because $u_S=\sum_{i\in S}u_i$ "has at least three ones in $P$". The hypothesis gives this only for **nonzero** $u_S$. Neither the definition of an $(m,k)$-configuration in `12` Section 1.6 nor the Statement of S33095 requires $u_1,\dots,u_k$ to be linearly independent. If $u_S=0$ for some $S\ne\emptyset$, then $\sigma_S$ is a phase times $Z^{b_S}$, which is diagonal and does not vanish on the slice: the image gets the junk term $\pm2^{-k}(\text{phase})(-1)^{b_S\cdot x}\delta_{n-m}$, and it can be $0$.

**Counterexample to S33095 as stated (PROVED).** $n=5$, $T=\{s,t\}$ with $s=\mathbf 1_{E_5}$, $t=(-1)^{e_2(x)}\mathbf 1_{E_5}$, $\delta_5=\frac12(s-t)$. Let $u=11110$, $P=\{1,2,3\}$, $m=3$, $k=2$, $s_1=s$, $s_2=t$, $\sigma_1=X^u$, $\sigma_2=X^uZ^u=Y\otimes Y\otimes Y\otimes Y\otimes I$.
- $\sigma_1s=s$: flipping four bits preserves parity.
- $\sigma_2t=t$: over $\mathbb F_2$, $e_2(x+u)=e_2(x)+e_2(u)+(\sum x_i)(\sum u_j)+u\cdot x=e_2(x)+u\cdot x$ on $E_5$ ($e_2(u)=\binom42\equiv0$). So $t(x+u)=(-1)^{u\cdot x}t(x)$ and $(X^uZ^ut)(x)=(-1)^{u\cdot(x+u)}t(x+u)=(-1)^{|u|}t(x)=t(x)$.
- Hermitian and commuting: $(XZ)^{\otimes4}=(-i)^4Y^{\otimes4}$; $X^u$ and $X^uZ^u$ commute since $u\cdot u=4\equiv0$.
- $\operatorname{span}\{u_1,u_2\}=\{0,u\}$ and $u$ has three ones in $P$.

All hypotheses of S33095 hold, and it would give $|T|\ge\chi_2+2=3$; but $|T|=2$. Direct check: $\Phi=R_P\Pi_{-\sigma_1}\Pi_{-\sigma_2}$ kills both terms, and indeed $\Phi\delta_5=\frac14R_P(1-\sigma_1-\sigma_2+Z^u)\delta_5=\frac14(\delta_2-\delta_2)=0$, since on the slice only $00011$ survives and $Z^u$ gives it the sign $(-1)^{x_4}=-1$.

**Fix.** Require $u_1,\dots,u_k$ linearly independent; equivalently, for every nonempty $S\subseteq[k]$, $u_S$ has at least three ones in $P$ (then also the restrictions $u_i|_P$ are independent and span a binary $[m,k,\ge3]$ code). With this the proof of `12` is complete as written: every $S\ne\emptyset$ has $u_S\ne0$ with $\ge3$ ones in $P$, so $(\sigma_S\delta_n)(x)\propto\delta_n(x+u_S)=0$ on $x_P=0$; $\Phi s_i=0$ because the factors commute and $\Pi_{\epsilon_i\sigma_i}s_i=0$; $\Phi\delta_n=2^{-k}\delta_{n-m}$; and $\chi_{n-m}\le|T|-k$. The Hamming-bound remarks ($k\le m-\lceil\log_2(m+1)\rceil$, $(6,3)$, $(7,4)$) already presuppose independence and are correct under the fix. Dependent data give only the bound with $k$ replaced by $\dim\operatorname{span}\{u_i\}$ (take an independent subfamily). The case $k=1$ (S33093) is unaffected: $|u|\ge3$ forces $u\ne0$.

**Verdict S33095: Wrong as stated (counterexample above); Correct with the fix.** Fix card S33190 (supersedes S33095).

### 6.2 S33096 and S33097

S33096 copies the defective condition ("every nonzero $u\in\operatorname{span}\{u_1,\dots,u_4\}$ has $\ge3$ ones in $P$"). As stated it admits $u_1=\dots=u_4=u$: four distinct terms of an optimal decomposition sharing one direction $u$ with $|u\cap P|\ge3$ and Lagrangian elements $(u,b_i)$ with $u\cdot(b_i+b_j)=0$. That is a much weaker statement (the Description itself remarks that the $X$-part condition alone "looks easy"), and by 6.1 it does not give $\chi_n\ge\chi_{n-7}+4$.

S33097 proves "S33096 $\Rightarrow$ S32867" by applying S33095 to the configuration of S33096. With dependent $u_i$ that step fails (6.1), so the implication from S33096 as stated is not proved; the general clause "configurations in the sense of [[S33095]]" has the same gap. Whether S33096 as stated implies S32867 at all is unknown, and if S33096 as stated is true (plausible), the card would assert a conditional proof of R2 from a hypothesis that carries no kill certificate.

Under the fix (independent $u_i$), the reduction is correct: S33190 gives $\chi_n\ge\chi_{n-m}+k$ for $n\ge n_0$; iterating $j=\lfloor(n-n_0)/m\rfloor+1$ times lands in $[n_0-m,n_0)$, so $\chi_n\ge k\lfloor(n-n_0)/m\rfloor$ and $\liminf\chi_n/n\ge k/m$; $\frac47>\frac12$ gives [[S32867]], hence [[S32866]]. The $(6,3)$ remark is correct ($\chi_n-\frac n2\ge\chi_{n-6}-\frac{n-6}2$).

### 6.3 S33098 (code steps at $W_a\otimes W_b$)

(i) has the same defect (distance $2$, "every nonzero vector of the span"). **Counterexample (PROVED).** $a=1$, $b=3$, $\psi_{1,3}=|1\rangle\otimes W_3$, $T=\{|1\rangle\otimes\mathbf 1_{O_3},\ |1\rangle\otimes v\}$ with $v=(-1)^{\binom{|x|}2}\mathbf 1_{O_3}$ (values $+1$ on weight $1$, $-1$ on $111$), so $\psi_{1,3}=\frac12(s+t)$. Let $u=110$ on $R$, $P=\{1,2\}\subseteq R$, $\sigma_1=I\otimes X^{110}$, $\sigma_2=I\otimes X^{110}Z^{001}=I\otimes X\otimes X\otimes Z$. Then $\sigma_1s=s$; $\sigma_2t=t$ (check at the four odd points: $100\mapsto010$, $010\mapsto100$, $001\mapsto111$ with the sign $(-1)^{x_3}$, $111\mapsto001$ with sign $-1$; all match $v$); $\sigma_1,\sigma_2$ are Hermitian and commute ($110\cdot001=0$); $\operatorname{span}\{u_1,u_2\}=\{0,110\}$ and $110$ has two ones in $P$. (i) would give $|T|\ge\gamma(1,1)+2=3$, but $|T|=2$. Directly: $\sigma_1\sigma_2=Z^{001}$ acts as $-1$ on the slice point $(1;001)$, so $\Phi\psi_{1,3}=\frac14(R_P\psi-R_P\psi)=0$.

With independent $u_i$ the proof of (i) is complete: for $S\ne\emptyset$, $x_P=0$ and $x+u_S$ has $\ge2$ ones in $P\subseteq R$, so $R$-weight $\ge2$ and $\psi_{a,b}(x+u_S)=0$; $R_P\psi_{a,b}=\psi_{a,b-m}$ ($=0$ at $b=m$); image $2^{-k}\psi_{a,b-m}$. The case $(2,1)$ agrees with [[S0363]]/[[S0364]] (a term with $|u_R|\ge2$ exists in every optimal decomposition, and restricting two of its $R$-coordinates leaves $\psi_{a,b-2}$).

(ii) as stated quantifies over the defective data, so it is a stronger claim than what the argument gives; the argument (if, for all large $b$, some optimal decomposition had such data, then (i) gives $\gamma(3,b)\ge\gamma(3,b-m)+m-1$, so $\lambda(3)\ge\frac{m-1}m>\frac56$, contradicting [[S0350]]) needs (i), which fails for dependent data. With independence ($k=m-1$ independent $u_i|_P$ of distance $2$ span the even-weight code of $P$) the argument is correct for every $m\ge7$, and "for infinitely many $b$" is exactly the negation used. So (ii) as stated is unproved (not shown false).

**Verdict S33098: (i) Wrong as stated (counterexample); (ii) Unproved as stated; both Correct with the independence fix.** Fix card S33193 (supersedes S33098).

### 6.4 Verdicts on S33096 and S33097

**Verdicts.** S33096: defective statement (weaker than intended; not a configuration in the sense of a working code step). Superseded by S33191. S33097: **Wrong** (failing step: S33095 does not apply to dependent configurations); **Correct with the fix**, card S33192 (assumes S33191, concludes S32867).

## 7 Fix cards and text fixes

Fix cards in `cards-21/` (ids S33190–S33193; S33194–S33209 unused):
- S33190 (lemma, proved): code steps with independent $X$-parts; supersedes S33095 (propose status refuted, `superseded_by: S33190`).
- S33191 (conjecture, stated): Hamming configurations with independent $X$-parts; supersedes S33096.
- S33192 (reduction, proved; assumes S33191, concludes S32867): supersedes S33097.
- S33193 (proposition, proved): $W$-product code steps with independent $X$-parts; supersedes S33098 (propose status refuted).

Text fixes, no new card needed: S33093 and S33094 Description, novelty "new to the ledger; same recursion in round 21, files not in this repository" (Section 3). S33091 Description, "products in every frame" becomes "products in the frame $K=0$, across every split" (Section 4.2). S33092 Description, $\chi(D^3_2)=2$ via $D^3_1$ and $X^{\otimes3}$; the $(4,m)$ edge split is the argument of [[S0320]], not its Statement (Section 2). In `12`, the definition of an $(m,k)$-configuration (Section 1.6) needs "$u_1,\dots,u_k$ linearly independent", and the hand-back line on S33093 should say "new to the ledger".

Cards that may move to `refereed` on this report (statements as written hold): S33090, S33091, S33092, S33093, S33094.

## Hand-back

- S33093 (row step $\chi_n\ge\chi_{n-3}+1$, $n\ge3$): **Correct.** Projection kills $s$ exactly ($\epsilon=-\lambda$), and on $x_{p_1}=x_{p_2}=x_{p_3}=0$ the term $\sigma\delta_n$ vanishes identically, so the image is exactly $\frac12\delta_{n-3}$. The low-dimension case ($\dim V_s\le2$, $|T|\ge\binom n2/4$) and the comparison with $(n-2)^2/8$ check. Hand-checked at $n=5$ on the unique optimal decomposition; tight at $n=5,6$. New to the ledger (no card in any notation; Greps for `n-3`, `n+3` and variants), not new to the project: round 21 recorded it. Text fix only.
- S33092 (cap $(n+1)^2/8$, $n^2/8$ for even $n$): **Correct** (citation precision for $\chi_3$ and the $(4,m)$ split).
- S33090 (Sylvester bound across a cut): **Correct.**
- S33091 (product-class superadditivity, cross-CZ form, sharp at $(3,3)$): **Correct**; the Description's "products in every frame" should read "frame $K=0$".
- S33094 (consequences; $(3,7)$ closed by $\chi_{10}\ge\chi_7+1$, now without S0328): **Correct.**
- S33095 (code-step lemma): **Wrong as stated.** The definition allows dependent $X$-parts, and then $\sigma_S$ is diagonal and leaves junk. Counterexample: $n=5$, $\delta_5=\frac12(\mathbf 1_{E_5}-(-1)^{e_2}\mathbf 1_{E_5})$, $\sigma_1=X^{11110}$, $\sigma_2=X^{11110}Z^{11110}$, $P=\{1,2,3\}$, which would force $|T|\ge3$. **Correct with the fix** "$u_1,\dots,u_k$ linearly independent". Fix card S33190.
- S33096 (Conf(7,4)): defective statement (admits $u_1=\dots=u_4$); corrected as S33191.
- S33097 (reduction): **Wrong** (it applies S33095 to dependent data). **Correct with the fix**: S33192 (S33191 implies S32867).
- S33098: (i) **Wrong as stated**, counterexample $\psi_{1,3}$ with $\sigma_1=X^{110}$, $\sigma_2=X^{110}Z^{001}$. (ii) unproved as stated. Both **Correct with the independence fix**: S33193.
- Fix cards written: S33190, S33191, S33192, S33193 in `cards-21/`. No ledger edits.
