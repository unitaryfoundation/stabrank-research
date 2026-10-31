# Referee N23 (round 36, new cards)

Referee N23, 2026-10-30. Batch: S4100, S4101, S4102, S4103. The verdicts in Sections 1-4 were written from the sealed Statements, the route `attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md` and the cards in `uses`, before any referee file was opened. The Read of each card showed its two History lines (creation notes only, no verdict).

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4100 | Correct | yes | Clause 1 is the fiber identity; clause 2 needs parity and superadditivity of $\binom{m+1}{2}$; clause 3 needs block parity and superadditivity of $\lfloor(s+1)^2/4\rfloor$. Tail checked: $d=0,1,2$ equality, $d\ge3$ by $d(d+1)/2$. |
| S4101 | Correct | yes | Every bullet recomputed: triangle gives $0$ in the hull, disjoint edges are independent, biclique hulls join with $m_{\mathrm{bic}}-1$ extra dimensions; $|V_2|$ bounds and clause 3 follow. Matching case correctly excluded from the hull inclusion. |
| S4102 | Correct | yes | Clause 1 is immediate from $A_l\cap\Lambda_k\subseteq A_l^{(k)}$; clause 2 is a termwise tautology since $\delta_l\ge0$. No inequality is claimed. |
| S4103 | Correct | yes | S2303(2) gives clauses 1 and 3; the inversion, $O_k(1)$ range, extent bound, $\Omega_k$ uniformity for $d\ge2$ and supp containment were checked. Requires all terms on $A$, so the subset defect is gone. |

## 2. Clauses that stand

Not needed: all four cards are Correct.

## 3. `uses` corrections

- S4100: none. S0041 supplies $\Lambda_2$, $D_2$.
- S4101: none. S0041 and S4100 are both invoked.
- S4102: S4101 is listed but never invoked. The sealed text defines the hull inline and clause 1 uses only the definition of aff. Move S4101 to `related`; keep S0041.
- S4103: S2306 is named in sealed clause 2 and listed only in `related`. Its role there is the same as that of S2301, which is in `uses`. Neither truth is needed, only the form of the inequality. Add S2306 to `uses` for uniformity, or accept the asymmetry; no proof step changes.

## 4. Notes

**S4100.** Clause 1: for $j\ne i$, $e_i+e_j\in x_0+U\iff\pi_A(i)+\pi_A(j)=\beta_A$. The route's first sentence suffices; its "Equivalently" sentence is garbled and unused. Clause 2: a weight-2 point of $U$ has both coordinates in one fiber, a weight-1 point has its coordinate in $C_0$, so weight $\le2$ points lie in $U_{\mathrm{swap}}$, and the weight $\ge3$ claim is the contrapositive. The second bound of the min, which the route does not prove, follows from $\binom{s}{2}\le\frac{\sigma}{2}(s-1)$ for each fiber $\alpha\ne0$. Clause 3: the swap differences have even parity on each fiber and $w_t+w_1$ is the only vector odd on $C_{\alpha_t}$ for $t\ge2$, so the vectors are independent; this also covers $\alpha_t=0$. With $f(s)=\lfloor(s+1)^2/4\rfloor$, $(a+b+1)^2-(a+1)^2-(b+1)^2=2ab-1\ge1$ gives $f(a)+f(b)\le f(a+b)$; $x_ty_t\le\sigma_*(x_t+y_t-1)$ since $\min(x,y)\le x+y-1$. Tail: $(1,2,4,6,9)$ against $D_2=(1,2,4,7,11)$, and $d^2-2d-4\ge0$ for $d\ge4$. Conventions only: $\sigma(A)=\max\emptyset$ when $U=\mathbb{F}_2^n$ (the factor multiplying it is $0$), and in clause 3 isolated vertices are ignored.

