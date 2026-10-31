# Referee R08 (round 37): S0383, S0384, S0385, S0387

Proof pointer for all four: `attacks/round26-towers/02-tall-towers.md`. Also opened: `attacks/round24-k5/10-exact.md` Prop 10.7, `scripts/r26_02_quadric_chain.py`, `attacks/round26-towers/data/r26_02_quadric_chain.log`. Verdicts were written before reading the History of these four cards.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0383 | Correct | yes | Prop 10.7 rechecked by hand; S0380 (1)-(3) with $b=(1,2^{-t},2^{-t})$ gives every clause; $V$ is the block-constant functions, so $L_S(V)=L_V$ and $e^{\min}(t)=0$. |
| S0384 | Correct | yes | (ii)$\Rightarrow$(i): S0151 on the deep web gives $e\le A(\lvert W\rvert)$, $\lvert W\rvert\ge2$. (i)$\Rightarrow$(ii): S0381 plus S0151, $\lvert W_{a-1}\rvert\le M$. Both sides are false by S0664; the equivalence stands. |
| S0385 | Minor | yes | Clauses 1 and 3 re-derived, clause 3 with a fresh proof of S0442(5). Route Prop 4.2(2) drops "of an integral vector"; S0147's "integral sum" restores it. |
| S0387 | Wrong | no | "Resolves to a stabilizer state" fails: the route's own Example 4.3 ($L=2$) has target $-\mathbf 1_{Z_2}$ with $\lvert Z_2\rvert=10$. The proof gives only $\pm\frac12(u_L+u_L')$. The bound $e^{\min}\le2$ stands. |

## 2. Clauses that stand

**S0387.** Everything in Prop 4.4 except the sealed first clause. Under the single-protrusion relations $\sum_jB^k_j=\tau_k\mathbf 1_{Z_k}+u_{k+1}$, for stabilizer-spanned $V$ containing the pieces: the chain target is $t=\pm\frac12(u_L+u_L')=\pm\tau_L\mathbf 1_{Z_L}$, half a sum of two stabilizer states of $V$; every $u_k\in V$; and $e^{\min}(V,t+w)\le2$ for every $w\in L_S(V)$. The target is a stabilizer state only when $Z_L$ is a flat.

## 3. `uses` corrections

- **S0383:** none. All four listed cards are invoked.
- **S0384:** add S0392 (the symbol $A(M)$ and $a_{\max}=\max_te^{\min}$). It is reached only through S0381. Nothing to remove; S0144 is the cited one-line step for $\lvert W\rvert\ge2$.
- **S0385:** remove S0053 (sealed S0053 concerns $\mathbf 1_{\Lambda_5}$ and does not state the multiplicity-2 lemma; S0442(5) carries it). Remove S0141 (never invoked directly; independence of the terms of a rank-attaining decomposition is immediate, and heredity plays no role). Add S0150 (the sealed text says exchange-stable).
- **S0387:** none. S0100 and S0101 are invoked.

## 4. Notes

**S0383.**
- Prop 10.7, general $L$: $H_0$ lies in $P_0$ only. $X_s$ lies in $P_{s-1},P_s,Q_s$ with value $(-1)^{s-1}2^{1-s}+2(-1)^s2^{-s}=0$. $Y_s$ lies in $P_s,Q_s$, which cancel. Multiplicities are $1,3,2$. Rows $H_0,X_1,Y_1,\dots$ give independence.
- $1+k_0\in\mathbb Z$ has $v\ge0$ (nonzero since $\chi(t)=M$), and $v(2^{-t}+k)=-2t$. So the deep web and the depth $2L$ are exactly as sealed.
- All pieces are constant on the $2L+1$ blocks $H_0,X_s,Y_s$, so $V$ is the block-constant functions, and the block indicators are flats. This confirms $L_S(V)=L_V$ of S0108 by hand.
- $e^{\min}(t)=e^{\min}(V,t)$ by S0380(2); it is $0$ by S0380(4) with sealed S0108, or directly since $t$ has $R$-coefficients in the block basis.
- Sub-web: the sum $t-(1+k_0)s_{P_0}$ is integral, and the last clause of S0141 gives rigidity.

**S0384.**
- By S0164, $W_{e-1}=\{l:v(g_l)\le e-1\}=\{l:v(b_l)<0\}$, the deep web.
- (ii)$\Rightarrow$(i): last clause of S0151, then S0151 applied to the sub-web with span $V_W$, gives $e=e^{\min}(V_W,t_W)\le a_{\max}(V_W)$, and $t_W\in L_{V_W}$ since shallow terms are integral. $\lvert W\rvert=1$ is impossible: $bs$ integral with unit entries forces $b\in R$.
- (i)$\Rightarrow$(ii): $a_{\max}(V)=a\ge1$ is attained (finite module); S0381 gives $t\in\mathbb Z[i]^{2^n}$ with $e^{\min}(t)=a$; S0151 gives an exchange-stable decomposition of depth $a$ with at most $M$ terms. The case $a=0$ is trivial for $M\ge2$.
- Works for either meaning of "integral": one direction needs only $t\in R^{2^n}$, the other produces $t\in\mathbb Z[i]^{2^n}$.
- S0664 gives $A(14)\ge8>2\log_214$, so (ii) fails, and hence (i) fails too. The sealed text is an equivalence and holds.

**S0385.**
- Clause 1 $\Rightarrow$: the pieces span $V$ of dimension $\chi(t)$ and $t\in L_V$, so $e^{\min}(t)\le e^{\min}(V,t)\le a_{\max}(V)\le C$. $\Leftarrow$: S0380 on $B$ and a $t_0$ attaining $a_{\max}(V)$. If "integral" means $\mathbb Z[i]^{2^n}$, multiply $t_0$ by an odd integer first, as in Thm 1.4.
- Clause 2 slip: route Prop 4.2(2) omits integrality, and as written it fails ($t=2^{-m}s$, one piece, depth $2m$). With S0147's "integral sum", $t_W\in L_{V_W}$ and the proof runs by S0151.
- Clause 3, fresh proof of S0442(5): by S0144 every point of the web is covered by exactly two pieces of equal valuation, so valuation is constant on components. If a component had depth $e'\ge3$, ratios lie in $\mu_4$ mod $\varpi^{e'}$; a spanning tree gives $g_l\equiv\zeta_l\gamma$; a sum of two elements of $\mu_4$ is $0$ or has valuation $\le2$; so $\sum\zeta_ls_l=0$ on the component, contradicting independence. Then $\varpi^2t\in L_B\subseteq L_S(V)$.
- By S0388's record both sides of clause 1 fail for every $C$, and clause 2 is then vacuous. The sealed implications still hold.

