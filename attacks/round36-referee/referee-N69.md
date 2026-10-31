# Referee N69

Date 2026-10-30. Cards S2505, S2507, S2509, S2510, S3811. Proof pointer for all five: `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` (route 11). Verdicts written before any History section was read.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2505 | Correct | yes | Every formula and depth claim of (1), (2a), (2b) rechecked from the transport relation and the 3-cell relation; nothing beyond S4190(1) is needed. |
| S2507 | Minor | yes | Fixed-point algebra correct. Proof never derives the $c_{j_m}$ bound and $\mathcal D_{\mathrm{step}}$ is undefined; each repaired in one line, and $c_{j_m}\in R$ actually holds. |
| S2509 | Wrong | no | Two explicit counterexamples: $t$ non-constant on $N_p$ of a depth-4 halving block ($M=5$, $n=4$); $c^{\mathrm{cut}}_p=3>2$ for a partial cut ($M=32$, $n=6$), which also breaks the last inequality. |
| S2510 | Gap | unknown | Cell-constancy comes from the false clause of S2509; S2509(2) hypotheses unverified at terminal blocks; propagating undefined; level cuts need not be ideals; terminal depth $\le2$ unproved. |
| S3811 | Correct | yes | S2500 with cells of size at most 3 gives the 2-point intersection; each $l\in W_{\max}$ lies in a realised cell since $A_l\ne\emptyset$. |

## Clauses that stand

**S2509.**
- Clause 1, first sentence: a rank-2 cell in $\mathcal G_2(N_p)$ pins all of $C_p$ at depth $\le2$. Needs one line the route omits: a rank-1 edge has $c_a\omega+c_b\in R$, so depth $\le\max(\text{neighbour},0)$ spreads along the connected graph. The rank-1 cycle case holds vacuously (see Notes).
- Clause 1, what survives of the second sentence: if $C_p$ has depth $\ge3$, then $t$ is constant on **each** 2-way cell of $N_p$ (S4190), hence on all of $N_p$ when $r_p=2$. If $b$ is a child with 3-cell $\{p_1,p_j,s_{b,1}\}$, $e_k\ge1$, $e(C_p)\ge e_k+2$, then $t|_{F_b}$ is constant (S3809; $s_{p,1}$ and $s_{b,1}$ are constant on $F_b$).
- Clause 2, under its hypotheses: $\chi(t_{\mathcal I})\le|\mathcal I|+\sum_{\partial\mathcal I}c^{\mathrm{cut}}_p$; $\chi(t_{\mathcal G\setminus\mathcal I})\le\sum_qr_q$; and the first inequality of the display, $M-\chi(t)\ge\sum_{\mathcal I^\circ}(r_p-1)+\sum_{\partial\mathcal I}(r_p-1-c^{\mathrm{cut}}_p)$.
- $c^{\mathrm{cut}}_p\le2$ stands for $r_p=2$ with $\mathrm{ch}(p)\cap\mathcal I=\emptyset$: then $(t_{\mathcal I}-n_p)\mathbf 1_{Z^{\mathrm{cut}}_p}=(t_{\mathcal I}-n_p)\mathbf 1_{B_p}$, a combination of $\mathbf 1_{B_p}$ and $s_{p,2}$. The last inequality of the display stands whenever $c^{\mathrm{cut}}_p\le2$ for all $p\in\partial\mathcal I$.

**S2510.**
- Clause 1 holds, by a different and stronger argument: $\mathcal G$ has no directed cycle at all (Notes), so every component is a rooted tree.
- Inside clause 2, the implications: if the displayed inequality holds for all $k$ with $\mathcal I_k^\circ=\mathcal I_{k-1}$ and $\partial\mathcal I_k$ the level-$k$ blocks, then $S_k\ge2^k$, $|V(\mathcal T)|\ge2^{L}$, $M_{\mathcal T}\ge2^{L+1}$.
- Inside clause 3: $M\ge2^{\Delta+1}\Rightarrow2\Delta+2\le2\log_2M$, and $e^{\min}(V,t)\le e(B,t)$ (S0100; $B$ is a stabilizer basis of $V$).