**S4101.** Clause 1: an affine basis of $d^{(k)}+1$ points of $A\cap\Lambda_k$ has all of the hull in the union of its supports. Bullet 1: the hull contains $0$, so it equals the span; $m+1\le\sum_t(s_t-1)$ because every $s_t-1\ge1$ and one is $\ge2$, which gives $|V_2|\le2d^{(2)}-1$; $d^{(2)}\le d_{\mathrm{swap}}$ because a fiber $C_0$ contributes $|C_0|-1$ or nothing. Bullet 2: $m$ disjoint edges are linearly independent, so an odd sum is nonzero. Bullet 3: the direction space of the hull is $\bigoplus_t(E(X_t)\oplus E(Y_t))$ plus $w_t+w_1$, independent by block parity; the count bounds repeat S4100 with $\sum_t s_t=d^{(2)}+1$ exactly. Clause 3: $|O(X)\times O(Y)|=2^{x+y-2}$ and its weight-2 points are the $xy$ edges. Checked on $E_3$ ($K_3$), $n=2$, $A=\{00,11\}$ (bullet 2 with $m=1$), and $A=e_3+\mathrm{span}(e_1,e_2)$ ($K_{2,1}$ with $C_0$). $W_x$ means the unnormalized indicator of $\Lambda_1$, as in the route.

**S4102.** Clause 2: on $L_{\mathrm{hull}}$, $d_l^{(2)}\le a+2\le a+2+\delta_l$; on $H_{\mathrm{hull}}$ the terms are identical. The identity holds for any extension of $D_2$ to the real or negative arguments that "any integer $a$" and "any reals $\delta_l$" allow. Description check, not sealed: $\frac12(1-i^{|x|})\mathbf 1_{E_6}-\mathbf 1_{\{1^6\}}=\mathbf 1_{\Lambda_2}$ holds on weights $0,2,4,6$, and at $a=1$ the sum is $7+7+0=14<15$.

**S4103.** Clause 1: put $L=n-k\log_2n$. If $L\ge0$ and $s\le n^2$, then $L^2\le144s(1+2\log_2n)$; if $s>n^2$, then $L^2\le n^2<s$. If $L<0$, then $n$ is bounded in terms of $k$, so $L^2=O_k(1)$ and $s\ge1$ suffices with a constant $C_k$ in the denominator. Clause 2: unit coefficients give $\|c\|_1^2=\binom nk$; with $Y=\max(k\log_2n,16)$ and $\chi_1=\lceil Y^2/\log_2Y\rceil$, $\log_2(2\chi_1)\ge\log_2Y$, so $12\sqrt{\chi_1\log_2(2\chi_1)}\ge12Y$, and the $2\chi-1$ variant is smaller. Clause 3(a): the pullback of $\kappa i^{\ell+2q}$ along an affine bijection is a $\mathbb{Z}_4$-quadratic phase up to a constant, via $a\oplus b=a+b-2ab$. Clause 3(b): off $\Lambda_k\cup\bigcup_{l'}A_{l'}$ exactness forces $g_A=0$. Last sentence: $\mathrm{supp}(g_A)\subseteq A\cap\Lambda_k$, $|A\cap\Lambda_k|\le D_k(d)\le(d+1)^k$, and small $d$ is absorbed by $s_A\ge1$ with $\log_2d\ge1$. Clause 2 tacitly needs $1\le k\le n$. Description check: $D_2(d)^2/2^d\le8$, maximum at $d=5$.

## 5. Flags outside the batch

- S3426 clause 3 keeps the subset defect repaired in S4103: "$s_A\ge1$ stabilizer terms ... share the same flat". For $D^5_2$, $\frac12\mathbf 1_{E_5}$ alone gives $10/16\ge1$, false.
- S3426 clause 1 still carries the range $n\ge2k$ for the denominator $64\log_2n+32$; its History already records this.

## 6. Post-verdict check

After Sections 1-5 were written I read `attacks/round36-referee/referee-N03.md`, the cards' second proof pointer. It agrees with this report on every clause; no verdict changed. The only difference is S2306: N03 calls it a barrier citation and not a proof step, so its absence from `uses` is a uniformity point, not a defect.
