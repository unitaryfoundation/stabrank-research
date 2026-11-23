# Round 59, referee 16: line 09 (imitation rank)

Status: DONE. Every proof re-derived by hand. No Bash, no code, no numerics beyond hand arithmetic, nothing 2-adic, nothing NORM-BASED.
- **Correct:** S38940, S38941, S38942, S38943, S38944, S38945, S38947, S38948.
- **Correct with fixes:** S38946. The Statement is right. The title, the Description and the hand-back read the Proposition 6 *certificate* $2^{q+1}$ as the *rank* of the family ("Cayley colourings force rank $\ge\sqrt m$", "capped at rank $\sqrt m$"). Only the certificate is bounded below.
- No Statement is wrong, and there is no Gap. No new cards; ids S39190–S39219 unused.
- **Headline confirmed:** $\iota_5(m)>\frac14\log_2\log_2m-2$ (S38945).
  - The chain S38943 → S38944 → S38945 is right, including every pigeonhole step and the final arithmetic.
  - The bound beats the trivial $\iota_5(m)\ge3$ ($m\ge5$, from S0030) only for $m\ge2^{2^{20}}$.
- CG conclusions confirmed:
  - CG$_{r_0}$ is false for $r_0\le2$.
  - For $r_0\ge3$, TG$_3\Rightarrow$CG$_{r_0}\Rightarrow$TG$'$.
  - Product imitators cost $\ge2\chi(\Psi)$; this needs $\delta<1$.

## 0 Inputs read

- Round 59: `00-brief-wave2.md`, `00-brief.md`, `README.md`; `09-imitation-rank.md` in full; all nine cards in `cards-09/` in full.
- `08-referee-02.md` in full (R1–R4 re-derived where they are used below). `02-entangled-regime.md` lines 60–126 (S38645 Lemma 6, the CG definition and the S38646 restatement checks).
- Ledger: `INDEX.md` lines 1–42 (row S0030); `ledger/cards/S0030-chi-W-exact.md` ($\chi(W_n)=\lceil n/2\rceil$, refereed, Lean-proved); `ledger/TEMPLATE.md`.
- Not opened: S38190, S38191, S0350 (used as stated in the briefs and in referee 08). Private folders untouched.

## 1 Checks

### 1.0 Stabilizer functions (route §1.0), re-derived

**The form.** Parametrize the affine support $A$ by an information set $P$, so that $y=x_P$ and $|P|=\dim A$. In these coordinates the Dehaene–De Moor phase $i^{l(y)}(-1)^{q(y)}$ is $i^{\sum c_ky_k+2\sum d_{kk'}y_ky_{k'}}$ up to a constant:
- $i^{\oplus z}=i^{\sum z-2\sum_{k<k'}z_kz_{k'}}$;
- $(-1)^{q}=i^{2q}$, where only the parity of the coefficients of $2q$ matters mod 4.

So $s=\kappa\mathbf 1_Ai^{Q}$ with $Q$ supported on $P$. This is of the stated form.

**Converse.** Substitute $x_a=c_a\oplus\bigoplus_kG_{ak}y_k$ and expand. The same identity gives a $\mathbb Z_4$-quadratic in $y$, and $2(\oplus)(\oplus)\equiv2(\sum)(\sum)$ mod 4. Every such function is $S$- and $CZ$-gates applied to $|{+}\rangle^{\otimes d}$, placed on $A$ by CNOTs and $X$.

**Products.** $\mathbf 1_A i^Q\cdot\mathbf 1_{A'}i^{Q'}=\mathbf 1_{A\cap A'}i^{Q+Q'}$, so $\chi(fg)\le\chi(f)\chi(g)$.

**Membership.** $1_S\in A=\{Hx=u\}$ iff $\sum_Sh_a=u$.

$f_4=\frac12(o_m-i\sum_{\rm odd}i^{|x|}|x\rangle)$: the bracket is $1-i\cdot i=2$ at $|x|\equiv1$ and $1-i(-i)=0$ at $|x|\equiv3$. ✓

### 1.1 S38940 (definition): Correct

- Well posed: $W_m$ is an $r$-imitator, so the minimum is over a nonempty set and is at most $\lceil m/2\rceil$.
- An imitator is nonzero, since $W_m(e_1)=1$, so $\iota_r\ge1$.
- The values listed in the Description are those re-derived in §1.2 and §1.6.
- Minor: $\iota_3=\iota_4=2$ already holds for $m\ge3$ ($\iota_4(3)=\lceil3/2\rceil$).

### 1.2 S38941 (basic properties): Correct

(a) More constraints give a larger minimum. For $m'\le m$, $\langle0|_{[m]\setminus I}$ maps stabilizer states to stabilizer states or $0$, and $\langle x|_I\langle0|\varphi=\varphi(x,0)=W_I(x)$ for $|x|\le r$. ✓

(b) Take $x=(x_1,x_2)\in B_r$. Then $\varphi(x)=\varphi_1(x_1)[x_2=0]+[x_1=0]\varphi_2(x_2)$.
- If $x_2=0$: $\varphi(x)=W(x_1)+[x_1=0]\cdot W(0)=W(x_1)$, using $|0|=0\le r$.
- If $x_1=0$: symmetric.
- If both are nonzero: both terms vanish, and $|x|\ge2$ gives $W(x)=0$. ✓