## `uses` corrections

- **S2505.** Invoked and listed: S0100, S4190 (the proof's `S2122`(1)). S2204 is named for transport, but the path induction is in the proof and S2204 treats cycles $r\ge3$. Never invoked: S0001, S2100, S2120, S2500, S2501. S2503 is named in the Statement, only for a relation written out as hypothesis; no edge needed.
- **S2507.** The proof is pure algebra. Never invoked: S0001, S2204, S2205, S2500. S2505 and S2503 are named only as sources of instances. The repair for $c_{j_m}$ needs only $t\in R^{2^n}$ (S0100).
- **S2509.** Invoked, not listed: S2505 (sealed clause 1). Never invoked: S2126, S2201; S2200 only through S2508.
- **S2510.** Never invoked: S0921, S2126, S2200, S2201, S2202, S2203, S2204, S2500. The route's S2502 is S3808 in `uses`; fine.
- **S3811.** No change.

## Notes

**S2505.**
- Transport: S4190(1) with $\omega_0=\tau_{l_{m-1}}/\tau_{l_m}$ gives $c_{l_{m-1}}\omega_m+c_{l_m}\in\{0\}\cup\mu_4$. At $s=2$: $-\omega_1\omega_2c_{l_0}+c_{l_2}=\eta_2-\omega_2\eta_1$, matching $(-1)^{s-1}\prod\omega_m$.
- (2a): $c_j=\eta'_P+\zeta_{ij}c_i$ gives the stated $c_j$. For $e_k\ge1$ the term $c_k\zeta_{kj}$ dominates, so $e_i=e_j=e_k+2$. (2b): same with $v_\varpi(1\mp i)=1$; $e_j$ follows from $c_j=\eta'_P-\zeta'_Pc_i$.
- Numeric check: counterexample A below has $(i,j,k)=(p_2,p_1,b_1)$, $\mathrm{Hol}=-1$, and (2a) returns $c_i=-\frac14$, $c_j=\frac14$.

**S2507.**
- Telescoping checked: the cyclic system $\pi_mx_m+\omega_mx_{m+1}=\tilde\rho_m$ has determinant $\Pi_{\mathrm{cyc}}-(-1)^r\Omega_{\mathrm{cyc}}$. Other $c_{i_m}$ follow forward from $\omega_mc_{i_{m+1}}=\tilde\rho_m-\pi_mc_{i_m}$, or by rotating indices.
- Repair 1: the hypotheses contain no relation for $c_{j_m}$ and the proof just says "hence". At $x\in\Omega_{T_m}$, $c_{j_m}\tau_{j_m}(x)=t(x)-c_{i_m}\tau_{i_m}(x)-c_{k_m}\tau_{k_m}(x)\in R$. So $c_{j_m}\in R$, stronger than the sealed depth $\le2$.
- Repair 2: $\mathcal D_{\mathrm{step}}(t)$ is defined nowhere (card, route, ledger). Read it as: vertices the pairs of depth $>2$, arcs the two bullets. Then the theorem excludes cycles directly.
- Caution: the sealed bullet demands $\rho_m\in R$. S2503(3) gives $(1\pm i)\zeta_1c_i=-c_k\omega_++\rho$ with $\rho=\frac12(1\pm i)(\eta_+-\eta_-)$, and $v_\varpi(\rho)=-1$ when exactly one $\eta_\pm$ vanishes. Such a step is not an instance despite the parenthesis; there the cycle bound reads depth $\le1$. The DAG conclusion survives anyway.

**S2509.**
- A, setup: $n=4$, $(u,y,z,w)$. $B_p=\{w=0\}$ root, $F_b=\{u=0,y=1,w=0\}$, $B_b=\{u=0,y=1,w=1\}$, $\Omega_2=\{u=y=w=0\}$, $\Omega_3=\{u=1,w=0\}$, so $N_p=\Omega_2\sqcup\Omega_3$. Pieces: $p_1=\mathbf 1_{B_p}$, $p_2=(-1)^y\mathbf 1_{\{u=w=0\}}$, $p_3=\mathbf 1_{\Omega_3}$, $b_1=-\mathbf 1_{F_b}+\mathbf 1_{B_b}$, $b_2=(-1)^z\mathbf 1_{B_b}$.
- A, legality: cells $\{p_1,p_2\}$ on $\Omega_2$, $\{p_1,p_3\}$ on $\Omega_3$, $\{p_1,p_2,b_1\}$ on $F_b$, $\{b_1,b_2\}$ on $B_b$. Block phase $\tau_p\equiv1$. On the coordinates $(\Omega_2,F_b,\Omega_3,B_b^{z=0},B_b^{z=1})$ the pieces are independent (determinant non-zero: $p_3$, then $(p_1,p_2)$, then $(b_1,b_2)$), so $M=5$.
- A, failure: $t=\frac14p_1-\frac14p_2+\frac34p_3+\frac12b_1+\frac12b_2$ has values $0,0,1$ on $\Omega_2,F_b,\Omega_3$ and $\frac12(1+(-1)^z)$ on $B_b$, so it is $0/1$. Depths $4,4,4,2,2$. The 3-cell has rank 1 and $P=(p_2,p_1)$ has $\mathrm{Hol}=-1$: exactly S2505(2a) with $e_k=2$. Yet $t|_{\Omega_2}=0$, $t|_{\Omega_3}=1$, so $t|_{N_p}$ is not constant. No reading of "propagating" escapes.
- A, deeper: inserting a block gives $q\to p\to b$, $r=3,2,2$, $M=7$, coefficients $(\frac18,-\frac18,\frac78;\frac14,-\frac14;\frac12,\frac12)$, depths $(6,6,6;4,4;2,2)$, so $e_k=4\ge3$ does not rescue it. Source of the error: $N_p$ is one cell for $r_p=2$, but $r_p-1$ cells in general, with independent constants.
- B, setup: $n=6$, $(x,w)$, $x\in\mathbb F_2^5$; $O$ the 16 odd-weight $x$. Root $B_p=\{w=0\}$, $s_{p,1}=\mathbf 1_{B_p}$, $s_{p,2}=(-1)^{|x|}\mathbf 1_{B_p}$. Child $b_0$: $F=\{u,v\}\times0$, $B=\{u,v\}\times1$, $u=11100$, $v=11111$, $s_{b_0,2}=\delta_{(u,1)}-\delta_{(v,1)}$. For each of the other 14 points $x\in O$ a child $b_x$: $F=(x,0)$, $B=(x,1)$, $s_{b_x,2}=\delta_{(x,1)}$. All bridges have $\alpha=\gamma=1$. All $r=2$, $M=32$.
- B, legality: independence: at $(u,1),(v,1)$ the $b_0$ coefficients vanish; then $(u,0)$ and even points kill $\lambda_1,\lambda_2$; then each $b_x$. Take $t=\frac12s_{p,1}-\frac12s_{p,2}=\mathbf 1_{O\times0}$, $\mathcal I=V(\mathcal G)\setminus\{b_{e_1},\dots,b_{e_5}\}$, $\partial\mathcal I=\{p\}$, $\mathcal I^\circ$ the 10 children in $\mathcal I$. All hypotheses hold: $n_p=0$, $g_b=1$, $n_b=0$.
- B, failure: $t_{\mathcal I}=t$, so $(t_{\mathcal I}-n_p)\mathbf 1_{Z^{\mathrm{cut}}_p}=\mathbf 1_{\{e_1,\dots,e_5\}\times0}=W_5\otimes|0\rangle$, and projecting $w$ gives $c^{\mathrm{cut}}_p=\chi(W_5)=3$ (S0030). So "$\le2$" fails. Also $\beta^{\mathrm{nf}}=0$ while the middle term is $10+(1-3)=8$, so the last "$\ge$" reads $8\ge10$. The route's "$\le2$" is inherited from S2202, whose argument treats $\mathbf 1_{Z^{\mathrm{cut}}}$ as if it were $\mathbf 1_{B_p}$.
- $Z^{\mathrm{cut}}_p$ is undefined in the sealed text; I used the route's $\bigsqcup_{b\in\mathrm{ch}(p)\setminus\mathcal I}F_b$. Also $s_{p,1}$ is active on all of $B_p$, so every 2-way cell on $N_p$ contains it: $\mathcal G_2(N_p)$ is a star and has no cycles, so the $\mathrm{Hol}(\gamma)$ parts of clause 1 are vacuous.

**S2510.**
- No directed cycles: $|B_{b}|=|F_{b}|\le|B_{p(b)}|$ forces equality around a cycle, so $F_{p_{j+1}}=B_{p_j}$ and $N_{p_j}=\emptyset$, contradicting a connected graph on $r_p\ge2$ pieces over $N_p$. A self-loop contradicts $F_b\sqcup B_b$. The route's proof via S2507 and S2205 does not fit (S2205 is $r_p=2$; S2507 needs step relations), but the clause is true.
- Gap 1: applying S2509(2) needs $t|_{N_p}$ constant on every block of $\mathcal I_k$. The route gets this from S2509(1), false for $r_p\ge3$ (counterexample A).
- Gap 2, $k=L$: boundary blocks are terminal. Pinned by a rank-2 cell, they need not have $t|_{N_p}$ constant, so S2509(2) does not apply. If they do and are leaves of $\mathcal G$, then $c^{\mathrm{cut}}=0$, $\beta^{\mathrm{nf}}=0$, and the sealed inequality says $0\ge1$: that is, no rank-attaining $t$ has such a tree. Nothing proves that.
- Gap 3: "propagating" has no definition for clusters. $\mathcal I_k$ is an ideal of $\mathcal G$ only if $\mathcal T$ starts at a root of $\mathcal G$, yet the card allows internal roots. $\mathcal I_k^\circ$ needs $\mathrm{ch}_{\mathcal G}(p)\subseteq\mathcal I_k$, not $\mathrm{ch}_{\mathcal T}$.
- Gap 4: the last "$\ge$" of S2509 needs $c^{\mathrm{cut}}_p\le2$ or $r_p-1-c^{\mathrm{cut}}_p\ge0$; for $r_p\ge3$ only $c^{\mathrm{cut}}_p\le r_p$ is available on level cuts.
- Gap 5: "terminal block depth $\le2$" and every deep block having a step child are asserted. S2201(3) covers $r_p=2$ only. 2-way footprints (allowed by S2508) carry no step.
- Possible repair, unchecked: interior blocks may still save at least 1 each, which would keep $M\ge2^{L+1}$. I found no rank-attaining counterexample; deciding one needs an exact lower bound on $\chi$.
- $|V(\mathcal T)|\ge2^{L}$: the route's reason (children counts) is wrong; the right one is level size $\ge\beta^{\mathrm{nf}}\ge|\mathcal I_{k-1}|$.

**S3811.**
- $T_{\max}=T\cap W_{\max}$ and $e_T=E_{\max}\ge1$, so S2500 gives an even positive size, hence 2 since $|T|\le3$. For $l\in W_{\max}$ pick $x\in A_l$; then $T(x)\ni l$ is realised. So $l$ has a neighbour. The sealed component clause follows. Independence is not needed (stabilizer states are non-zero), but it is harmless.

## Flags outside the batch

- S2202: counterexample B is a coordinate-free bridge forest, so sealed "$c^{\mathrm{cut}}_p\le2$" and its last "$\ge$" fail for ideals with $\mathrm{ch}(p)\cap\mathcal I\ne\emptyset$. They stand when $\mathrm{ch}(p)\cap\mathcal I=\emptyset$.
- S2203: its proof applies S2202 at $k=L$ without checking $t|_{N_p}$ constant on terminal blocks; same issue as S2510 gap 2.
- S2508: "allowing arbitrary cycles" is vacuous, both for $\mathcal G_2(N_p)$ (a star) and for $\mathcal G$ (no directed cycles); "native pieces" is undefined.
- S2205(1): vacuous, since propagating cycle edges have $N_{p_j}\ne\emptyset$, which the size count forbids.
- S2503(3) users: Regime III steps need not satisfy $\rho\in R$, so S2507 does not apply to them verbatim.
