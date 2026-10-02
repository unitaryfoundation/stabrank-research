# Referee 11: route 10 (the exact problem at $k=5$)

**Status:** 2026-09-29 DONE. No Wrong, no Gap. Everything in route 10 is Correct or Correct after fix. Thm 10.13 is Correct and refutes the paper's rem:noevidence conjecture; the exact paper corrections are in §5 (the paper was not edited). See Hand-back (§8).

Referee of `attacks/round24-k5/10-exact.md` (all of it). Inputs read: 00-brief, REPORT, 02 §§2 and 5, 06 (verdict table), 04 §4, 07 §§1-4, 03 §§0-2, `writeup/dicke/main.tex` lines 120-170, 1400-1600 (barriers, Thm F2cap, Remark rem:noevidence, sec:unified), 1840-1952 (transfer, open problems). Pure reasoning; Read/Write/Edit only.

Notation as in 10: $\varpi=1+i$, $v=v_\varpi$ ($v(2)=2$), $R=\mathbb Z[i]_{(\varpi)}$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $D_k(d)=\binom d{\le k}$, $\mathrm{cl}_k$ = 02 Def 2.0, $h_U(k)=\dim E_k(U)$.

## Verdict table

| Item | Verdict |
|---|---|
| Lemma 10.0 (exact split) | **Correct after fix**: (b) scaling by $\varpi^{e^\ast}$ need not give $\mathbb Z[i]$ coefficients (odd denominators); multiply also by an odd integer, or define webs over $R$ (§1.1). Nothing downstream changes |
| Thm 10.1 (1) XOR rate | **Correct** |
| Thm 10.1 (2) integer rate | **Correct** (verbatim 02 Lemma 5.2, refereed Correct by 06) |
| Thm 10.1 (3) product rate | **Correct** |
| Cor 10.2, incl. "$\lvert\mathrm{Deep}_T\rvert\ge(1-o(1))N$ at every $T\le n^{3/5-\epsilon'}$, $\epsilon'>\epsilon/5$" | **Correct** (re-derived §1.3; trivially true for $T<a_N+O(1)$, where every layer point off $U$ is deep) |
| Remark 10.2a | **Correct** |
| (X1) no leakage, (X2) no near-kernels/conditioning, (X4) no silent points | **Correct**: genuinely vacuous in the exact setting |
| (X3) no shattering / padding | **Correct as stated** (Thm 10.1 has no cells). Nuance: padding is not free for rank-attaining decompositions, and its exact analogue is *decoration*, which moves the adversary's freedom into depth (Prop 10.7, consequence 3). Not a vacuity of the difficulty, only of the cell obstacle |
| GPC / "no ladder forced" | **Correct** |
| Prop 10.3 (exact $K=2$, depth $\le2$) | **Correct** (propagation and $v(\alpha)\le2$ re-derived; $T=a_N+12$ suffices) |
| Prop 10.4 (block peeling) | **Correct** |
| Consequence "03 Cor 4.3 exact form" | **Correct** (a rooting sequence covering all high pieces is a block peeling with $1\times1$ and rigid $2\times2$ blocks) |
| Consequence "03 Prop 3.1 doubling chain: depth 0" | **Correct** |
| Consequence "03 Cor 4.4/4.5 exact form: depth $\le\rho\log_2K$" | **Correct after fix**: "Prop 10.4 with one block" needs a square nonsingular block, which does not exist when the component's columns are dependent. Use Prop 10.5(1), or Prop 10.4 on a column basis with the other coefficients set to $0$ (§2.3) |
| Prop 10.5 (Smith form, $\F_2$ test) | **Correct**. Cosmetic: the symbol $\rho_2$ (an $\F_2$ matrix rank) clashes with $\rho_2(f)$ of §3.6 |
| Cor 10.6 | **Correct** |
| Prop 10.7 (deep chain) | **Correct**: every set is a flat, all $2L+1$ pieces are Clifford (real phases), dimension $\ge T+1$, multiplicity $\le3$, independent, representation unique, depth exactly $2L$ (§3.1) |
| Prop 10.7 consequences 1, 2, 4 | **Correct** |
| Prop 10.7 consequence 3 (decoration) | **Correct after fix**: the decorated depth is $\ge2L-v(b)$ for the replaced piece's coefficient $b$ (it is $\ge2L$ only when $v(b)\le0$) |
| Conj 10.7a / Prop 10.7b | **Correct** (implication re-derived) |
| Prop 10.8 | **Correct after fix**: the upper bound on $r_T$ silently uses $M\approx n^{2+\epsilon}$ (any $M\ge cn$ gives the same $O(\log n/\log\log n)$), and the count must not charge the shell through Lemma 5.1 (the shell is not a flat; take $U$ without the shell here, or use 08's flat-cost form) |
| Prop 10.9 (cone reduction) | **Correct** |
| "Exact class" after 10.9 (cone separators of width $w$) | **Correct**; "depth up to $\frac12n^{3/5-\epsilon}$" should read "depth up to $T-a_N-5-w$" |
| Remark 10.10 | **Sketch**, correctly labelled; mirror-shell computations Correct; its conclusions about Q 4.4 are heuristic |
| Prop 10.11 | **Correct after cosmetic fix**: in (2), "$O_1\cap U=\emptyset$ forces $O_1=\emptyset$" is vacuous since $O_1\subseteq U$; the content is "$O_1\subseteq U$, and $O_1=\emptyset$ or $\lvert O_1\rvert\ge2^T$" |
| Prop 10.12 (1)-(4) | **Correct**. The sentences "no leverage" in (2) and "the 2-adic place is the only one that sees Clifford geometry" are assessments, not theorems |
| **Thm 10.13** ($\rho_2(\mathbf 1_{\Lambda_k})\ge N/D_k(a_N+k)$) | **Correct** (§4). Same $\rho_2$ as the paper's |
| Claim: Thm 10.13 refutes the conjecture in rem:noevidence | **Correct**: the remark conjectures $\rho_2(\mathbf 1_{\Lambda_2})=\Theta(n)$; Thm 10.13 gives $\ge(1-o(1))n^2/(4\log_2^2n)$ |
| Claim: the $n/2$ cap is a cap on the derivative recursion only | **Correct** for Thm F2cap's statement. But the paper's section title and intro sentence say "the $\F_2$ shadow is capped at $n/2$", which is now false as worded (§4.3) |
| Relation $\chi\ge\rho_2$ | **Correct as stated in 10**: it holds for decompositions with **all** coefficients in $R$, not in general; the paper never claims $\chi\ge\rho_2$ (§4.2) |
| Junk reformulation $\lvert\chi(D^n_5)-\chi(J)\rvert\le n+4$ | **Correct**; improvable to $\lceil n/2\rceil+4$ via $\chi(W_n)=\lceil n/2\rceil$ |
| §4 test table | **Correct** except a cosmetic off-by-one in the Kerdock row ($\nu(y)\ge d-a$ for gadget pieces on a $d$-flat, not $d+1-a$) |

**No Wrong, no Gap.** Five fixes (Lemma 10.0(b), the Cor 4.4/4.5 consequence, decoration depth, Prop 10.8's hidden $M$, Prop 10.11(2) wording), plus cosmetic items and a required correction to the paper (§5).

## 1. Section 1: exact split, Thm 10.1, Cor 10.2

### 1.1 Lemma 10.0
- (a) Low pieces vanish off $U$ because $U$ contains every low support. **Correct.**
- (b) Let $g$ be a solution of the off-$U$ system with $\min_hv(g_h)=-e^\ast$. Then $v(\varpi^{e^\ast}g_h)\ge0$, i.e. $\varpi^{e^\ast}g\in R^H$. But $\mathcal W_T$ was defined with $g\in\mathbb Z[i]^H$, and $\varpi^{e^\ast}g_h$ may still have **odd** denominators. **Fix:** multiply by an odd integer $m$ clearing them. Then $m\varpi^{e^\ast}g\in\mathbb Z[i]^H$, and its value at every $y\in\Lambda\setminus U$ is $m\varpi^{e^\ast}$, with $v=e^\ast$. Alternatively, define exact high webs with $g\in R^H$. Every proof in §§1-3 uses only $\varpi$-adic valuations, so they hold verbatim over $R$. $\nu_T$ is the same under either convention, because odd integers are $\varpi$-units.
- (c) Linear algebra over $\mathbb Q(i)$. **Correct.** $e^\ast_T\le e_H(T)$ because $b_H$ is one solution.

### 1.2 Thm 10.1
**(1).** Let $y\in\Lambda\setminus U$, $G\in\mathcal W_T$, and suppose $y\notin\mathrm{cl}_k(U)$, so there is $p_1$ with $\deg p_1\le k$, $p_1\vert_U=0$, $p_1(y)=1$. Let $p_2$ isolate $y$ in $Z=\Lambda\setminus U$ (02 Lemma 2.1, $a=\lceil\log_2\lvert Z\rvert\rceil$ forms). Then $\sum_xG(x)p_1(x)p_2(x)$ has contributions:
- $x\in U$: $0$ (by $p_1$);
- $x\notin U\cup\Lambda$: $0$ ($G\in\mathcal W_T$);
- $x\in Z\setminus y$: $0$ (by $p_2$);
- $x=y$: $G(y)$.

The high side: each piece contributes $g_h\sum_{A'_h}\tau_h\frac12(1-(-1)^{p_1})$ with $A'_h=A_h\cap\{p_2=1\}$ empty or a flat of dimension $d'\ge T+1-a$. By 04 Lemma 4.1 (refereed Correct, sharp) the valuation is $\ge\lceil2d'/k\rceil-2$. So $v(G(y))\ge\lceil\frac2k(T+1-a)\rceil-2$, contradicting $v(G(y))\le\frac2k(T+1-a)-3$. **Correct.** (The hypothesis can be relaxed to $v(G(y))<\lceil\frac2k(T+1-a)\rceil-2$, as 07 §2.1(5) noted for Thm 4.2.) Needs $k\ge2$, which holds.

**(2).** Put $H=G$ in 02 Lemma 5.2: $G$ is a $\mathbb Z[i]$-combination of $\mu_4$ Clifford phases on flats of dimension $\ge T+1$, so $\hat G\in\varpi^{T+1}\mathbb Z[i]$ by 41 Lemma 4.4. $E=\mathrm{supp}\,G\setminus U\subseteq\Lambda\setminus U$, so its $a\le$ the $a$ of the theorem, and the condition $m=T+1\ge2k+2a+2r$ is as stated. **Correct.**

**(3).** Test against $\mathbf 1_\Phi p_2$. The function $\mathbf 1_\Phi$ kills $U$ (as $\Phi\cap U=\emptyset$), and the same bookkeeping gives $G(y)$. Each high term is $g_h$ times an untwisted Clifford sum over $A_h\cap\Phi\cap\{p_2=1\}$, of dimension $\ge T+1-c-a$ if nonempty. Its valuation is $\ge$ that dimension (04 Lemma 4.1 with $P=0$). **Correct.** The "in particular" follows by taking $G$ attaining $\nu_T(y)$, which is finite by Lemma 10.0(b). This is 07 Prop 07.3 with $p_1=\mathbf 1_\Phi$, a product of $c$ affine forms (width $c$).

### 1.3 Cor 10.2
- Since $a\le a_N$, the threshold $\frac2k(T+1-a_N)-3$ is $\le$ that of Thm 10.1(1). So every non-deep $y\in\Lambda\setminus U$ lies in $\mathrm{cl}_k(U)$.
- $\Lambda\cap U\subseteq\mathrm{cl}_k(U)$ trivially. Hence $\Lambda\setminus\mathrm{Deep}_T\subseteq\Lambda\cap\mathrm{cl}_k(U)$, and 02 Lemma 2.2's count gives $\lvert\Lambda\cap\mathrm{cl}_k(U)\rvert\le h_U(k)$.
- $h_\Sigma(k)=D_{k-1}(n)$ is right. On $\Sigma=\{\lvert x\rvert\le k-1\}$ the monomials $x^S$ with $\lvert S\rvert=k$ vanish. The $x^S$ with $\lvert S\rvert\le k-1$ restrict to the unitriangular matrix $[S\subseteq T]$ on the points $e_T$, so they are independent. Subadditivity of $h$ over a cover holds because restriction embeds $E_k(U_1\cup U_2)$ into $E_k(U_1)\oplus E_k(U_2)$.
- At $k=5$, with $M=\chi\le n^{2+\epsilon}$ and $T\le n^{3/5-\epsilon'}$: $MD_5(T)\le n^{2+\epsilon}\cdot n^{3-5\epsilon'}(1+o(1))/120=o(n^5)$ iff $\epsilon<5\epsilon'$, and $D_4(n)=O(n^4)$. So $\lvert\mathrm{Deep}_T\rvert\ge N-o(N)$. **Correct.**
- Two remarks for the record. For $T<a_N+\frac k2\cdot3-1$ the threshold is negative, so every point of $\Lambda\setminus U$ is deep and the statement is trivial there. $U=U_T$ depends on $T$, so the claim is about a different set at each scale. Both are consistent with the text.

### 1.4 Remark 10.2a
$p_2$ isolates $y$ in $(\Lambda\cup D)\setminus U$, and $G$ vanishes off $U\cup\Lambda\cup D$. The rest is identical. **Correct.** The "so" sentence also holds: a solution with the rows $D$ dropped, scaled by $\varpi^e$ (and an odd integer), is such a web, with value of valuation $e$ at every $y\in\Lambda\setminus(U\cup D)$.

## 2. Section 2: the dictionary and the exact classes

### 2.1 Are the vacuities real?
- **(X1) Leakage.** $f_H=\mathbf 1_\Lambda$ off $U$ exactly, so every leakage quantity (04 Thm 7.1, 04 Prop 1.2, 05's angle term) is $0$. **Real.**
- **(X2) Near-kernels and conditioning.** Thm 10.1 uses one function and only $\varpi$-adic valuations. Any exact solution may be used (Lemma 10.0(c)), and archimedean sizes never enter. **Real.** Exact restricted kernels are a freedom in $e^\ast_T$ but can still force depth (Prop 10.7). The text says exactly this.
- **(X3) Shattering and padding.** The cell obstacle is gone: $\lvert\mathrm{supp}\,G\setminus U\rvert\le N$ for every $G\in\mathcal W_T$, and Thm 10.1 counts no cells. **Real as stated.** Two nuances:
  - Padding is not free in the exact setting. In a rank-attaining decomposition the pieces are independent, so extra pieces cannot be added with nonzero coefficients unless they do work.
  - The exact analogue of padding is *decoration*: replace a piece by a deep chain (Prop 10.7, consequence 3). It raises the depth instead of the cell count. So the adversary's freedom is relocated, not removed; 10 says so in §3.2.
- **(X4) Silent points.** 02 Thm 5.3 met silent points because it certified with kernel webs, which can vanish. Here the certificate is the scaled solution itself, whose value on $\Lambda\setminus U$ is a fixed element of valuation $e^\ast$. **Real.**
- **Rooting constants, doubling errors** (06 (A), 03 Prop 3.1). These are archimedean amplitude bounds; exact solutions need none. **Real.** The doubling chain's raw amplitudes $(-2)^{L-t}$ are integral, so its depth is $0$.
- **GPC and the ladder.** If no piece has dimension in $(T_1,T_2]$, then $H$, $U$ and the off-$U$ system coincide at $T_1$ and $T_2$. The only requirement is $e^\ast>\frac25(T_2+1-a_N)-3$, the stronger of the two. So a gap in dimensions costs depth at the top of the gap, and no ladder is forced. **Real.**

All vacuity claims hold. What remains is one quantity, the depth profile $T\mapsto e^\ast_T$, or pointwise $\nu_T$. It is the whole difficulty, as 10 says.

### 2.2 Prop 10.3 (exact $K=2$)
Re-derived.
- Row $x\notin U$: $\sum_{h\ni x}g_h\tau_h(x)=\mathbf 1_\Lambda(x)$, with at most two unknowns and coefficients in $\mu_4$.
- **Tree propagation.** If $g_h=u_hg_r+w_h$ ($u_h\in\mu_4$, $w_h\in\mathbb Z[i]$) and the edge $x$ joins $h$ and $h'$, then
$$g_{h'}=-\tau_{h'}(x)^{-1}\tau_h(x)u_h\,g_r+\tau_{h'}(x)^{-1}\big(c-\tau_h(x)w_h\big),$$
of the same form.
- **Other rows.** They read $\alpha g_r=\beta$ with $\beta\in\mathbb Z[i]$. For a 1-row $\alpha\in\mu_4$. For a non-tree 2-row $\alpha=\tau_hu_h+\tau_{h'}u_{h'}$, a sum of two elements of $\mu_4$, so $\alpha\in\{0\}\cup\mu_4\varpi\cup\mu_4\cdot2$ ($\mu_4(1-i)=\mu_4(1+i)$). Hence $v(\alpha)\le2$ when $\alpha\ne0$.
- **Consistency.** $b_H$ solves the system. So all nonzero-$\alpha$ rows of a component agree on $g_r$, and $g_r=\beta/\alpha$ has $v\ge-2$. If every $\alpha=0$, take $g_r=0$.
- **Pieces with no rows off $U$.** Their coefficient is free; set it to $0$. (A high flat cannot lie inside $\Sigma$, since a $d$-flat contains a point of weight $\ge d$. But it can be covered by several low flats.)
- **Conclusion.** Every $v(g_h)\ge\min(v(g_r),0)\ge-2$, so $e^\ast_T\le2$.
- **Count.** Thm 10.1(1) needs $2\le\frac25(T+1-a)-3$, i.e. $T\ge a+11.5$, so $T=a_N+12$ suffices. Then $N\le h_U(5)\le(M+M')D_5(T)+D_4(n)$.

**Correct.** This is a genuine strengthening of 02 Thm 5.3 / 06 Cor 06.1 *for the exact rank*. It uses $T=5\log_2n+O(1)$ in place of $C_k\log n$, and needs no silent-point or rooting analysis.

### 2.3 Prop 10.4 and its consequences
- **Block solve.** Solving block by block with $B_j^{-1}=\mathrm{adj}(B_j)/\det B_j$ gives $v(g_{C_j})\ge-v(\det B_j)+\min(0,\min_{\text{earlier blocks used}}v)$. Induction along dependency paths gives the first inequality.
- **Hadamard.** A row $x$ of $B_j$ has $\mu_{C_j}(x)$ entries of modulus $1$, so $\lvert\det B_j\rvert^2\le\prod_x\mu_{C_j}(x)$. For $0\ne z\in\mathbb Z[i]$, $2^{v(z)}\mid N(z)=\lvert z\rvert^2$, so $v(z)\le2\log_2\lvert z\rvert$. This gives the second inequality.
- **Uniqueness.** When the blocks cover **all** columns, the rows $\bigcup X_j$ determine the solution uniquely. Since $b_H$ satisfies them, the peeled solution **is** $b_H$ and satisfies every row. The proposition implicitly assumes all columns are covered; it should say so.
- **Verdict: Correct**, including $e^\ast_T=e_H(T)=0$ for triangular peelings.

The consequences:
- **03 Cor 4.3 (scale-rooted).** Checked against 03 Def 2.0. A private root is a $1\times1$ block at a point of its private cell (the entry is a unit). A propagation step (c) is a $1\times1$ block: the cell's other pieces are earlier. A rigid root (b) is a $2\times2$ block on two cells with cover set $\{j,l\}$ and different ratios, with $\det=\tau_j(x_1)\tau_l(x_2)(1-u)$, $u\in\mu_4\setminus\{1\}$, so $v(\det)\in\{1,2\}$. 03's hypothesis is that every high piece is reached, so all columns are covered. **Correct.** Private roots only need $T\ge a_N+6.5$; 10 writes $a_N+8$, which is conservative.
- **03 Prop 3.1.** **Correct** (integral amplitudes).
- **03 Cor 4.4/4.5, "Prop 10.4 with one block".** If the component's columns are dependent (the case 03 Cor 4.5 allows: "any kernel"), there is no nonsingular square block containing all columns. **Fix:** choose a column basis $C'$ ($\lvert C'\rvert=\rho$) and rows $X$ with $E[X,C']$ nonsingular. The target lies in the span of $C'$, so there is a solution supported on $C'$, and it is the unique such solution satisfying the rows $X$. Hence $e^\ast\le v(\det E[X,C'])\le\sum_{x\in X}\log_2\mu_{C'}(x)\le\rho\log_2K$. This is also Prop 10.5(1). With the fix the statement is **Correct**, including the per-component form (the off-$U$ matrix is block diagonal over components, and $e^\ast$ is the maximum over components).
- **Caveat on small cells.** Correctly flagged as Sketch in 10.

### 2.4 Prop 10.5 (Smith normal form) and Cor 10.6
- **Smith form.** Over the DVR $R$ (a PID), $E=P\,\mathrm{diag}(\varpi^{a_1},\dots,\varpi^{a_\rho},0)\,Q$ with $P,Q\in GL(R)$.
- **Target.** $t=\mathbf 1_{\Lambda\setminus U}$ is integral and lies in the column space over $\mathbb Q(i)$ (since $b_H$ exists). So $P^{-1}t\in R^{\text{rows}}$ vanishes beyond the first $\rho$ coordinates.
- **Solution.** $g=Q^{-1}(s_i\varpi^{-a_i},0)$ has $v\ge-a_\rho$. So $e^\ast\le a_\rho$.
- **Minors.** $\sum a_i=v(\gcd\text{ of }\rho\times\rho\text{ minors})\le v(\text{any nonzero }\rho\times\rho\text{ minor})$.
- **Mod $\varpi$.** The matrix is the 0/1 incidence matrix ($\mu_4\equiv1\bmod\varpi$), and the number of $a_i=0$ is its rank over $R/\varpi=\F_2$.

All three items are **Correct**. Item 3 is confirmed on the deep chain (§3.1 below): $\rho=2L+1$, $\F_2$-rank $2L$, $a_\rho\ge e^\ast=2L$.

Cosmetic: rename the matrix rank (say $\rho_{\F_2}(E)$), because §3.6 uses $\rho_2(f)$ for the shadow. The two are related: $\rho_{\F_2}(E)$ is the $\F_2$-dimension of the span of the restricted indicators.

**Cor 10.6.** Contrapositives of 10.3-10.5 fed into Thm 10.1(1) and Cor 10.2's count. **Correct.** The closing count comparison ($\frac25T$ versus $M\log_2M$) is a correct observation.

## 3. Section 3: deep chain, Q 4.4, peeling, other places

### 3.1 Prop 10.7 (deep chain): full re-check
Coordinates: $\F_2^T$ and $c_0,a_1,c_1,\dots,a_L,c_L$ ($2L+1$ extra). In coordinates:
- $P_0=\{c_0\ \text{free, rest }0\}$;
- $Q_t=\{c_0..c_{t-1}=1,\ a_1..a_t\ \text{free},\ c_t=0,\ \text{later }0\}$;
- $P_t=\{c_0..c_{t-1}=1,\ a_1..a_t\ \text{free},\ c_t\ \text{free},\ \text{later }0\}$ for $1\le t<L$;
- $P_L=Q_L$ as sets.

These are flats (coordinate subcubes times $\F_2^T$), of dimensions $T+1$, $T+t$, $T+t+1$ and $T+L$ respectively. All are $\ge T+1$, so all pieces are high at threshold $T$ while $\dim H_0=T$. The decompositions $P_0=H_0\sqcup X_1$, $Q_t=X_t\sqcup Y_t$, $P_t=Q_t\sqcup X_{t+1}$ match the stated ones.

**Phases.** $(-1)^t$ is constant and $(-1)^{t+x_{a_t}}$ is a real linear character: Clifford. $P_L$ and $Q_L$ share a support but have different phases, so they are different states.

**Cover sets.** From the coordinate forms:

| block | in | why not elsewhere |
|---|---|---|
| $H_0$ (all extra bits $0$) | $P_0$ | all others need $c_0=1$ |
| $X_s$ ($c_{<s}=1$, $a_s=0$, $c_s=0$) | $P_{s-1},P_s,Q_s$ | $Q_{s-1}$ and $P_{\le s-2}$ need $c_{s-1}=0$; $P_{s+1},Q_{s+1}$ need $c_s=1$ |
| $Y_s$ ($a_s=1$) | $P_s,Q_s$ | $P_{s-1}$ needs $a_s=0$ |

So the multiplicity is $\le3$.

**Values.**
- On $X_s$: $(-1)^{s-1}2^{1-s}+2\cdot(-1)^s2^{-s}=0$. The same holds for $s=L$ with $P_L,Q_L$, and for $s=1$ with $P_0$ carrying coefficient $1$.
- On $Y_s$: $(-1)^s2^{-s}(1-1)=0$.
- On $H_0$: $1$.

So the identity holds.

**Independence.** The row $H_0$ gives $h_{P_0}=0$. Then the rows $X_t,Y_t$ form the $2\times2$ system $\begin{pmatrix}\pm1&\pm1\\\pm1&\mp1\end{pmatrix}$ in $(h_{P_t},h_{Q_t})$, with determinant $\pm2\ne0$. Induct.

**Conclusion.** The representation is unique, and $v(2^{-L})=-2L$ is the minimum valuation, so the depth is exactly $2L$. The $\F_2$-rank is $2L$: the span of the reductions is spanned by $P_0$, $Q_1..Q_L$ and $X_2..X_L$ (from $P_t-Q_t$), which are independent because each $Q_t$ owns $Y_t$ and $P_0$ owns $H_0$; and $P_L=Q_L$. So $\rho-\rho_{\F_2}=1$ while $a_\rho\ge2L$, which confirms Prop 10.5(3).

**Verdict: Correct in every claimed respect** (flats, Clifford, high, multiplicity $3$, independent, unique, depth exactly $2L$).

**Consequences.**
1. Integral webs supported on $H_0$ are constant there (only $P_0$ covers $H_0$, with a constant phase). So they are $c$ times the unique representation, and $c\in2^L\mathbb Z[i]$. **Correct.** This settles 03 Q 4.6(ii) / 06 Remark 06.3 in the depth sense. As 10 says, the chain carries no dense layer points.
2. Depth $M-1$ for $M=2L+1$. **Correct.** The comparison figures are right: Hadamard gives $2d=2\log_2M$, and $E(6)^{\otimes t}$ gives $6t/\log_27^t=2.137\log_2M$.
3. **Decoration.** The chain pieces sum to $0$ off $H_0$, and multiplying by a Clifford extension of $\tau$ keeps them Clifford (product of a Clifford phase and a real linear character). So the replacement is an exact decomposition with $2L$ extra pieces. The new high coefficients are $b\,2^{-t}(\pm1)$, of valuation $v(b)-2t$, so the depth is $\ge2L-v(b)$, not $\ge2L$ unconditionally. **Fix:** "at least $2L-v(b)$" (e.g. $\ge2L$ if $v(b)\le0$). The qualitative point (non-minimal decompositions can be made arbitrarily deep, so only pointwise or optimality-based statements can work) is **Correct**. The sentence "a decorated base carries at most $D_5(\dim H_0)$ layer points" is just coverage and is Correct.
4. **Correct.**

### 3.2 Conj 10.7a and Prop 10.7b
- Suppose $M=\chi\le n^{2+\eta}$ and $T=n^{3/5-\eta}$. If $e_H(T)\le\frac25(T+1-a_N)-3$, Thm 4.2 gives $M\ge N/D_5(T)\ge c\,n^{2+5\eta}$, a contradiction for large $n$. So $e_H(T)>\frac25(T+1-a_N)-3\ge\frac15n^{3/5-\eta}$ for large $n$.
- The conjecture gives $e_H(T)\le Cn^{(2+\eta)\theta}$. With $\theta<3/10$, choose $\eta$ with $(2+\eta)\theta<3/5-\eta$.
- **Log form.** If $M\le N$ then $\log M\le5\log_2n$, and Thm 4.2 at $T=a_N+\frac52(C\log M+3)=O(\log n)$ gives $M\ge N/D_5(O(\log n))$. The bound is uniform in the threshold, as the conjecture requires.

**Correct.** The rating "as hard as the goal" is a fair assessment. The chain shows that the conjecture must use optimality.

### 3.3 Prop 10.8 (integer rate)
The mechanism is right.
- If $e^\ast_T\le2r-1$, the scaled solution has $v(G(y))=e^\ast\le2r-1$ at every $y\in\Lambda\setminus U$. So Thm 10.1(2) puts $\Lambda\setminus U$ into $Y^{(r)}_5(U)$.
- 02 Lemma 5.1 bounds $\lvert Y^{(r)}_5(U)\rvert\le\sum_u\sum_{i<r}D_{5+i}(t_u)\le MrD_{4+r}(T)$ for $U$ = the union of the low flats.

Two fixes:
1. **Do not put the shell into $U$ here.** Lemma 5.1 is stated for covers by flats, and $\Sigma$ is not a flat (referee 08: in flat-cost form the shell costs $\approx\frac83rn^4$). Nothing is lost by leaving it out: $\Sigma$ has no layer points, and Thm 10.1(2) does not need it.
2. **Make the $M$-dependence explicit.** The inequality $M r_TD_{4+r_T}(T)<N/2$ bounds $r_T$ from above only through a lower bound on $M$. The displayed $(3-\epsilon)\log_2n/\log_2(T/(4+r_T))$ is the case $M=n^{2+\epsilon}$. For general $M\ge cn$ (the robust linear bound) the numerator is at most $4\log_2n+O(1)$.

The conclusion, $r_T=O(\log n/\log\log n)$ for $T\ge\log^2n$ against $\frac25T$ from the XOR rate, is unchanged. **Correct after fix.** It is a comparison of two proof methods, not a theorem about decompositions, and should be read that way.

### 3.4 Prop 10.9 (cone reduction)
- $C_y=\{x_S=1\}$ has codimension $k$, contains $y$, and misses $\Sigma$ (its points have weight $\ge k$).
- Test function $x^Sp_1p_2$:
  - $x^S$ kills $U\setminus C_y$;
  - $p_1$ kills $U_y$;
  - $p_2$ kills $(\Lambda\setminus U)\setminus y$;
  - $G=0$ off $U\cup\Lambda$.
  So the sum is $G(y)$.
- **(1)** The high terms are sums over $A_h\cap C_y\cap\{p_2=1\}\cap\bigcap_j\{\ell_j=1\}$, of dimension $\ge T+1-a-k-r_1$, of $\tau_h\cdot2^{-r_2}\sum_{J}(\pm1)(-1)^{\sum_Jq_j}$. Each $\tau_h(-1)^{\text{quadratic}}$ is a Clifford phase, so each sum has $v\ge$ its dimension, minus $2r_2$ overall. **Correct** (07 Prop 07.3 restricted to the cone).
- **(2)** 04 Lemma 4.1 with degree $\kappa$ on a flat of dimension $\ge T+1-a-k$. **Correct.**
- **(3)**
  - Restricting a degree-$\le k$ separator to $C_y$ gives $\kappa(y)\le k$.
  - $\kappa=0$ iff $U_y=\emptyset$.
  - $\kappa\le1$ iff $y\notin\mathrm{aff}(U_y)$.
  - $\kappa\le m(y)$: each low flat meets $C_y$ in a flat missing $y$, which lies in a hyperplane of $C_y$ missing $y$. Extra flats of $U$ count as low flats, and the shell meets no cone.

  **Correct.** The converse of the first item is false (on the cone $x^S\equiv1$, so $\kappa$ can be small at points of $\mathrm{cl}_k(U)$), but 10 claims only one direction.
- **Exact class.** For the scaled solution, $v(G(y))=e\le T-a_N-k-w<T+1-a-k-w$ contradicts (1) at every $y\in\Lambda\setminus U$. So $\Lambda\subseteq U$ and $N\le MD_k(T)$ by coverage. **Correct.** The phrase "superquadratic for depth up to $\frac12n^{3/5-\epsilon}$" should read "for depth up to $T-a_N-5-w$ with $T=n^{3/5-\epsilon}$". This is $\ge\frac12n^{3/5-\epsilon}-O(\log n)$ when $w\le\frac12n^{3/5-\epsilon}$, so the claim holds up to the $O(\log n)$.
- **The shell sentence.** $\mathrm{cl}_{k-1}(\Sigma)=\F_2^n$ holds: a polynomial of degree $\le k-1$ is determined by its values on the ball of radius $k-1$ (Möbius inversion). **Correct.**

### 3.5 Remark 10.10 (Sketch)
- **Mirror shell.** In the coordinates of $C_y$ (off $S$), $B_2(1^n)\cap C_y$ is the radius-2 ball around the all-ones point. Any polynomial of degree $\le2$ vanishing there vanishes identically (Möbius around the antipode). So $\kappa(y)\ge3$ for every $y$. The width-3 product $\prod_{j\le3}(1-x_{i_j})$ with $i_j\notin S$ vanishes on the ball (at most 2 zeros off $S$) and is $1$ at $y$. **Correct.**
- **Cover count.** "Covered by $\binom n2/D_2(T)$ flats" is a lower bound on the number of flats needed; that it is achievable up to constants is a design-type claim. **Sketch.**
- **Generic flats and the conclusion about Q 4.4.** Heuristic, and labelled so. I agree with the reading "any closure must use test functions not of the form separator $\times$ isolator". It is a statement about this family of test functions, not a theorem.

### 3.6 Prop 10.11 (two top levels)
Checked the residue arithmetic:
- $i=1+i\varpi\equiv1+\varpi\pmod{\varpi^2}$, and $i^m\equiv1+(m\bmod2)\varpi\pmod2$.
- A Clifford phase $u\,i^{\ell}(-1)^q$ is $\equiv u\,i^{\ell}\pmod2$, since $-1\equiv1\pmod2$. So $\tau_h\equiv1+\lambda_h\varpi$ with $\lambda_h$ the parity of the $\mathbb Z_4$-linear part plus the parity of $u$: an affine $\F_2$-function.
- The units of $\mathbb Z[i]/2$ are $\{1,i\}$, so $g_h\equiv1+\beta_h\varpi$ for $h\in J_0$. For $h\in J_1$, $g_h\equiv\varpi\pmod2$.
- So off $U$, $G\equiv c_0(x)+\varpi\,O_1(x)\pmod2$ with $c_0$ even by (1).

(1) and (2) are **Correct**. Wording fix in (2): $O_1$ vanishes off $U$, i.e. $O_1\subseteq U$, and $\mathbf 1_{O_1}\in\mathrm{RM}(n-T,n)$, so $O_1=\emptyset$ or $\lvert O_1\rvert\ge2^T$. The clause "$O_1\cap U=\emptyset$ forces $O_1=\emptyset$" is vacuous. (3) is Lucas and **Correct**. The "no RM bound from level 2" is a correct observation, not a theorem. The class sketch after the proof is correctly labelled Sketch.

### 3.7 Prop 10.12 (other places)
1. **Correct.** A Clifford sum $z$ over a $d$-flat lies in $\mathbb Z[i]$ and is $0$ or has $\lvert z\rvert^2=2^{d+r}$. So $z\bar z=2^{d+r}$, every prime divisor of $z$ divides $2$, and $z$ is a unit at every odd prime of $\mathbb Z[i]$. Sums against products of affine indicators are Clifford sums over subflats. Hence no odd-prime analogue of 41 Lemma 4.4 exists.
   - Precision: twisted sums against degree-$\ge3$ phases (Lemma 4.1's setting) are not Clifford sums and can be divisible by odd primes accidentally, but not systematically.
   - "Thm 10.1 has no odd-prime analogue" is correct in the sense that its engine, divisibility of the high terms, is absent.
2. **Correct as an inequality.** Only finitely many primes divide the denominators of the $b_l$. For $p\equiv1\ (4)$, $\mu_4\subset\F_p^\ast$, so the reduction is a decomposition over $\F_p$ by reduced stabilizer functions. Hence $\chi\ge\limsup_p\chi_{\F_p}$ (the same holds at inert $p\equiv3\ (4)$ over $\F_{p^2}$). "No leverage" is an assessment: every tool in 10 is 2-adic and dies mod $p$. It is not a theorem that $\chi_{\F_p}(\mathbf 1_\Lambda)$ is small.
3. **Correct.** Conjugation preserves $v$ ($\bar\varpi=-i\varpi$). Averaging halves the coefficients, so the depth grows by $\le2$.
4. **Correct.** The entries are $0,1$, so the rationality bound is $1$.

The "Reading" (product formula; the 2-adic place is the only one that sees Clifford geometry) is a sound heuristic, not a proved statement. The report's "Odd primes give nothing" is fair with that qualification.

## 4. Thm 10.13 and the paper (HIGH PRIORITY)

### 4.1 What the paper says (`writeup/dicke/main.tex`)
- **Definition (l. 1527, subsection "The $\F_2$ shadow is capped at $n/2$ at every layer").** "For $f:\F_2^n\to\F_2$ let $\rho_2(f)$ be the least $r$ with $f=\sum_{t\le r}\bone_{A_t}$ over $\F_2$, the $A_t$ affine."
  - This is exactly 10's definition, with no restriction on dimensions or on the recursion.
  - The paragraph then derives the derivative recursion $\rho_2(f)\ge\min(\lvert\mathrm{supp}\,f\rvert,1+\min_{a\ne0}\rho_2(D_af))$ and its unrolled form $\rho_2(f)\ge\min_t(t+\lvert\mathrm{supp}\,D_{V_t}f\rvert)$.
  - I checked the recursion: pick $a$ in the direction space of a term of positive dimension; then $D_a$ kills that term and maps each other term to a flat or to $0$.
- **Thm F2cap (l. 1529-1537).** With $V$ the pair space, $D_V\bone_{\Lambda_k}=0$ (for $k$ odd, or $k$ even with $\binom{n/2}{k/2}$ even). "Consequently the recursion above can never output more than $n/2$ at those layers." The statement is about the **recursion** and is correct as stated.
- **The overreach is in the wording around it:**
  - the subsection title: "The $\F_2$ shadow is capped at $n/2$ at every layer";
  - the intro (l. 150): "And the $\F_2$ shadow, exactly tight for $W_n$, is capped at $n/2$ at every layer, by an explicit $n/2$-dimensional space of directions annihilating $\bone_{\Lambda_k}$";
  - sec:unified (l. 1549) lists "the $\F_2$ cap" among the four barriers.

  Read literally, the first two say $\rho_2(\bone_{\Lambda_k})\le n/2$, or at least that the shadow is unable to exceed $n/2$. That is false by Thm 10.13.
- **Remark rem:noevidence (l. 1543-1545).**
  - It says the hope $\rho_2(\bone_{\Lambda_2})=\Theta(n^2)$ "is not available".
  - It proves $\rho_2(\bone_{\Lambda_2})\ge\lceil(n-1)/2\rceil-1$ and $\rho_2(\bone_{\{\abs x\equiv2\ (4)\}})\le\lfloor n/2\rfloor+1$.
  - It concludes: "With Theorem F2cap, we conjecture $\rho_2(\bone_{\Lambda_2})=\Theta(n)$; if anything the $\F_2$ shadow points \emph{against} a quadratic $\chi(D^n_2)$."
- The paper **never claims $\chi\ge\rho_2$**. The shadow is presented as the $\F_2$ image of the projection method, and the remark uses it only as heuristic evidence.

### 4.2 Re-derivation of Thm 10.13
Let $\bone_{\Lambda_k}=\sum_{t\le r}\bone_{A_t}$ over $\F_2$. Put $T=a_N+k$, $L=\{t:\dim A_t\le T\}$, $U=\bigcup_{t\in L}A_t$, and let $O$ be the odd cover of the high $A_t$.
1. $\bone_O=\bone_{\Lambda_k}+\sum_L\bone_{A_t}$ over $\F_2$, so $O\setminus U=\Lambda_k\setminus U$, of size $\le N$.
2. A $d$-flat has $\F_2$-degree $n-d$, so each high indicator lies in $\mathrm{RM}(n-T-1,n)=\mathrm{RM}(T,n)^\perp$. Hence $\sum_{x\in O}p(x)=0$ in $\F_2$ for all $\deg p\le T$.
3. **Separation.** Suppose $y\in\Lambda_k\setminus U$ and $p_1$ has $\deg p_1\le k$, $p_1\vert_U=0$, $p_1(y)=1$. Let $p_2$ be a product of $\lceil\log_2\lvert\Lambda_k\setminus U\rvert\rceil\le a_N$ affine forms isolating $y$ in $\Lambda_k\setminus U$. Then $\deg p_1p_2\le T$ and $\sum_Op_1p_2=1$, a contradiction. So $\Lambda_k\setminus U\subseteq\mathrm{cl}_k(U)$. Trivially $\Lambda_k\cap U\subseteq\mathrm{cl}_k(U)$.
4. **Count.** $x^{\mathrm{supp}\,y}$ restricted to $\Lambda_k$ is $\delta_y$, so $N\le h_{U\cup\Lambda_k}(k)=h_U(k)\le\sum_{t\in L}D_k(\dim A_t)\le\lvert L\rvert D_k(T)$.
5. So $r\ge\lvert L\rvert\ge N/D_k(a_N+k)$.

**Correct.** This is literally 02 Lemma 2.2 (refereed Correct by 06) applied to $O$. No phases, no valuations, and no hypothesis beyond $\F_2$-linearity are used.

**Sanity checks.**
- $k=1$: the bound is $n/(\lceil\log_2n\rceil+2)$, against the true $\rho_2(\bone_{E_n})=\lceil n/2\rceil$ (paper, l. 1527). Consistent; the $\log$ loss is real for the method.
- The pocket $\{\abs x\equiv2\ (4)\}$ with $\rho_2\le n/2+1$: its representation uses $n/2+1$ flats of codimension $\le3$, all high. There $O$ is the whole pocket, of size $2^{n-2}$, and Lemma 2.2 would need $T\ge n$. No conflict.
- $k=2$: $a_N\le2\log_2n$ and $D_2(d)=(d^2+d+2)/2$, so $N/D_2(a_N+2)=(1-o(1))\,n^2/(4\log_2^2n)$, as 10 states.
- Upper bound: $\rho_2(\bone_{\Lambda_2})\le\lceil\binom n2/2\rceil$ by pairing weight-2 points sharing a coordinate into 1-flats. So $\rho_2(\bone_{\Lambda_2})=\tilde\Theta(n^2)$, and in general $\rho_2(\bone_{\Lambda_k})=\tilde\Theta_k(n^k)$.

### 4.3 Does Thm 10.13 refute the remark? Is the cap reading right?
- **Yes, the conjecture is refuted.** The remark conjectures $\rho_2(\bone_{\Lambda_2})=\Theta(n)$. Thm 10.13 gives $\rho_2(\bone_{\Lambda_2})\ge(1-o(1))n^2/(4\log_2^2n)$, for every $n$ (no divisibility condition). The accompanying sentence "if anything the $\F_2$ shadow points against a quadratic $\chi(D^n_2)$" loses its basis: the shadow is quadratic up to $\log^2$.
- **The proved parts of the remark stay true.** $\rho_2(\bone_{\{\abs x\equiv2\ (4)\}})\le\lfloor n/2\rfloor+1$ is right: $\abs x\equiv2\ (4)$ iff $e_1=0$ and $e_2=1$ by Lucas, and each $(1+e_1)u_iv_i$ is one affine indicator. The lower bound $\lceil(n-1)/2\rceil-1$ is true but superseded.
  - Cosmetic: the trace of $\bone_{\Lambda_2}$ on $x_1=1$ is exactly $\bone_{E_{n-1}}$ (a weight-2 point with $x_1=1$ has exactly one further $1$). So the "$+\delta_0$" and the "$-1$" are unnecessary, and the argument gives $\lceil(n-1)/2\rceil$. Harmless either way; (P1) below uses the corrected value.
- **The cap reading is right.** Thm F2cap shows that one specific lower-bound procedure (derivatives along a flag, one term per step) cannot certify more than $n/2$.
  - Thm 10.13 is not an instance of that procedure. It takes no derivatives. It is one orthogonality statement ($\bone_O\perp\mathrm{RM}(T)$), an isolating product of $a_N$ affine forms, and a global count of $h_U(k)$ over the cover.
  - The count is layer-sensitive through the monomials $x^S$, $\lvert S\rvert=k$. The identity $D_V\bone_{\Lambda_k}=0$ is irrelevant to it.
  - The paper's unified barrier (sec:unified) is about families of stabilizer-preserving maps and bounds on $\chi$. It does not cover $\rho_2$ arguments of this kind.
- **Does $\rho_2$ lower-bound $\chi$? Only under 2-integrality.** Take an exact decomposition $\bone_{\Lambda_k}=\sum_lb_l\tau_l\bone_{A_l}$ with $\tau_l$ $\mu_4$-valued (global phases in $b_l$) and **all** $b_l\in R$. Reduce mod $\varpi$: $\mu_4\equiv1$, and $b_l\equiv[v(b_l)=0]$ in $R/\varpi=\F_2$. This gives $\bone_{\Lambda_k}=\sum_{v(b_l)=0}\bone_{A_l}$ over $\F_2$, so the decomposition has $\ge\rho_2(\bone_{\Lambda_k})$ terms.
  - Without 2-integrality nothing follows. If $\min v(b_l)=-e<0$, scaling by $\varpi^e$ makes the left side $\equiv0\pmod\varpi$, and the reduction is an $\F_2$-dependence, not a representation.
  - The known constructions (sieves with $\frac14$, tiles with $\frac12$) are not 2-integral.
  - So **Thm 10.13 is not a lower bound on $\chi(D^n_k)$**. As evidence for $\chi$ it covers only the 2-integral class, which 04 Thm 4.2 already covers more generally: high pieces of bounded depth, arbitrary low coefficients. Any corrected remark must say this, or it will overclaim in the opposite direction.
- **Relation to the paper's own "escapes" (l. 1615).** The paper says the unified barrier leaves two escapes: coefficient-aware accounting, and a one-shot argument. The closure lemma is a one-shot argument of exactly the recommended kind. Its $\chi$-versions (04 Thm 4.2, Thm 10.1) are also coefficient-aware, through 2-adic depth. The sentence at l. 1615 ("no elementary argument has ever given more than a linear bound") is about $\chi$ and stays true. The paper could add that the escape is realised for the shadow and for exact class theorems.

## 5. Corrections the paper needs (exact text; the paper was NOT edited)

**(P1) Replace Remark rem:noevidence (l. 1543-1545) by:**

```latex
\begin{remark}[the $\F_2$ shadow of a layer is not capped]\label{rem:noevidence}
Theorem~\ref{thm:F2cap} caps the derivative recursion, not $\rho_2$ itself: for every $k\ge1$, with $N=\binom nk$ and $a=\lceil\log_2N\rceil$,
$$\rho_2(\bone_{\Lambda_k})\ \ge\ N\Big/\binom{a+k}{\le k}\ =\ \Omega_k\big((n/\log n)^k\big),$$
so $\rho_2(\bone_{\Lambda_k})=\tilde\Theta_k(n^k)$, and $\rho_2(\bone_{\Lambda_2})\ge(1-o(1))\,n^2/(4\log_2^2n)$.
\emph{Proof.} Let $\bone_{\Lambda_k}=\sum_{t\le r}\bone_{A_t}$ over $\F_2$ and put $D=a+k$. Let $U$ be the union of the $A_t$ of dimension $\le D$, and $O$ the set of points lying in an odd number of the others. An affine indicator of dimension $>D$ has degree $<n-D$, so $\sum_{x\in O}p(x)=0$ for every $p$ of degree $\le D$; and $O\setminus U=\Lambda_k\setminus U$. Suppose $y\in\Lambda_k\setminus U$ and $p_1$ has degree $\le k$, vanishes on $U$ and has $p_1(y)=1$. A uniformly random affine form $\ell$ with $\ell(y)=1$ vanishes at any given $z\ne y$ with probability $\tfrac12$, so there are $\ell_1,\dots,\ell_a$ with $\ell_j(y)=1$ that together vanish on $(\Lambda_k\setminus U)\setminus\{y\}$. Then $p=p_1\ell_1\cdots\ell_a$ has degree $\le D$ and $\sum_{x\in O}p(x)=p(y)=1$, a contradiction. Hence every polynomial of degree $\le k$ vanishing on $U$ vanishes on $\Lambda_k$, i.e.\ restriction from $U\cup\Lambda_k$ to $U$ is injective on polynomials of degree $\le k$. The monomials $x^S$ with $\abs S=k$ restrict to the point masses on $\Lambda_k$, so
$$N\ \le\ \dim\{p|_U:\deg p\le k\}\ \le\ \sum_{\dim A_t\le D}\binom{\dim A_t}{\le k}\ \le\ r\binom D{\le k}.\qquad\square$$
This is not an instance of the recursion: no derivative is taken, and $D_V\bone_{\Lambda_k}=0$ plays no role. The bounds $\rho_2(\bone_{\Lambda_2})\ge\lceil(n-1)/2\rceil$ (restrict to $x_1=1$) and $\rho_2(\bone_{\{\abs x\equiv2\ (4)\}})\le\lfloor n/2\rfloor+1$ (that function is $(1+e_1)e_2$, and a quadratic form of symplectic rank $\le n$ is $\sum_{i\le\lfloor n/2\rfloor}u_iv_i+\ell$) remain true; they are consistent with the above because the two functions differ at the weights $6,10,\dots$, which is exactly the part the argument charges. The shadow is, however, no evidence about $\chi(D^n_k)$ in either direction: reducing an exact decomposition modulo $1+i$ gives $\chi\ge\rho_2$ only for decompositions whose coefficients (with the terms normalised to take values in $\{0,\pm1,\pm i\}$) are $(1+i)$-adically integral, and the decompositions of this paper, with coefficients $\tfrac12$ and $\tfrac14$, are not of that kind.
\end{remark}
```

(If the author prefers not to include a proof, keep the first display and the last two sentences, and cite the closure lemma. The proof above is self-contained and uses nothing from the rest of the paper.)

**(P2) Subsection title (l. 1525).** Replace
`\subsection{The \texorpdfstring{$\F_2$}{F2} shadow is capped at \texorpdfstring{$n/2$}{n/2} at every layer}`
by
`\subsection{The \texorpdfstring{$\F_2$}{F2} derivative recursion is capped at \texorpdfstring{$n/2$}{n/2} at every layer}`.

**(P3) After Thm F2cap's parenthetical check (end of l. 1539), add:** "The cap is a property of the recursion, not of $\rho_2$: by Remark~\ref{rem:noevidence}, $\rho_2(\bone_{\Lambda_k})=\tilde\Theta_k(n^k)$."

**(P4) Introduction (l. 150).** Replace "And the $\F_2$ shadow, exactly tight for $W_n$, is capped at $n/2$ at every layer, by an explicit $n/2$-dimensional space of directions annihilating $\bone_{\Lambda_k}$." by:

"And the derivative recursion for the $\F_2$ shadow, exactly tight for $W_n$, is capped at $n/2$ at every layer, by an explicit $n/2$-dimensional space of directions annihilating $\bone_{\Lambda_k}$; the shadow itself is not capped, $\rho_2(\bone_{\Lambda_k})=\tilde\Theta_k(n^k)$, by a one-shot duality argument, but it bounds only decompositions with $(1+i)$-adically integral coefficients."

**(P5) sec:unified (l. 1549), optional.** Replace "and the $\F_2$ cap" by "and the $\F_2$ recursion cap".

I read the paper only at l. 120-170, 1400-1620 and 1840-1952 (as instructed, by chunks). The open-problems section does not mention the $\rho_2$ conjecture. Other mentions of "the $\F_2$ shadow" elsewhere (e.g. a table of barriers) should get the same "recursion" wording if they exist.

## 6. Other checks

### 6.1 The junk reformulation
- $\frac14\sum_{j\in\mathbb Z_4}i^{-5j}i^{j\lvert x\rvert}=\mathbf 1[\lvert x\rvert\equiv5\equiv1\ (4)]$.
- Each $i^{j\lvert x\rvert}=\prod_mi^{jx_m}$ is a product of the single-qubit stabilizer states $(1,i^j)$.
- The weights $\equiv1\ (4)$ are $1,5,9,\dots$, so $\mathbf 1_{\{\equiv1\ (4)\}}=\mathbf 1_{\Lambda_1}+\mathbf 1_{\Lambda_5}+J$.
- Both directions follow from subadditivity: $\chi(J)\le4+\chi(\mathbf 1_{\Lambda_1})+\chi(D^n_5)$ and $\chi(D^n_5)\le4+\chi(\mathbf 1_{\Lambda_1})+\chi(J)$.

**Correct.** Since $\chi(\mathbf 1_{\Lambda_1})=\chi(W_n)=\lceil n/2\rceil$ (LabibW), the constant improves to $\lceil n/2\rceil+4$.

### 6.2 The §4 test table
- Mod-4 sieve row: $n\le8$ at $k=5$ with $a_N+12\ge18>n$. **Correct.**
- Subcube sieve row: $12$ pieces, $\binom85=56$ points; the weights $\equiv1\ (4)$ in $[0,8]$ are $1,5$. **Correct.** "$(12/56+o(1))N$" needs an (asymptotic) $S(5,8,n)$ packing plus leftovers, which is standard.
- Global sieve row: depth $4$ ($v(\frac14)=-4$), and $T\ge a_N+16.5$ suffices. **Correct.**
- Kerdock/gadget row: for pieces on a $d$-flat $\Phi$ missing $U$, the sharp form of Thm 10.1(3) gives $\nu(y)\ge d-a$, not $d+1-a$. With $\Phi$ of codimension $c=n-d$, 10.1(3) as stated gives only $T+1-c-a$. Cosmetic.
- The other rows: **Correct.**

## 7. New statements (labelled)

**Lemma 11.1 (webs over $R$). Proved.** Define $\mathcal W^R_T$ as $\mathcal W_T$ with $g\in R^H$. Then:
- $\nu_T$ is the same for $\mathcal W_T$ and $\mathcal W^R_T$;
- Thm 10.1, Cor 10.2 and Remark 10.2a hold verbatim for $\mathcal W^R_T$;
- $\varpi^{e^\ast_T}g^\ast\in\mathcal W^R_T$ for an optimal solution $g^\ast$.

*Proof.* Any $G\in\mathcal W^R_T$ becomes an element of $\mathcal W_T$ after multiplying by an odd integer, which does not change any valuation. The proofs of 10.1-10.2a use only valuations. $\square$

**Lemma 11.2 (one-block depth bound with kernels). Proved.** Let a component of the off-$U$ system have $\mathbb Q(i)$-rank $\rho$ and multiplicity $\le K$. Then its minimal depth is $\le\min_{X,C'}v(\det E[X,C'])\le\rho\log_2K$, the minimum over nonsingular $\rho\times\rho$ minors. (Proof in §2.3; this is the corrected form of 10's "Prop 10.4 with one block".)

**Proposition 11.3 (shadow bound for 2-integral decompositions). Proved.** Every exact decomposition $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ ($\tau_l$ $\mu_4$-valued Clifford phases) with all $b_l\in R$ has
$$\#\{l:v(b_l)=0,\ \dim A_l\le a_N+k\}\ \ge\ N/D_k(a_N+k).$$
*Proof.* Reduce mod $\varpi$ (§4.3) to an $\F_2$ representation by the $A_l$ with $v(b_l)=0$, and apply §4.2, which charges only the pieces of dimension $\le a_N+k$. $\square$

It is contained in 04 Thm 4.2 with $e=0$, which needs even less (only the high coefficients are restricted). It is recorded only because it is the precise sense in which the shadow bounds $\chi$.

## 8. Hand-back

**Verdicts.** No Wrong, no Gap.
- **Correct:**
  - Thm 10.1 (all three rates) and Cor 10.2, including the claim "$(1-o(1))N$ deep points at every $T\le n^{3/5-\epsilon'}$, $\epsilon'>\epsilon/5$";
  - Remark 10.2a;
  - every vacuity in the dictionary (X1-X4, rooting, doubling, GPC/ladder);
  - Props 10.3, 10.4, 10.5, Cor 10.6;
  - Prop 10.7 (all claims re-checked: flats, Clifford, high, multiplicity 3, independent, unique, depth exactly $2L$);
  - Prop 10.7b, Prop 10.9, Prop 10.12;
  - **Thm 10.13**;
  - the junk reformulation.
- **Correct after fix:**
  - Lemma 10.0(b): odd denominators; use $R$-webs, Lemma 11.1;
  - "03 Cor 4.4/4.5 exact form": one block needs a column basis, Lemma 11.2;
  - Prop 10.7 consequence 3: depth $\ge2L-v(b)$;
  - Prop 10.8: $M$-dependence explicit, no shell in Lemma 5.1's count;
  - Prop 10.11(2): wording.
- **Sketch as labelled:** Remark 10.10, the small-cell caveat, the multi-level class after 10.11.
- **Cosmetic:** the $\rho_2$ symbol clash in Prop 10.5; the Kerdock row of §4 ($d-a$); "depth up to $\frac12n^{3/5-\epsilon}$" after 10.9.

**Thm 10.13 and the paper (high priority).**
- The paper's $\rho_2$ is exactly 10's: the least number of affine indicators summing to $f$ over $\F_2$.
- Thm 10.13 is Correct: it is 02 Lemma 2.2 applied to the odd cover of the high flats. It **refutes** the conjecture $\rho_2(\bone_{\Lambda_2})=\Theta(n)$ in rem:noevidence ($\rho_2\ge(1-o(1))n^2/(4\log_2^2n)$, for all $n$) and the sentence that the shadow "points against" a quadratic $\chi(D^n_2)$.
- Thm F2cap itself is correct: it caps the derivative recursion. But the subsection title and the intro sentence (l. 150) say "the $\F_2$ shadow is capped at $n/2$", which is false as worded.
- $\rho_2$ lower-bounds $\chi$ **only** for decompositions with all coefficients $\varpi$-integral (Prop 11.3). There is no general inequality, and the paper never claims one. So the corrected remark must not swing to "the shadow is evidence for a quadratic $\chi$".
- Exact replacement texts are in §5: (P1) the remark, with a self-contained proof; (P2) the subsection title; (P3) a sentence after Thm F2cap; (P4) the intro sentence; (P5, optional) sec:unified. **The paper was not edited.**

**New statements.** Lemma 11.1 (webs over $R$), Lemma 11.2 (one-block depth with kernels), Prop 11.3 (the precise sense of $\chi\ge\rho_2$). All Proved, all small.

**Best exponent at $k=5$.** Unchanged from 10: exact-rank classes only.
- $\Omega((n/\log n)^5)$ for depth $O(1)$: multiplicity $\le2$ off $U$; private-root peelings; $\F_2$-independent restricted incidence.
- $n^{2+5\epsilon}$ for depth $\le\frac25(T-5\log_2n)-3$ at some $T\le n^{3/5-\epsilon}$.

Nothing is unconditional, so nothing transfers to $\ket T$.

**Next step.**
1. Relay (P1)-(P4) to the paper's author.
2. The residual after route 10 is exactly $\mathrm{Deep}_T$ (pointwise), and the deep chain shows depth alone is cheap. An exchange/optimality lemma (10's Next 2) is the right target.
3. 10's numeric item 3 (depth of known optimal decompositions) needs the user's OK for computation.

**Needs from other routes.** None for this referee report.