(c) $o_m$ is $\mathbf 1_O$ for the odd coset $O$, an affine subspace. It vanishes at weights $0$ and $2$ and equals $1$ on units. Every imitator is nonzero. ✓

(d) For $m\le r$ the constraint covers all of $\mathbb F_2^m$, and S0030 applies. For $m>r$, (a) gives $\iota_r(m)\ge\iota_r(r)=\lceil r/2\rceil$. ✓

Description, "$\iota_r(m)\le cm+n$": write $m=qn+s$ with $0\le s<n$. Then $\iota_r(m)\le q\,\iota_r(n)+\iota_r(s)\le cm+\lceil s/2\rceil\le cm+n$. ✓

### 1.3 S38942 (sandwich): Correct

**Upper bounds.**
- $\Theta=\varphi\otimes\Psi$ is spanned by the $\le\iota_r\chi(\Psi)$ products $s_i\otimes p_l$, and $\langle x|_C\Theta=\varphi(x)\Psi$.
- $\Theta=W_m\otimes\Psi$ itself qualifies. ✓

**$\rho_r\ge\iota_r$.**
- Stabilizer states span, so some stabilizer $\sigma$ on $R$ has $\langle\sigma|\Psi\rangle\ne0$.
- $(I\otimes\langle\sigma|)t$ is a stabilizer state or $0$ (partial contraction with a stabilizer bra).
- $\langle x|(I\otimes\langle\sigma|)\Theta=W_m(x)\langle\sigma|\Psi\rangle$ for $|x|\le r$.
- This part needs no $m\ge r$. ✓

**$\rho_r\ge\chi(W_r\otimes\Psi)$ (R1).** Take $|I|=r$ and $R_I=\langle0|_{C\setminus I}$. Then $\langle x|_IR_I\Theta=W_m(x,0)\Psi=W_r(x)\Psi$ for *all* $x\in\mathbb F_2^I$, so $R_I\Theta=W_r\otimes\Psi$ exactly. ✓

**$\rho_r\ge\chi(\Psi)$.** Apply $\langle e_1|_C$. ✓

**Particular cases.**
- $\rho_{1,2}=\chi(\Psi)$: both sides are $\chi(\Psi)$.
- $\rho_4\le2\chi(\Psi)$ ($m\ge3$ suffices).
- $\rho_r(m;|0\rangle)=\iota_r(m)$: both sides are $\iota_r(m)$. ✓

**Description (ii), precision.** "$\iota_r\ge2>1+\delta$" needs $\delta<1$.
- For $\delta>1$ and $r_0\in\{3,4\}$: $\rho_{r_0}\le2\chi(\Psi)<(1+\delta)\chi(\Psi)$. So CG$_3$ and CG$_4$ would then be *false* wherever the cap $m^{2+\epsilon}$ does not bind.
- Harmless, since CG is existential in $\delta$. It should be said (Fix 1).

### 1.4 S38943 (mod-4 normal form): Correct

**Support step, case $D<N^{5/6}$.**
- Some column value $v$ occurs $\ge N/D>N^{1/6}$ times.
- On those coordinates, $\sum_Sh_a=|S|v=v$ for odd $|S|$. So units and 5-sets lie in $A_j$ together (if $v=u_j$) or not at all.
- Both properties pass to subsets. ✓

**Support step, case $D\ge N^{5/6}$.** Keep one coordinate per column value, giving $D$ candidates with distinct columns.
- *Induction.* Suppose $P$ has no $S\subseteq P$, $1\le|S|\le5$, with $\sum_Sh=u$. A new $a$ avoiding the values $u+\sum_{S'}h$ ($S'\subseteq P$, $|S'|\le4$, $S'=\emptyset$ included) keeps the property, since a bad $S\ni a$ is $S'\cup\{a\}$.
- *Count.* There are $\sum_{i\le4}\binom pi\le\sum_i\binom4ip^i=(p+1)^4$ forbidden values. Each excludes at most one candidate, because the columns are distinct.
- *Feasibility.* A choice exists if $D>p+(p+1)^4$. For $p\le l-1$ this follows from $D\ge2l^5$, because $2l^5\ge l^5+l^4\ge l+l^4>(l-1)+l^4$.
- So $l=\lfloor(D/2)^{1/5}\rfloor\ge\lfloor N^{1/6}2^{-1/5}\rfloor$. ✓

**Size per step.** For $N\ge2^6$, $z=N^{1/6}2^{-1/5}\ge2^{4/5}>1$ and $\lfloor z\rfloor\ge z/2$. So $\log_2|Y'|\ge\frac16\log_2N-1.2$, slightly better than the claimed $-2$. ✓

**Iteration.** Put $\ell_j=\log_2|Y_j|$. Then $\ell_k\ge L/6^k-2\sum_{i<k}6^{-i}>L/6^k-2.4$.
- The pigeonhole on $(\lambda^j_a)_j\in\mathbb Z_4^k$ costs $2k$ bits. Total: $\ge L/6^k-2k-3$. ✓
- *Hypothesis $N\ge2^6$ at every step.* If the right-hand side is positive, then $L/6^k>5$. So for every step $j\le k$ we have $\ell_{j-1}\ge30-2.4>6$. ✓

