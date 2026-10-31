# Referee N74

Date 2026-10-30. Cards S3520, S3522, S3525, S3526. All four verdicts were written before any card's History or any referee file was opened.

Fixed notation. $u_l\in\mu_4$ is the unit with $\varpi^{e_l}c_l\equiv u_l$ mod $\varpi^3R$, $d_l=\varpi^{-e_l}u_l$.
- (P) At $x\in\Omega_T$, multiply the cell equation by $\varpi^{e}$, $e\ge1$ the top depth in $T$, and reduce mod $\varpi$: the number of top pieces is even.
- (F) $\tau,\tau'\in\mu_4$ with $\tau+\tau'\in\varpi^3R$ have $\tau+\tau'=0$.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3520 | Minor | yes | Every cell checked by (P) and (F): clause 2 holds for any basis, minimality unused. Repairs: "each coefficient" must exclude $v_\varpi(c_l)>0$; the route never derives "no cell with $|T\cap\mathcal C|=1$". |
| S3522 | Correct | yes | W2-J section 9 with S3979 proves all three clauses. A hand re-derivation of the two-circle case gives $\delta=1$ and hyperplane level sets. Route 14's mod $\varpi^2$ step is wrong but not needed. |
| S3525 | Wrong | no | Rigid 30-piece product of the chain $L=1$ with a 5-piece span: all hypotheses hold, the top-shell component $\{u\otimes g\}$ has no effective step and no shift exists. Clause 1 fails on 2-cell plus 3-cell loops. |
| S3526 | Gap | unknown | "Phantom-reduced hypergraph" and "effective 2-cell" are undefined; the step bound cites deprecated S2506 and refuted S3523. True on a strict reading via S2505; a looser reading breaks clause 1 on the chain $L=2$. |

## Clauses that stand

**S3525.**
- The definition of phantom-collapsible, as a definition.
- Clause 1 for cycles whose links are 2-cells, exact pairs, or gap-$\ge3$ pairs. Each such link has ratio $-u_b/u_a$ on its cell by (F), so the holonomy telescopes to $1$. Cycles through a 3-cell pair of step 1 or 2 do not stand.
- Clause 2 with two changes: $\mathcal C$ is a component of the graph on $H_{=E_{\max}}$ whose links are 2-cells, top pairs of 3-cells, and the pairs deleted or collapsed in the reduction of each $\ge4$-cell; and an effective step means that two top pieces survive in $T^*$ with next shell $E_{\max}-1$ or $E_{\max}-2$, the last alternative of S3726. Proof in the Notes. Exchange-minimality is not needed.
- The "because" clause does not stand: an unpinned mode cannot be shifted. It would vanish identically, against independence, as in S3520.

**S3526.** Read an effective 2-cell as a cell whose reduced set, after deleting exact pairs, is exactly two pieces of $[M]$, and a phantom-reduced (2+1) 3-cell as a cell with $T^*\cap H_{>2}=\{l_1,l_2,l_3\}\subseteq[M]$, all other surviving terms of depth at most 2. Then both clauses hold; proof in the Notes. Links through a collapsed effective piece must be excluded, since that piece's depth is not $e_l$.

## `uses` corrections

- **S3520.** Add S2342: the normal form $\alpha=u+\varpi^3\beta$ is S2342(1), which S2640 assumes and does not state. Listed, never invoked: S2505, S2507. S2204 gives only a tie that (P) gives.
- **S3522.** None. The sealed text names S3161 and S3521(3), both refuted; section 9 uses neither.
- **S3525.** Add S2204: triviality of 2-cell cycles is S2204(2b), not S2505. Listed, never invoked: S2507.
- **S3526.** Remove S2507: acyclicity is strict decrease of $e(C_p)$. The route invokes S2504, S2506, S3523, S3524, none listed and none needed in the repair.

## Notes

