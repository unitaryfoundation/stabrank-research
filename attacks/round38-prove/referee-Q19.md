# Referee Q19 (group P10)

Date 2026-10-31. Cards S4410-S4413; roots S3527, S3534, S2510. Proof pointer: `attacks/round38-prove/P10-note.md`. Verdicts are mine; I did not write these proofs.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4410 | Correct | yes | Both sides of clause 1 checked on $N$, each $F_b$ and off $A$; term counts $1+d+M-r$ and $M-r+1$ exact; clause 3 is a subtraction by S3721. $d=0$, $r=0$, $N=\emptyset$ pass. |
| S4411 | Correct | yes | Hull induction rederived: (b) gives $\bar g_j=\bar f_j$ on $D_j\cap W_j$, (a) gives a direct sum with $v$. Any other overlap with $A_j$ lies in $A_i$, so nothing is missed. Graph pullback is a stabilizer state. |
| S4412 | Correct | yes | Steps 0 to 7 rederived: star of cells, $\lambda$ constant on footprints, $e_b=e_p-\delta_b$, independence forces a shallow block, identity (3) pointwise, cost $r_p-1$ per block. Constant 2 tight at $M=2$. |
| S4413 | Minor | yes | Immediate from S4412(3) with coefficients $\gamma_l$. The sealed text cites S2508 without S4412's reading; repair in one line: cells inside $N_p$ have at most two pieces, as in S4412. |

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3527 | refuted, successor S4410 | yes | Examples A ($W_6$, $M=3$, $d_p=1$) and B ($W_7$, $M=4$) hold entry by entry. My Example E ($W_8$, $M=4$, $d_p=2$, all of $C_p$ active on both bridges) closes the prover's open case. |
| S3534 | cannot be proved as sealed, true core S4411 | yes | "Tree-compatible" appears nowhere else. Example C, a genuine S2200 forest, has equal fibres on every overlap and no affine section. S2202, S3528 are refuted. Clause 1 is unproved, not refuted: its undefined branch stays undecided. |
| S2510 | clause 2 undefined, true core S4412 | yes, with a caveat | "Propagating" is defined only for $r_p=2$ (S2201); $\beta^{\mathrm{nf}}$ needs $n_p$; clause 2 rests on refuted S2509. S4412 proves the core, but mixed footprints stay open, so the main branch is neither proved nor refuted there. |

## Clauses that stand

No card is below Minor, so all clauses stand. S4413 stands under the reading stated in its row.

## `uses` corrections

None. Each listed card is invoked, and nothing invoked is unlisted. S2500, S4190, S3721 are `refereed`; S0001, S0100, S2508 are definition cards. S4412 is a new card, cited by S4413.

## Notes

**S4410.** Clause 1: both sides vanish off $A$, give $n$ on $N$, $h_b$ on $F_b$. If $N=\emptyset$, $n$ is free and the formula still holds. Clause 2: $t=n\mathbf 1_A+\sum_bE_b+\sum_{l\notin C,\,l\ne l_b}c_ls_l$, so $1+d+(M-r-d)$ terms. Clause 3 takes $l_b$ from clause 2 and reads "form" as "are partitioned into"; then $h=t-c_{l_b}s_{l_b}$ on $F_b$ by S3721. Rechecked the Description ($\zeta=\pm i$ on a hyperplane is a Clifford phase) and the note's test ($n=1$, $h_F=0$, $E=\delta_B$).