**Edge case (cosmetic).** When $L/6^k-2k-3\le0$, the claim still needs $|I|\ge1$. The procedure as written can return $\emptyset$ at $N=1$: case 2 with $D=1$ and $h_a=u_j$.
- Any single coordinate works instead: each term is live or dead on it, and there are no 5-sets.
- Theorem 5 never uses this regime (Fix 2).

**Values.** For a live term, $e_a\in A_j$ and $1_S\in A_j$. With $\lambda^j_a\equiv\lambda_j$ on $I$:
- $Q_j(e_a)=\lambda_j$;
- $Q_j(1_S)=5\lambda_j+2e(\beta^j[S])\equiv\lambda_j+2e(\beta^j[S])\pmod4$.

So $s_j(1_S)=(-1)^{e(\beta^j[S])}\kappa_ji^{\lambda_j}$, with $\nu_j=\kappa_ji^{\lambda_j}\ne0$. Dead terms vanish at units and 5-sets by construction. ✓

$\beta^j$ refers to the chosen representation of $s_j$; the Statement fixes one. That is consistent, since any choice works.

**$k=1$ by hand, against the lemma.**
- Take $s=\mathbf 1_O(-1)^{e(G[x])}$ on $m=6$ with $G=K_{1,3}\sqcup K_2$. It is live on all of $[6]$: $s(e_a)=1$, and $s(1_S)=(-1)^{4-\deg v}=-1$ for $S=[6]\setminus v$.
- This matches the live clause exactly.

### 1.5 S38944 (zero-sum 5-cliques): Correct

**Chase.**
- $Y_{i-1}\setminus v_i$ splits into at most $2^k$ classes, so $|Y_i|\ge(|Y_{i-1}|-1)/2^k\ge|Y_{i-1}|/2^{k+1}$ iff $|Y_{i-1}|\ge2$.
- With $N\ge2^{(k+1)t}$, induction gives $|Y_{i-1}|\ge2^{(k+1)(t-i+1)}\ge2$ for $i\le t$, so $v_t$ exists.
- $v_l\in Y_i$ for $l>i$, hence $\chi(v_iv_l)=\gamma_i$. ✓

**Sum.** In the 5-set $i_1<\dots<i_5$, the smaller endpoints $i_1,i_2,i_3,i_4$ occur in $4,3,2,1$ edges. So $\sigma=\gamma_{i_2}+\gamma_{i_4}$ over $\mathbb F_2$. ✓

**Pigeonhole.** $\gamma_2,\dots,\gamma_{t-1}$ are $2^{k+1}+1$ values in $2^k$ colours, so some colour occurs $\ge3$ times. Take $1<i_2<i_3<i_4<t$ as its occurrences, with $i_2\ge2$ and $i_4\le t-1$. ✓
- Two equal colours at distance $\ge2$ suffice; that is exactly what the lower bound avoids.
- $N\ge2^{(k+1)(t-1)}$ already suffices: only $Y_{t-1}\ne\emptyset$ is needed. This is a free improvement of the exponent from $2^{k+1}+3$ to $2^{k+1}+2$; not a fix.

**Lower bound.**
- $\chi(il)=\gamma_{\min(i,l)}$, with $\gamma_2..\gamma_{N-1}$ the sequence $c_1c_1c_2c_2\dots$ of length $2^{k+1}$.
- Every 5-set has $i_4\ge i_2+2$, and equal colours sit only at adjacent positions. So $\gamma_{i_2}\ne\gamma_{i_4}$. ✓

**$k=1$.**
- $\sum_S e(G[S])=\binom53e(G)=10e(G)$ is even. So the number of odd 5-sets among the 21 of $[7]$ is even, and some 5-set is even (zero-sum). ✓
- $K_{1,3}\sqcup K_2$: $e(G-v)=4-\deg v\in\{1,3\}$, odd for every $v$. ✓ So $\mathrm{ZS}(1)=6=2^{2}+2$.