**S3520.**
1. Clause 1. Realised cells partition $\mathbb F_2^n$. $T\cap\mathcal C=\emptyset$: nothing. $|T\cap\mathcal C|=1$: excluded. $|T|\ge4$: hypothesis. $T\subseteq\mathcal C$, $|T|\le3$: the laws, read as $\sum_{l\in T}d_ls_l=0$ on every branch of $\Omega_T$. $|T|=3$, $|T\cap\mathcal C|=2$: the third piece is below the cutoff, so $T$ is a leaving step; $\delta_b\ge3$ forces $e\ge3$ and (F) gives pair sum $0$.
2. Clause 2 needs no minimality. Assume not (a), not (b). $|T|=1$ is impossible by (P). If $|T|\in\{2,3\}$ and $l\in T\cap\mathcal C$, (P) gives exactly two depth-$E_{\max}$ pieces, linked so both in $\mathcal C$; a third has $\delta\ge3$ by not (a), and $E_{\max}\ge3$ with (F) gives pair sum $0$. $|T|\ge4$: not (b), which also disposes of $|T\cap\mathcal C|=1$ there. So $\Delta_{\mathcal C}\equiv0$, a contradiction.
3. The route's hypothesis 3 asks for "no cell with $|T\cap\mathcal C|=1$" and its conclusion 3 never derives it: item 2 is the missing step. Hypothesis 1 (holonomy) is dropped in the seal and is not needed at the top shell.
4. Slip: $c_l=1+i$ has $e_l=0$ and no $u\in\mu_4$ with $v_\varpi(c_l-u)\ge3$, and $c_l=0$ likewise. Restrict "each coefficient" to $v_\varpi(c_l)\le0$. Clause 2 is unaffected.
5. Readings used: a (2+1) 3-cell links its top pair even when the third piece is lower; "boundary cell" means any $\ge4$-cell meeting $\mathcal C$, as in route hypothesis 3.

**S3522.** Put $\phi=\tilde s_{l_1}/\tilde s_{l_3}$, $\psi=\tilde s_{l_2}/\tilde s_{l_3}$, so $a\phi+b\psi=1$ with $a,b\ne0$. If non-colinear, two circles meet in at most two points, so $(\phi,\psi)$ takes exactly two values. Both jumps opposite gives $1=-1$. One opposite and one adjacent gives valuations $(0,1)$ for $(a,b)$; both adjacent gives $(-1,-1)$. So the depth pattern is $(e,e,e-1)$ in all cases, as S3979 says. An adjacent jump means $\phi^2$ or $\psi^2$ is a non-constant character, so the level sets are hyperplanes of $W_T$. Top tie and $\delta\ne0$ are (P). On $\delta\ge3$: the sealed citation of S3521(3) is to a refuted clause, but the relation holds on all of $W_T$, so (F) gives the claim directly, and it is vacuous for non-colinear triples. Route 14 reduces only mod $\varpi^2$, which fails ($1\equiv-1$); section 9 replaces that step.