**S0387.**
- Counterexample, route Example 4.3 ($L=2$): $u_1=\mathbf 1_A$, $u_1'=(-1)^q\mathbf 1_A$, $q=y_1y_2+y_3y_4$, $u_2=\mathbf 1_G$, $u_2'=(-1)^{q'}\mathbf 1_G$, $q'=y_2y_4+y_5y_6$, $G=\{z=1,y_1=y_3=0\}$.
- Hypothesis checked by cases on $(y_1,y_3)$: $Z_1=F_1\sqcup F_2\sqcup F_3\sqcup F_4$, and $\{y_1=y_3=0\}=F_1\sqcup G$. So $\sum_jB^1_j=\mathbf 1_{Z_1}+\mathbf 1_G$, a single stabilizer protrusion. The route itself calls this the case $L=2$.
- Target: $t=\frac14(u_1+u_1')-\frac12(\sum_jB_j+u_2')=-\frac12(\mathbf 1_G+u_2')=-\mathbf 1_{Z_2}$, $Z_2=G\cap\{q'=0\}$. $\lvert Z_2\rvert=3\cdot3+1\cdot1=10$ is not a power of $2$, so no scalar multiple of $t$ is a stabilizer state. The log's first line (values $-1,0$, integral) agrees.
- Attack on my reading: "resolves" is undefined. The chain's sum is what a chain produces (S0055: "represents the indicator of a $T$-flat"), and Prop 4.4 says the target "equals $\pm\tau_L\mathbf 1_{Z_L}$". The only reading that survives is "the last protrusion $u_L$ is a stabilizer state of $V$", which is the hypothesis plus $u_k\in V$. If the coordinator prefers it, the card is an undefined-term defect, not a false claim.
- Clause 2 re-derived: telescoping gives $S_k=(-2)^{k-1}c(u_k+u_k')$; $\varpi^2=2i$, so $\varpi^2t=\pm i(u_L+u_L')\in L_S(V)$; $t+w\in L_V$; S0101 finishes.
- Slips: $V$, $t$ and "quadric chain" are unsealed; the route's "any subspace" must read stabilizer-spanned, or $e^{\min}(V,\cdot)$ is undefined by S0100.
- Cost: no card has S0387 in `uses` (five have it in `related`).

## 5. Flags outside the batch

- Route 02 §6 item 4 calls S0390 "Proved"; the card is `stated` and §3 only states it as (SC$'$).
- S0384's Description calls (i) the corrected form of S0171 and does not say that (i) and (ii) are false by S0664.
- S0392's Description still lists $A(M)\le2\log_2M$ as conjectured ([[S0426]]), which is refuted.
- Route 02 Remark 4.5 presents evidence for Conjecture 4.1, which S0388 records as refuted for every $C$.