ZS is monotone in $k$ (embed $\mathbb F_2^{k'}\subseteq\mathbb F_2^k$), and $\mathrm{ZS}(0)=4$. S38945 needs the monotonicity when fewer than $k$ terms are live; the route leaves it implicit.

### 1.6 S38945 (log log bound): Correct

**Proof chain.**
- Write $\varphi=\sum_{j\le k}c_js_j$ with $k=\chi(\varphi)\ge1$; $\varphi\ne0$ because $\alpha\ne\beta$. Take $I$ from S38943.
- For $a\in I$: $\varphi(e_a)=\sum_{\rm live}c_j\nu_j$. For a 5-set $S\subseteq I$: $\varphi(1_S)=\sum_{\rm live}c_j\nu_j(-1)^{e(\beta^j[S])}$. Dead terms contribute $0$ to both.
- If $\sigma_\chi(S)=0$, every live parity is even, so $\varphi(1_S)=\varphi(e_a)$, i.e. $\beta=\alpha$. Contradiction.
- So the colouring of $K_{|I|}$ in $\mathbb F_2^{k_{\rm live}}\subseteq\mathbb F_2^k$ is zero-sum free, and $|I|\le\mathrm{ZS}(k)$ by monotonicity. If $|I|\le4$ this is trivial. ✓

**Arithmetic.**
1. $L/6^k-2k-3\le\log_2|I|<(k+1)(2^{k+1}+3)$. (If the left side is $\le0$, the inequality is trivial.)
2. $2k+3\le3(k+1)$, so $L<6^k(k+1)(2^{k+1}+6)$.
3. $2^{k+1}+6\le2^{k+3}$ iff $3\cdot2^{k+1}\ge6$, true for $k\ge0$. So $L<8(k+1)12^k$. ✓
4. If $k\le\frac14\log_2L-2$, then $L\ge2^{4k+8}=256\cdot16^k$.
5. $256\cdot16^k\ge8(k+1)12^k$ iff $32(4/3)^k\ge k+1$, true for all $k\ge0$ since $(4/3)^k\ge1+k/3$. Contradiction. ✓

**Small cases by hand.**
- *W-imitator, $k=1$.* $s(e_a)=1$ for all $a$ forces $A\supseteq\mathrm{aff}\{e_a\}=O$, so $s(1_S)\ne0$ at every 5-set. Impossible for every $m\ge5$.
  - More generally, $\iota_5(m)\ge\iota_5(5)=\chi(W_5)=3$ for $m\ge5$ (S0030, S38941).
  - **The theorem's bound exceeds this trivial $3$ only when $\log_2\log_2m>20$.** It is an asymptotic statement and says nothing at moderate $m$ (Fix 3).
- *General $\alpha\ne\beta$, $k=1$: the threshold is exactly $\mathrm{ZS}(1)=6$.*
  - If $\alpha\ne0$: as above, $A\supseteq O$, $\lambda_a$ is constant, and $s(1_S)=\alpha(-1)^{e(\beta[S])}$. So $\beta=-\alpha$ and every 5-set is odd, which forces $m\le6$. Realized at $m=6$ by $\mathbf 1_O(-1)^{e(G[x])}$ (§1.4).
  - If $\alpha=0$: all 5-sets lie in $A$. For $m\ge6$, $\sum_{a\ne b}(1+e_a)=e_b$ (5 summands, an affine combination), so $e_b\in A$. Contradiction. At $m=5$, $|11111\rangle$ works.
  - So rank 1 is possible iff $m\le6$, consistent with the theorem.
- *General, $k=2$, on $I$.* Put $x_j=c_j\nu_j$; the 5-set value is $x_1(-1)^{p_1}+x_2(-1)^{p_2}$.
  - If $x_1\ne\pm x_2$, the four values are distinct, so the pattern $p(S)\ne(0,0)$ is constant on $I$.
  - If $x_1=\pm x_2$, the admissible patterns are $\{(1,0),(0,1)\}$ or a single pattern.
  - Either way some graph ($\beta^1$, $\beta^2$ or $\beta^1\oplus\beta^2$) makes every 5-set odd. So $|I|\le6$, and S38943 gives $\log_2m\le36(7+\log_26)<350$.
  - The theorem gives $\log_2m<8\cdot3\cdot144=3456$. Consistent and looser.

**Remark (no fix).** The $k=2$ case shows that "constant value on 5-sets" is much stronger than "zero-sum free". The proof uses only $\varphi(1_S)\ne\varphi(e_a)$. A sharper edge lemma (patterns $p(S)$ confined to a level set of $p\mapsto\sum_jx_j(-1)^{p_j}$ avoiding $\sum_jx_j$) could only improve Lemma 4's part of the loss; the $6^{-k}$ support loss stays.

**Route Remarks.**
- Remark 2, first bullet ✓: all terms live on $[m]$, $|I|\ge m/4^k$, and $\log_2m\le2k+(k+1)(2^{k+1}+3)$.
- Remark 2, second bullet ✓: with $\beta^j=0$ in *some* representation, each $\lambda$-class has $\le4$ points, so $m\le4^{k+1}$.
- Remark 3 is right in a sharper form. Let $\gamma(m)=\min\chi(g)$ over $g$ with $g=1$ on units and $g=0$ on 5-sets.
  - $f_4\cdot g$ is a 5-imitator: $f_4$ zeroes weights $0,2,3,4$ and is $1$ at weights $1,5$.
  - So $\gamma(m)\le\iota_5(m)\le2\gamma(m)$. This is the precise meaning of "weights 2,3,4 enter only through $\iota_4=2$" (Fix 4).
- Remark 1's phrase "one logarithm more than $\log\log$" is garbled. R4's rate is the inverse of a 5-uniform Ramsey function (several iterated logarithms); S38945 gets $\log\log$.

### 1.7 S38946 (constructions, Cayley cap): Correct with fixes

**(a), PROVED, re-derived.**
- $[\sigma=0]=2^{-q}\sum_w(-1)^{\langle w,\sigma\rangle}$, and $\langle w,\sigma_\chi(x)\rangle=\sum_{a<b}x_ax_b\langle w,\chi(ab)\rangle=e(G_w[x])$ mod 2. Each summand is a graph-state phase on the full cube.
- $\chi(f_4)\le2$ (§1.0). Products multiply ranks, so $\chi(\varphi_\chi)\le2^{q+1}$.
- Values: weight 0 and weights $2,3,4$ give $0$ through $f_4$. Units give $1\cdot[0=0]=1$. 5-sets give $f_4\cdot[\sigma_\chi(S)=0]=1\cdot0=0$, by zero-sum freeness.
- Restrict a colouring of $K_{\mathrm{ZS}(q)}$ to $m$ vertices to get $\iota_5(m)\le2^{q+1}$ whenever $\mathrm{ZS}(q)\ge m$. ✓

**(b), PROVED, re-derived.**
- *The 5-set.* $\{0,u,v,w,z\}$ with $z=u+v+w$ has five distinct points iff $u,v,w$ are distinct and nonzero and $z\ne0$.
- *Its sum.* The ten edges carry $g(u),g(v),g(w),g(z)$ and $g(u+v),g(u+w),g(v+w)$, each of the last three twice: $u+z=v+w$, $v+z=u+w$, $w+z=u+v$. So $\sigma=g(u)+g(v)+g(w)+g(z)$. ✓
- *Energy.* Take a colour class $X$ with $|X|\ge(2^n-1)2^{-q}$. Its additive energy is $\sum_sr(s)^2\ge|X|^4/2^n$ (Cauchy–Schwarz).
- *Degenerate solutions.* Over $\mathbb F_2$, $x_1=x_2$ forces $x_3=x_4$, so these are the three pairings, at most $3|X|^2$.
- *Conclusion.* A solution with four distinct entries exists once $|X|^2>3\cdot2^n$. At $n=2q+3$, $|X|\ge2^{q+3}$ (integrality, $q\ge1$; for $q=0$, $|X|=7$), so $|X|^2\ge8\cdot2^n$. That solution gives five distinct points with $\sigma=4g=0$.
- *Larger $n$.* Restricting to a subspace $\mathbb F_2^{2q+3}$ gives a Cayley colouring again. So $n\le2q+2$. ✓

**Fix (overclaim in title, Description and hand-back).**
- Proved: the *certificate* $2^{q+1}$ of (a) satisfies $2^{q+1}\ge2^{n/2}=\sqrt m$ for Cayley colourings.
- Not proved: that $\chi(\varphi_\chi)\ge\sqrt m$. The only proved lower bound on $\chi(\varphi_\chi)$ is $\iota_5(m)$.
- Places to reword (Fix 5):
  - the file name "Cayley colourings are capped at rank sqrt m", which reads like an upper bound;
  - the title "this family built from them has rank at least sqrt(m)";
  - the hand-back "Cayley colourings force rank $\ge\sqrt m$";
  - S38947 and S38948, which say "give rank $\gtrsim\sqrt m$" and "have rank $\ge m^{1/C}$".
- The Statement says only $n\le2q+2$ and is right, so no new card is needed.

**What is PROVED and what is SKETCH in §1.5.**
- PROVED: (a), (b), and the end-homogeneous reading (certificate $2^{q+1}=m-2>\lceil m/2\rceil$).
- Heuristic (no label in the route): "random colourings: rank $\approx m^5$". That is the first-moment count. Deleting one vertex per zero-sum 5-set gives $m\approx2^{q/4}$, so the certificate is $\approx m^4$. Still polynomial; the conclusion stands.
- SKETCH, checked in outline:
  1. *Hash products.* The recursion $\iota_5(m)\le2\prod\iota_5(n_i)$ is right: $\psi\circ M$ keeps rank, and the image of a 5-set has odd weight $1$, $3$ or $5$. The survival criterion (one odd row, one odd column) is right. Precision: two coordinates with equal $(\pi_1,\pi_2)$ give a *multigraph*, and five parallel edges, or a 3-path plus a disjoint double edge, also survive. Erdős–Gallai on the simple graph plus multiplicity $\le4$ still gives $m\le8(n_1+n_2)$, so "$m=O(n)$" stands.
  2. *Block measures.* The Gram identity is right: $(U^\top\mathrm{diag}(c)U)_{PP'}=\sum_{T\supseteq P\cup P'}c_T=[P=P']$. A class of size $\ge5$ is impossible (a 5-set inside it would make $\sum_{T\supseteq P}c_T=0$, contradicting the unit condition), so $m\le4N$. Classes of size $1$ and $2$ are not covered; this is correctly SKETCH.
  3. *Product colourings.* The trie $(1,2,2)$ cancellation checks: cross-group multiplicities are $2,2,4$, and the two internal edges have the same colour. The cap ("needs $\approx\log m$ bits") is SKETCH, as labelled.
- "No imitator of rank $o(m)$ is known" is a report, not a claim.

### 1.8 CG conclusions and weight readings

**CG$_{r_0}$ is false for $r_0\le2$ (PROVED).**
- $j=1$ lies in the window for every $m\ge2$.
- $\rho_2(m;W_m)=\chi(W_m)=\lceil m/2\rceil<\min\{(1+\delta)\lceil m/2\rceil,m^{2+\epsilon}\}$ for every $\delta>0$ and $m\ge2$.
- $\rho_1\le\rho_2$, so $r_0=1$ fails too. ✓

**CG$_{r_0}$ for $r_0\ge3$: the sandwich TG$_3\Rightarrow$CG$_{r_0}\Rightarrow$TG$'$ (PROVED).**
- For $m\ge r_0$: $\rho_{r_0}(m;\Psi)\ge\chi(W_{r_0}\otimes\Psi)\ge\chi(W_3\otimes\Psi)$, by R1 and restriction.
- For $3\le m<r_0$: $\rho_{r_0}=\chi(W_m\otimes\Psi)\ge\chi(W_3\otimes\Psi)$.
- CG$\Rightarrow$TG$'$ is S38647 (referee 08: Correct). ✓
- "Viable" means exactly this: CG$_{r_0}$ is implied by an open, conjectured statement (TG$_3$; at $j=1$ it is $\lambda(3)>\frac12$). No imitation-rank fact can refute it unless it refutes TG$_3$.

**Not vacuous (PROVED, precision).** CG never follows from the imitation-rank lower bound, because $\iota_r(m)\le\lceil m/2\rceil=\chi(W_m)\le\chi(W_m^{\otimes j})$ for every $j\ge1$.
- The route's reason "$\chi(\Psi)\approx m^2\gg\log\log m$" is loose: at $j=1$, $\chi(\Psi)=\lceil m/2\rceil$.
- The comparison with $\lceil m/2\rceil$ is the right one (Fix 6).

**"An $O(1)$-rank imitator times an optimal $\Psi$-decomposition costs $\ge2\chi(\Psi)$" (PROVED).**
- For $r\ge3$ and $m\ge3$, every $r$-imitator has rank $\ge\iota_r\ge2$. For $r\ge5$ and $m\ge5$ it has rank $\ge3$.
- Products of distinct rays are distinct rays, so the product set has $\chi(\varphi)\chi(\Psi)$ elements.
- This exceeds $(1+\delta)\chi(\Psi)$ iff $\delta<\chi(\varphi)-1$. So "never refutes CG" needs $\delta<1$ (Fix 1).
- It is a statement about this construction only. Entangled $\rho_r$-families are the open part, as §1.7 of the route says.

**"Weights $\le2k+1$ suffice for rank $\le k$" (PROVED for $m\ge2k+1$).**
- $\iota_{2k+1}(m)\ge\lceil(2k+1)/2\rceil=k+1$.
- The hand-back says "for every $m$". That is false for $m\le2k$, where $W_m$ itself has rank $\lceil m/2\rceil\le k$. The route body has the right range (Fix 7).

**"Weight 5 suffices for rank $\le k$ once $m\ge2^{2^{4k+8}}$" (PROVED).**
- $\log_2\log_2m\ge4k+8$ gives $\frac14\log_2\log_2m-2\ge k$, so every 5-imitator has rank $\ge k+1$.
- Only weights $1$ and $5$ are read. ✓

**The other two readings.**
- "Weights $\le4$ never suffice for $k\ge2$": $f_4$ for $m\ge3$, and $W_m$ itself for $m\le2$. ✓
- "Weights $\le2$ never suffice for $k\ge1$": $o_m$. ✓

**§1.8 table.**
- The caps $1$, $2$, $\iota_r(m)$ are right as caps: $\rho_r\le\iota_r\chi(\Psi)$ for every $\Psi$.
- The meta-claim "an argument whose maps factor through $\Pi_{B_r}$ proves its bound for $\rho_r$" is referee 08's correct form (its §1.2). It covers arguments that use the relations $\sum c_tFt=F\Phi$ ($F\in\mathfrak M_r$), admissibility and minimality of $|T|$.

**Wording fixes (Fix 8).**
1. "For TG$'$ the minimal weight range is $0..3$" should read: "weights $\le2$ provably cannot give growth; weights $\le3$ are not excluded (CG$_3\Leftarrow$TG$_3$)". Nothing proves that weights $\le3$ suffice.
2. "Quantitatively it is invisible in the window unless $\iota_5(m)$ is polynomial" is a reading, not a theorem, and should be labelled so.
   - The per-block cap $\iota_5(m)\ge3$ already exceeds the factor $1+\delta$ that TG$'$ needs.
   - What is small is only the proved *separation* scale ($\log\log m$) for single-block imitators.

**Route §1.7 "Entangled imitators (SKETCH)".**
- Its first sentence, $\rho_r(m;\Psi)\ge\iota_r(m)\to\infty$, is PROVED (S38942 with S38945).
- The rest is a reading: the $2^{jm}$ colour count. Fine as SKETCH.
- "Such a family would refute CG$_5$ and TG$_3$" is logically right, provided it works for every $\delta>0$ at infinitely many $m$.

### 1.9 S38947, S38948 (questions): Correct (well posed)

**S38947 (IR5).**
- Well posed. $\iota_5$ is nondecreasing in $m$ (S38941(a)), so "$\le(\log m)^C$ for infinitely many $m$" and "$\ge m^\epsilon$ for all large $m$" are exclusive. They are not exhaustive; the title says so ("or neither").
- Known range: the upper bound $\lceil m/2\rceil$ is $W_m$ itself. Add the trivial $\iota_5(m)\ge3$ for $m\ge5$, which dominates S38945 below $2^{2^{20}}$.
- Restatement checks:
  - (1) It is about single vectors, so neither TG$'$ nor CG implies it or follows from it.
  - (2) Not a witness target.
  - (3) The bearing claim, $\rho_5(m;\Psi)/\chi(\Psi)\le\iota_5(m)$, is S38942.
  - (4) Calibrated: exact for $r\le4$ and $r\ge m$.
  All ✓.
- Description: "families give rank $\gtrsim\sqrt m$ or $\ge m/2$" should say "certificates" (Fix 5).
- Equivalent form, useful for attacks (from §1.6): $\iota_5\asymp\gamma$ within a factor 2, where $\gamma$ only asks for $1$ on units and $0$ on 5-sets.

**S38948 (ZS).**
- Well posed. The two alternatives (single exponential for all $k$; double exponential for infinitely many $k$) are exclusive and not exhaustive.
- "Monochromatic $K_5$ is zero-sum" ✓ ($10c=0$). So $\mathrm{ZS}(k)<R(K_5;2^k)$, consistent with the doubly exponential upper bound.
- Consequences:
  - Yes $\Rightarrow$ odd-coset subfamily rank $\ge c\log m$ ✓ (from $m\le4^k\mathrm{ZS}(k)$).
  - Yes $\Rightarrow$ graph-phase "rank $\ge m^{1/C}$" is, again, a bound on the certificate only (Fix 5).
  - $\mathrm{ZS}(k)\ge2^{2^{ck}}$ for infinitely many $k$ $\Rightarrow$ $\iota_5(m)\le(\log m)^{O(1)}$ for infinitely many $m$, which answers S38947's second alternative. If it holds for all large $k$, then for all $m$: take the least $k$ with $2^{2^{ck}}\ge m$; the certificate is $\le4(\log_2m)^{1/c}$. ✓
- A Yes would not improve S38945's general rate beyond $\log\log m$. With $\mathrm{ZS}(k)\le2^{Ck}$ the arithmetic gives $L\le6^kO(k)$, i.e. $k\gtrsim\log_6\log_2m$: the support step dominates. The cards do not claim otherwise. ✓
- Restatement checks ✓. Literature status unchecked (no web), as the card says.

## 2 Verdicts

| card | verdict | note |
|---|---|---|
| S38940 definition $\iota_r(m)$ | **Correct** | well posed; $\iota_3=\iota_4=2$ already for $m\ge3$ |
| S38941 monotone, subadditive, small values | **Correct** | all four parts re-derived |
| S38942 sandwich | **Correct** | every bound re-derived; Description (ii) needs $\delta<1$ (Fix 1) |
| S38943 mod-4 normal form | **Correct** | greedy count, per-step size ($-1.2$ in fact), iteration, phase cancellation $5\equiv1$ all check; $|I|\ge1$ edge case cosmetic (Fix 2) |
| S38944 zero-sum 5-cliques | **Correct** | chase, $\gamma_{i_2}+\gamma_{i_4}$, pigeonhole, lower bound, $\mathrm{ZS}(1)=6$ all check; exponent improves free to $2^{k+1}+2$ |
| S38945 $\iota_5(m)>\frac14\log_2\log_2m-2$ | **Correct** | chain and arithmetic check; $k=1$ threshold exactly $\mathrm{ZS}(1)=6$; $k=2$ on $I$ gives $|I|\le6$; beats trivial $\iota_5\ge3$ only for $m\ge2^{2^{20}}$ (Fix 3) |
| S38946 constructions, Cayley | **Correct with fixes** | (a), (b) proved; the title, Description and hand-back read the certificate $2^{q+1}$ as the rank of $\varphi_\chi$ (Fix 5); hash, block and product families SKETCH as labelled |
| S38947 Question IR5 | **Correct** (question) | well posed, not a restatement; "rank" means "certificate" (Fix 5) |
| S38948 Question ZS | **Correct** (question) | well posed; a Yes would not lift the general rate above $\log\log m$; "rank" means "certificate" (Fix 5) |

No Statement is wrong and there is no Gap, so there are no new cards.

Status recommendation:
- S38941–S38945 may go to `refereed`.
- S38940 (definition) may be marked refereed.
- S38946 may go to `refereed` after Fix 5 to its title and Description.
- S38947 and S38948 stay `stated`.

**CG verdict.**
- CG$_{r_0}$ is false for $r_0\le2$ (PROVED).
- For $r_0\ge3$ it is sandwiched as TG$_3\Rightarrow$CG$_{r_0}\Rightarrow$TG$'$ (PROVED) and cannot follow from $\iota$.
- The product-imitator remark holds for $\delta<1$.

## 3 Fixes

No Statement needs changing. Fixes go to titles, Descriptions, the route file and its hand-back (coordinator).

1. **$\delta<1$.** S38942 Description (ii), route §1.7 "Products never violate", and hand-back "CG" bullet: add "for $\delta<1$".
   - For $r_0\in\{3,4\}$ and $\delta>1$, CG$_{r_0}$ is false at $j=1$, since $\rho_4\le2\chi(\Psi)$.
2. **S38943 Description and route Lemma 3.** Add: "if $L/6^k-2k-3\le0$, take $I$ to be any single coordinate".
   - The greedy as written can return $\emptyset$ at $N=1$.
   - The per-step loss is $1.2$, not $2$ (optional).
3. **S38945 Description.**
   - Add "for $m\ge2$".
   - Add "the bound exceeds the trivial $\iota_5(m)\ge\chi(W_5)=3$ ($m\ge5$, S0030) only for $m\ge2^{2^{20}}$".
   - Add "uses that ZS is nondecreasing in $k$ (pad colours with zeros)".
   - Add to `uses`: S0030 for the trivial bound (optional).
4. **Route §1.4 Remarks.**
   - Remark 3: state the exact form $\gamma(m)\le\iota_5(m)\le2\gamma(m)$, with $\gamma$ the least rank of a vector equal to $1$ on units and $0$ on 5-sets (multiply by $f_4$).
   - Remark 1: replace "one logarithm more than log log" by "$\log\log m$ instead of the inverse of a 5-uniform Ramsey function".
5. **Certificate versus rank.**
   - **S38946:** title "...so this family built from them has rank at least sqrt(m)" becomes "...so the rank certificate 2^(q+1) of this family is at least sqrt(m)". Description and file-name reading: "capped at rank $\sqrt m$" means only the certificate; $\chi(\varphi_\chi)\ge\iota_5(m)$ is all that is proved. Route §1.5 item 3 and the hand-back: "Cayley colourings force rank $\ge\sqrt m$" becomes "force the Prop 6 certificate $\ge\sqrt m$".
   - **S38947** Description: "give rank $\gtrsim\sqrt m$ or $\ge m/2$" becomes "give rank certificates $\gtrsim\sqrt m$ or $\ge m/2$".
   - **S38948** Consequences: "graph-phase imitators have rank $\ge m^{1/C}$" becomes "the S38946(a) certificate is $\ge m^{1/C}$".
6. **Route §1.7 "not vacuous".** Replace "$\chi(\Psi)\approx m^2\gg\log\log m$" by "$\iota_r(m)\le\lceil m/2\rceil\le\chi(W_m^{\otimes j})$ for all $j\ge1$".
7. **Hand-back "Weights" bullet.** "weights $\le2k+1$ suffice for every $m$" becomes "for every $m\ge2k+1$". For $m\le2k$, $W_m$ itself has rank $\le k$.
8. **Route §1.8 Answer.**
   - "the minimal weight range is $0..3$" becomes "weights $\le2$ provably give no growth; weights $\le3$ are not excluded".
   - Label "quantitatively it is invisible in the window unless $\iota_5(m)$ is polynomial" as a reading. Note that the per-block cap $\iota_5\ge3$ already exceeds $1+\delta$.
9. **Route §1.5, minor.**
   - Random colourings: alteration gives certificate $\approx m^4$, not $m^5$.
   - Hash products: two maps give a bipartite *multigraph*. Five parallel edges, or a 3-path plus a disjoint double edge, also survive. The bound $m\le8(n_1+n_2)$ still holds.
10. **S38940 Description.** "$\iota_3=\iota_4=2$" holds for $m\ge3$.
11. **S38942 provenance, no change needed.** Its lower bound $\chi(W_r\otimes\Psi)$ is referee 08's R1, which is still uncarded. Its `proofs` pointer to `08-referee-02.md` covers it. R1 is re-derived in §1.3 above, so a coordinator card for R1 now has two readers.

## Hand-back

Referee 16 of line 09 (imitation rank), file `attacks/round59-bk-star/16-referee-09.md`. Every proof re-derived by hand. No Bash, numerics, 2-adic depth or NORM-BASED step.
- **Correct:** S38940, S38941, S38942, S38943, S38944, S38945; questions S38947, S38948 are well posed and not restatements.
- **Correct with fixes:** S38946.
  - (a) the $2^{q+1}$ imitator and (b) Cayley $n\le2q+2$ are proved.
  - But "Cayley colourings force rank $\ge\sqrt m$" or "capped at rank $\sqrt m$" (title, hand-back; also S38947, S38948) only bounds the *certificate* $2^{q+1}$, not $\chi(\varphi_\chi)$.
- **No Statement wrong, no Gap, no new cards.** Ids S39190–S39219 unused; `cards-16/` not created.
- **Headline confirmed:** $\iota_5(m)>\frac14\log_2\log_2m-2$.
  - S38943: greedy count $(p+1)^4$, step loss $1.2\le2$, $5\lambda\equiv\lambda$ mod 4. S38944: chase sum $\gamma_{i_2}+\gamma_{i_4}$, $\mathrm{ZS}(1)=6$. Arithmetic $L<8(k+1)12^k$.
  - Small cases: a single stabilizer state with constant $\alpha\ne\beta$ exists iff $m\le6$, exactly $\mathrm{ZS}(1)$. Two live terms force $|I|\le6$.
  - The bound beats the trivial $\iota_5\ge3$ (S0030) only for $m\ge2^{2^{20}}$.
- Sharper reading of "weights 2–4 are irrelevant": $\gamma\le\iota_5\le2\gamma$, where $\gamma$ asks only for $1$ on units and $0$ on 5-sets.
- **CG confirmed.**
  - False for $r_0\le2$, since $\rho_2=\chi(\Psi)$ at $j=1$.
  - For $r_0\ge3$, TG$_3\Rightarrow$CG$_{r_0}\Rightarrow$TG$'$, and $\iota_r\le\lceil m/2\rceil\le\chi(\Psi)$, so it is not implied by $\iota$.
  - Product imitators cost $\ge2\chi(\Psi)$, so they never refute CG, but only for $\delta<1$. For $\delta>1$, CG$_{3,4}$ is false.
- **Weight readings.**
  - "Weight 5 suffices for rank $\le k$ once $m\ge2^{2^{4k+8}}$" is right.
  - "Weights $\le2k+1$ suffice" needs $m\ge2k+1$; the hand-back says "every $m$".
  - "Minimal weight range $0..3$" should read "weights $\le2$ give no growth; $\le3$ not excluded".
  - "Invisible in the window" is a reading, not a theorem.
- Status: S38941–S38945 → refereed; S38946 → refereed after the title/Description fix; S38947 and S38948 stay stated.
- 11 fixes, none to a Statement, are listed in §3.