**S3525.** Wrong on clause 2.
1. First factor: the chain $L=1$ of S0662's Example, on $(x_0,\dots,x_3,y)$, with $u=\mathbf 1_{y=0}$, $u'=(-1)^{x_0x_1+x_2}\mathbf 1_{y=0}$, $F_1=\{x_0=x_2=0\}$, $F_2=\{x_0=1,x_1=x_2\}$, $B_a=\mathbf 1_{F_a}$ (any $y$), $v_a=(-1)^{x_3}\mathbf 1_{F_a\times\{y=1\}}$. Then $t=-\frac14(u+u')+\frac12\sum_a(B_a+v_a)=\mathbf 1_{\{y=1,\ x_3=0,\ x\in F_1\cup F_2\}}$. Cells at $y=0$: $\{u,u'\}$ where $x_0x_1+x_2=1$, and $\{u,u',B_a\}$ on $F_a$. $V$ is rigid, $|\Sigma(V)|=6$, by S0663.
2. Second factor on $\mathbb F_2^2\times\mathbb F_2^4$: $a_j=(\alpha_j,0)$ for the four $\alpha_j\in\mathbb F_2^2$, $b_j=(\alpha_j,\epsilon_j)$ with $\epsilon_j$ unit vectors, $g=\mathbf 1_{\{a_1,\dots,a_4\}}$, $f_j=\mathbf 1_{\{a_j,b_j\}}$, $w=\sum_jf_j-g=\mathbf 1_{\{b_1,\dots,b_4\}}$. Rigid by hand: $\alpha g+\sum_j\beta_jf_j$ has value $\beta_j$ at $b_j$ and $\alpha+\beta_j$ at $a_j$; the only flats among the 8 points are singletons, pairs and $\{a_j\}_j$, and a flat support forces $\beta=0$, or $\alpha=0$ with one $\beta_j\ne0$.
3. By S0123, $V\otimes W$ is rigid, so the 30 pieces $p\otimes f$ are its only stabilizer basis, up to units. $\mathcal T=t\otimes w$ is $0/1$, and $E_{\max}=e^{\min}=4$ with no exchange of any kind available.
4. At $a_j$ the cell is $T_1\times\{g,f_j\}$ and $(p\otimes g,p\otimes f_j)$ are exact pairs, so $T^*=\emptyset$. At $b_j$ cells have size at most 3. So $(B',\mathcal T)$ is phantom-collapsible above 2.
5. $u\otimes g$ lies only in cells at $a_j$, of size 4 or 6, so $\mathcal C=\{u\otimes g\}$ is a top-shell 2-3 component. On each such cell the top four pieces sum to $0$, so the pair left after any one exact deletion sums to $0$: no reduction leaves a step, and the triple $\{u\otimes g,u'\otimes g,B_a\otimes g\}$ cannot be isolated, as no exact pair lies inside the $f_j$ triple. Coordinates are unique, so no shift exists. S3520 is respected: (b) holds. The route's "of the phantom-reduced hypergraph" was dropped in the seal, and restoring it does not help, since deleted pairs are not links there and $u\otimes g$ stays isolated.
6. Clause 1. In the chain, $u,u'$ have a 2-cell of ratio $-1$ and a 3-cell of ratio $+1$ in shell $2L+2$: $\mathrm{Hol}(P,T)=-1$, S2505(2a). This is a chord of the 2-cell cluster and it is the step, not redundant. If "horizontal fusion" is restricted to S3086's distinct components the clause is unrefuted but has no proof; $\mu_4$-holonomy is not even defined across a relation with $d_{l_3}\ne0$.
7. Proof of the standing clause 2. Run each $\ge4$-cell to a terminal state of S3726. If no step survives anywhere, every depth-$E_{\max}$ piece of a cell is paired with a link inside $\mathcal C$, with $d_as_a+d_bs_b=0$ by (F); cells of size at most 3 are as in S3520 item 2. So $\Delta_{\mathcal C}\equiv0$, a contradiction.

**S3526.** Repair on the strict reading.
1. Clause 1: on an effective 2-cell, (P) gives $e_a=e_b>2$ and (F) gives $s_a/s_b=-u_b/u_a$, so cycles telescope. S2204(2b) says this; S2505 does not.
2. Clause 2: put $w_l=c_l/u_l$. Each link gives $w_a-w_b\in R$, so $w_{l_1}-w_{l_2}\in R$ along a path in $C_p$. At $x\in\Omega_b$, $w_{l_1}(u_{l_1}s_{l_1}+u_{l_2}s_{l_2})(x)+c_{l_3}s_{l_3}(x)\in\varpi^{-2}R$. As $e_{l_3}>2$ the bracket is non-zero, of valuation 1 or 2, so $\delta\in\{1,2\}$. This is S2505(2) read pointwise, so rank 1 of the 3-cell is not needed. The DAG follows from strict decrease.
3. The route's reason is not this one. S2506 gives only the existence of a step, and a gap-$\ge3$ 3-cell with leaders in different clusters is not excluded by it; only "$l_1,l_2\in C_p$" excludes it.
4. Reading dependence. In the chain $L=2$ (multiplicity 3, so vacuously collapsible) the cell $\{B^0_a,u'^1_a,B^1_a\}$ has depths $(4,4,2)$ with two pieces above shell 2. If "effective 2-cell" counts pieces above shell 2, as the definition's $|T^*\cap H_{>2}|$ suggests, that cell and the 2-cell on $N^1_a$ form a cycle of holonomy $-1$, against clause 1.
5. If a link may run through a collapsed effective piece, "single uniform valuation" is unproved: the route's tie is for the effective depth, not for $e_l$. I found no instance.

## Flags outside the batch

- S3522's first proof pointer (route 14, Theorem 1.3) contains a false step; only `W2-J-note.md#sec-9` should be relied on.
- S3720's Description says S3522 uses it, while S3522's `uses` lists S3979 instead. Harmless, but the text is stale.
- S3979's Description is right that $\delta=2$ never occurs for non-colinear triples, so S3522's "$\delta\in\{1,2\}$" is weaker than the truth; users may cite $\delta=1$.
- Cards resting on S3525 clause 2 need the link set of "Clauses that stand"; S3526 uses S3525 only for the definition.
