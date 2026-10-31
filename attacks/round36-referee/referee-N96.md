# Referee N96

Batch: S0440, S0441, S0442, S0443. Proof pointer for all four: `attacks/round26-towers/05-referee-r25-03.md` (§3, §8, §9, §11). Verdicts written before any History was read.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0440 | Correct | yes | Items (1)-(6) all re-derived by hand, including the $S_5$ example and the S0240 iff; (6) needs only the clauses of S0441 that stand. |
| S0441 | Wrong | no | "At most one third piece, exactly $m+\delta$" fails: on $\mathbb F_2$, $\mathbf 1-(-1)^x+\varpi\delta_1$ has $\delta(1)=2$, $v(t(1))=1$, third piece at valuation $1$, not $2$. |
| S0442 | Correct | yes | (1)-(4) direct, both examples in (4) checked; (3) has $v(t)\ge0>m+\delta$, so it escapes the S0441 failure; (5) re-proved below. |
| S0443 | Correct | yes | Smith form over the DVR gives the cyclic quotient; reduction mod $\varpi$ gives the dependence; triangle relations $\rho_{13}=-\rho_{12}\rho_{23}$ give the explicit dependence. |

## Clauses that stand

**S0441.** Everything except one sentence.
- $\delta(x)>0$ and $v(1+c\rho(x))=\delta(x)$ on $X_{ll'}$.
- If $\delta(x_0)\ge3$ and $\rho(x)\ne\rho(x_0)$: $\delta(x)=v(1-\rho(x)/\rho(x_0))\in\{1,2\}$.
- The disjunction: $v(t(x))=m(x)+\delta(x)$, or some piece $j\ne l,l'$ through $x$ has $m(x)<v(b_j)\le m(x)+\delta(x)$.
- The last sentence, 'Without that restriction "exactly" can fail' (pointer Part B, re-computed by hand).

False: "If at most one piece other than $l,l'$ contains $x$, that piece has valuation exactly $m(x)+\delta(x)$ in the second case."

True replacement: if at most one piece other than $l,l'$ contains $x$ and $v(t(x))>m(x)+\delta(x)$, that piece has valuation exactly $m(x)+\delta(x)$. If $v(t(x))<m(x)+\delta(x)$ then $\delta(x)=2$ and any such single piece has valuation $v(t(x))=m(x)+1$.

## `uses` corrections

| card | invoked, not listed | listed, never invoked |
|---|---|---|
| S0440 | S0100 ($L_V$, $L_S$, $\Sigma$, $e^{\min}(V,t)$); S0140 (sub-web, $V_W$); S0442 (item (5), for $\max\mu_W\ge3$) | S0152, S0241 (only §13, not the proof); S0053 (sealed text is about $\mathbf 1_{\Lambda_5}$ only) |
| S0441 | S0100 ($\tau$ is $\mu_4$-valued, needed for $\rho\in\mu_4$) | S0144 ($X_{ll'}$ already assumes the two-piece condition) |
| S0442 | S0100 | S0140 (no rigidity hypothesis); S0053 (see notes: sealed text does not state the general lemma) |
| S0443 | S0140 ($V_W$) | S0141 (no rank-attainment hypothesis); S4180 (the Smith argument is direct; its $\rho_2$ clause is about $L_V/L_S$, not $L_V/L_W$) |

S0440 and S0442 list S0441 and need re-pointing to its successor. Neither uses the false sentence.

## Notes

**S0441.** Counterexample, $n=1$. Pieces $s_1=\mathbf 1$, $s_2=(-1)^x$, $s_3=\mathbf 1_{\{1\}}$; coefficients $b_1=1$, $b_2=-1$, $b_3=\varpi$; $l=1$, $l'=2$. Then $t(0)=0$ and $t(1)=3+i=\varpi(2-i)$, so $v(t(1))=1$. Pieces through $0$: $1,2$. Through $1$: $1,2,3$ with valuations $0,0,1$. So $m\equiv0$, $l,l'$ are the only minimal pieces at both points, and $m<v(t)$ at both: $X_{12}=\{0,1\}$. Also $\rho(0)=1$, $\rho(1)=-1$, $c=-1$, $r(0)=0$, $r(1)=\varpi$. So $\delta(0)=\infty\ge3$ and $\delta(1)=v(3+i-\varpi)=v(2)=2=v(1-\rho(1)/\rho(0))$. The disjunction holds by its second case only, since $v(t(1))=1\ne2$. Exactly one piece other than $1,2$ contains $x=1$, and its valuation is $1\ne2=m(1)+\delta(1)$.
Attack on it: the card assumes no independence, integrality or minimality, but it survives them anyway. On $\mathbb F_2^2$ the family $\mathbf 1$, $(-1)^{x_1}$, $\delta_{(1,0)}$ with the same coefficients is independent and gives the same failure at $(1,0)$. For an integral target with deep pair, divide the three coefficients by $\varpi$: $b=(\varpi^{-1},-\varpi^{-1},1)$, $t(1)=2-i$, $m=-1$, $\delta=2$, $v(t(1))=0$, third piece at $0\ne1$.
Why the proof misses it: $v(t-r)=m+\delta$ and $v(t)\ne m+\delta$ give $v(r)\le m+\delta$, with equality only if $v(t)>m+\delta$. The subcase $v(t)=v(r)=m+1$, $\delta=2$ is allowed because two elements of equal valuation always differ at a higher valuation. Pointer §8 asserts "exactly" for one third piece without proof, and only the case §9(3) is checked.

**S0440.** (1), (2): S0144 at $m(x)<0\le v(t^\ast(x))$; reduction of $\varpi^et^\ast$ mod $\varpi$. (3): Cramer gives $v(b_l)\ge-v(\det)$; $v(D)=v_2(N(D))$ and Hadamard on rows give $v(D)\le\sum_X\log_2\mu_W$. $\max\mu_W\ge3$ for $e>2$ is S0442(5), proved below; the pointer cites a file outside `proofs` for it.
(4): stability at the full web gives $e^{\min}(t^\ast)=e$, and each stabilizer basis of $V_W$ is rank-attaining, so $e=e^{\min}(V_W,t^\ast)$. For the iff take a Smith basis $u_i$ of $L_{V_W}$ with $\varpi^{a_i}u_i$ a basis of $L_S$ and $t^\ast=\sum t_iu_i$. A unit $\psi$ exists iff some $i$ has $a_i\ge e$ and $t_i$ a unit, and $t^\ast$ lies in the sealed set iff no such $i$ exists. Existence of the relative $\psi$: dual basis functional times $\varpi^{a_{\max}}$, extended since $L_V$ is saturated.
Example: I re-proved Lemma 3.1 and Lemma 3.2. $m(S_5)=2$ because isotropic subspaces of the form of $x_1x_2+x_3x_4$ have dimension $\le2$. Every rank-2 decomposition of $\mathbf 1_{S_5}$ is a same-flat pair at valuation $-2$. So depth $1$ is minimal for $\varpi\mathbf 1_{S_5}$, singletons cannot be lowered, and $\psi(\varpi\mathbf 1_S)\in\varpi R$ is never a unit.
(5): S0142(b), S0143. Third clause: $|W'|=\chi(w)\le\chi(\Pi_+w)+\chi(\Pi_-w)\le\dim\Pi_+V+\dim\Pi_-V=|W'|$ gives $\le$ through exchange-stability. For $Z$-type $P$, Nakayama on the lattice generated by $\Pi_\pm s_l$ (entries units) gives $e^{\min}(\Pi_\pm w)\le e(b|_{W'})$, which is the parenthetical of S0203.
(6): only the standing clauses of S0441. $m(x)=m(x_0)$ automatically. $m(x)\ge-2$ from $v(t^\ast)\ge0$, $\delta\le2$.

**S0442.** (1), (2): S0144 and $\mu\le3$. (3): $x_0$ pure gives $\delta(x_0)=v(t(x_0))+e\ge3$. A shared $x$ lies in $X_{ll'}$ by (1). $v(t(x))\ge0>-e+2\ge m+\delta$ forces $v(r(x))=m+\delta$, so $r(x)\ne0$, and $\mu\le3$ gives one piece at exactly $-e+\delta$. This is the subcase in which "exactly" is true.
(4): the Clifford phase $\tau_l$ extends from $A$ to a diagonal Clifford on $\mathbb F_2^n$ (compose with an affine retraction onto $A$), so multiplying by it preserves being a multiple of a stabilizer state. Real case: $c=-\rho_0$, the other value gives $1+c\rho=2$. Support of a stabilizer state is a flat, and $\tau_l|_S$ is a Clifford phase on a flat $S$. Examples: $\mathbf 1,i^x$ with $b=(\varpi^{-1},-\varpi^{-1})$ has sum $-i\delta_1$, $\rho$ not real; $\mathbf 1,(-1)^x$ with $b=\varpi^{-2}(1,c)$, $c=-1+\varpi^3=-3+2i$, has $1\pm c\ne0$, sum integral.
(5), direct, $\mu\le2$, $e\ge3$: by (1) a component $C$ of the top level has exactly two pieces, both in $C$, at each of its points. With $g_l=\varpi^eb_l$, $g_l\tau_l(x)+g_{l'}\tau_{l'}(x)\equiv0$ mod $\varpi^e$. Propagate to $g_l\equiv u_lg_{l_0}$, $u_l\in\mu_4$, unique since distinct elements of $\mu_4$ differ at valuation $\le2<e$. Then $u_l\tau_l+u_{l'}\tau_{l'}$ has valuation $\ge3$ at every shared point, so it is $0$, and $\sum_Cu_ls_l=0$ contradicts independence. Pointer §9(5) cites only "§3(3); S0053", and the sealed S0053 is about $\mathbf 1_{\Lambda_5}$ (the method is in `attacks/round24-k5/10-exact.md` Prop 10.3), so this paragraph can serve as the proof.

**S0443.** Smith form of $E_W$ over the DVR $R$: the number of $c_i=0$ equals rank of $E_W$ mod $\varpi$, which is $\rho_2(W)=m-1$. So one $c_i=a>0$, the $m$-th determinantal divisor. Depth of $y$ is its order in the quotient. Top level: reduce $\varpi^et_W$ mod $\varpi$; kernel is one-dimensional. Triangle: $F$, $F+a$, $F+b$ are pairwise disjoint, each in exactly two pieces. With $d\ge3$ each ratio is constant on its coset, and comparing the two expressions for $g_3$ gives $\rho_{13}=-\rho_{12}\rho_{23}$ in $\mu_4$. Then $s_1-\rho_{12}^{-1}s_2-\rho_{13}^{-1}s_3=0$ checked on all three cosets. "Uniformly deep" read as in S0159 (equal valuations with integral sum); then $e\ge3$ contradicts independence.

## Flags outside the batch

- S0159 (question) also lists S0441; re-point with S0440 and S0442.
- S0441's Description ("Under multiplicity $\le3$ ... exactly holds") and pointer §8 are false without $v(t(x))>m(x)+\delta(x)$; S0145's and route 03 Lemma 2.6's "exactly" fail in the same subcase.
- S0240 is `proved` with no independent referee. Clauses (1)-(3) re-derived here; its example ($V_1^{\otimes4}$, $a=2$) not checked.
- Pointer §3 says S0440's `uses` adds "S0444"; no card S0444 exists. S0143 itself is listed, so nothing is lost.
- Cards citing S0053 for "$\mu\le2$ implies $e\le2$" for general webs cite a sealed text that does not say so; S0442(5) is the right citation.