**S4411.** Case (b): $o\in A_i\cap A_j\subseteq H_j$; for $w\in D_j\cap W_j\subseteq W_i$, $o+w\in A_i\cap A_j$, so the linear parts agree there and $\phi(d+w)=\bar g_jd+\bar f_jw$ is well defined. Case (a): $v\in D_j+W_j$ would give a point of $H_j\cap A_j$. Worry attacked: $A_j$ might meet another $A_{i'}$ with $f_{i'}\ne f_j$. It cannot: a point $z$ of that overlap has $z+o\in D_j\cap W_j\subseteq W_i$, so $z\in A_i\cap A_j$ and $f_{i'}(z)=g_j(z)=f_i(z)=f_j(z)$. Clause 2: $\iota^{-1}(\mathrm{supp}\,\tilde s_l)=A_{p(l)}$ exactly. $K=0$, $G=0$, $D=\mathbb F_2^k$ pass. All four tests in the note check.

**S4412.**
- Step 0: on $B_p$ only $C_p$ and $s_{b,1}$ on $F_b$ are active, since blocks are disjoint and $F_q\subseteq B_{p(q)}$. The reading of S2508 is the natural one ("form a connected 2-way overlap graph"); it gives $A_{p,j}$ pairwise disjoint for $j\ge2$.
- Step 1: $|B_{p_{j+1}}|=|F_{p_{j+1}}|\le|B_{p_j}|$ around a cycle gives $N_{p_j}=\emptyset$; the star on $r_p\ge2$ vertices gives $N_p\ne\emptyset$.
- Step 3: S4190(2) excludes rank 2 at depth at least 3; S4190(1) gives $n_{p,j}$ and $\theta_{p,j}$. I rederived (1) and $a_p(\lambda(x)-\lambda(x'))\in R$. Distinct elements of $\mu_4\cup\{0\}$ differ with valuation at most 2, so $\lambda$ is constant. Then (2), with $e_b\ge1$ before Step 2 is used at $b$.
- Step 4: the minimal-distance choice gives one top piece on $F_p$, against S2500.
- Step 5: at $F_b$ the contributions are $w_p(1-\lambda_b)$ and $w_b\hat\alpha_b$, and a child outside $\mathcal T$ has $\lambda_b=1$. The coefficient of $s_{r,1}$ is $\gamma_r^{-1}$, and independence finishes. The path bound gives $E\le2L+2$.
- Step 6, identity (3), checked on $N_p$, on $F_b$ for $b\in\mathcal T$, on reset $F_b$, on $B_b$ for $b\in\partial$, and elsewhere. Reset footprints need no (NM). Counts: root at most $\max(1,r_r-2)$; others at most $r_p-1$; $\partial$ costs 2 against one piece. So $\chi(t)\le M-|\mathcal P|+|\partial|$.
- Step 7: $\Sigma_0=1$ because $\mathcal T$ has one root; $M\ge2^{L+1}$.
- Ranges: $M=1$ cannot occur ($r_p\ge2$); $M=2,3$ force $E\le2$; $t=0$ is not rank-attaining; empty $\Omega_{p,j}$ cannot occur. I took $V(\mathcal G)\ne\emptyset$, so $\log_2M$ is defined.
- The remark that (NM) can fail only at $\lambda_b=-1$, $t=1-n_{p,j}$ is correct. Tests on note A of `referee-N69.md` recomputed: $\lambda_b=-1$, $I_p=\mathbf 1_{\Omega_3}$, and (3) holds.

**S4413.** $\iota$ is an affine injection, so $s''_l$ is a stabilizer state or 0. $B''$ is independent by S2508, so the coefficients are the $\gamma_l$, which lie in $K$ since $t^{(0)}$ and the $s''_l$ do. Then $\max_l(-v(\gamma_l))\le e(B'',t^{(0)})\le2\log_2M$. The word "(NM) of S4412" presupposes S4412's reading of S2508, which the sealed text does not repeat; record it in History. In the Description, $e_l\le-v(\gamma_l)$ needs $d_0\ge0$; $d_0$ is undefined in S3538.

**S3527.** The source of "unique-coverage atom" is route 14: $N_p=A_p\setminus\bigcup_{q\ne p}A_q$, cluster level, so several pieces of $C_p$ may be active there. Example A meets this. Checked: the six points of $\{q=1\}$, $b+c+d+e+f=a$, $P$ affinely independent, $\chi(t)=\chi(W_6)=3$. Example B: $W_7$ values, $A_1$ a flat, $T$ as stated.

*Example E (new; closes "Not settled" in the note).* On $\mathbb F_2^8$ put $a=e_1+e_2+e_3$, $a'=e_4+e_5+e_6$, $\Pi=\{a,e_1,e_2,e_3\}$, $\Pi'=\{a',e_4,e_5,e_6\}$, which are planes. Let $Q=\mathrm{aff}\{a,a',e_7,e_8\}$, a 3-flat because the four points sum to the all-ones vector, with coordinates $x\mapsto a+x_1(a+a')+x_2(a+e_7)+x_3(a+e_8)$, and $q=x_1x_2+x_1x_3+x_2x_3$. Then $\{q=0\}=\{a,a',e_7,e_8\}$. Put
$$s_1=\mathbf 1_Q,\quad s_2=(-1)^q\mathbf 1_Q,\quad s_3=\mathbf 1_\Pi-2\delta_a,\quad s_4=\mathbf 1_{\Pi'}-2\delta_{a'},\qquad t=\tfrac12s_1+\tfrac12s_2+s_3+s_4.$$
Values: at $a,a'$: $1-1=0$; at $e_1,\dots,e_8$: $1$; at the four points of $Q$ with $q=1$ (weights $5,5,7,7$): $0$. So $t=W_8$, $\chi(t)=4=M$ by S0030. $Q\cap\Pi=\{a\}$, $Q\cap\Pi'=\{a'\}$, $\Pi\cap\Pi'=\emptyset$. Take $C_1=\{s_1,s_2\}$ on $A_1=Q$, $C_2=\{s_3\}$, $C_3=\{s_4\}$. Bridge cells $\{a\}$, $\{a'\}$ have $T=\{s_1,s_2,s_3\}$, $\{s_1,s_2,s_4\}$: all of $C_1$, one non-zero bridge piece, $s_b=0$. $N_1=Q\setminus\{a,a'\}\ne\emptyset$ is unique-coverage. The reduced bridges have disjoint supports. $d_1=r_1=2$. The sealed conclusion reads $\chi(t)\le3$. False. Here $h=\mathbf 1_{\{a,a',e_7,e_8\}}$ is non-constant on $N_1$, so S4410 does not apply, as it must not. So the `doubt` in `plan-P10.jsonl` line 1 can be dropped: the strict reading with $d_p=2$ fails too.

**S3534.** Grep: "tree-compatible" occurs in no other card and not in route 14; "level hyperplane" occurs in no other card, and in route 14 only as $x_{\mathrm{level}}=j$. A bridge flat $F\times\{k,k+1\}$ lies in no level hyperplane, so that branch cannot cover the chains the clause title names. Example C recomputed: $t$, $\tilde t$, and fibres $y=0,0,\ell,0,1$ on $A_0,\dots,A_4$. It is also a strict S2200 forest: three blocks, $M=6$, independent by `succ-14-note.md` Section 1. Clusters must share a support, so they are $\{u,u'\}$, $\{B_a\}$, $\{v_a\}$. An affine $y$ vanishing on $\ell=0$ is $0$ or $\ell$; both fail. Example D: the four points sum to $e_y\ne0$; $i\cdot1/(1\cdot1)\ne\pm1$ excludes a stabilizer $c$. The rank-drop example for clause 2 checks. S2202, S3528 are `refuted`.

**S2510.** "Propagating": S2201 defines it through $\tau_p$ on $N_p$ and $F_b$ for bridge forests, and S2205 (in `uses`) quotes that. No card defines it for $r_p\ge3$; S2509 only says "propagating a 2-adic halving step". S4273 defines $c^{\mathrm{cut}}$ and $\beta^{\mathrm{nf}}$ only when $t|_{N_p}\equiv n_p$. So the claim is exact for clusters; at $r_p=2$ the word has a meaning, and S4412 gives the main branch of clause 3 there, with (NM) vacuous and every $N_p\ne\emptyset$.

## Flags

- S4412 is a new card, cited by S4413. I checked it here, so nothing is taken on trust.
- S3538 hypothesis (2): the parenthesis "bridge forest / level-stratified chain" is false by Example C, which is a strict S2200 forest.
- S2510 deprecation withdraws a case neither proved nor refuted (mixed footprints, $\lambda_b=-1$). The prover's `doubt` there stands; the coordinator must decide.
- S2508: record S4412's reading in History. Under a reading allowing larger cells in $N_p$, neither S4412 nor S4413 applies.
- S2203: the remark in S4412 checks. A forest with all $N_p\ne\emptyset$ is an instance with (NM) vacuous, so $e(B,t)\le2\log_2M$ holds; the middle bound $2L_{\max}+2$ does not follow, since $L$ here is not $L_{\max}$.
