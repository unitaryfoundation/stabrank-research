# W3-E report

## Scope and inputs

Id block S4070-S4079, used S4070, S4071, in `attacks/round35-repair/cards-W3-E/`. Plan: `attacks/round35-repair/plan-W3-E.jsonl`, 32 lines. No note file: both proofs are in the cards and in route 31 Lemma 1.1. Nothing was run. State read from the scratch copy. Route citations were checked by grep and by reading the cited proofs.

Headline: of the 38 root-user edges, 14 were never really invoked, 4 are dropped with the step lost on a stated card, 14 are re-pointed, and the 6 edges into S3206 end with that card refuted. Only S3206 and S3247 change status. No proved or refereed theorem loses anything. The real losses are two computations and steps of cards already `stated`.

## S2900(3) counterexample check

**Verdict: confirmed. S2900(3) is false as sealed.** Hand check of X3's example.

$A=\mathbb F_2^2\ni(x,y)$, $M=2$, $\tau_1=1$, $\tau_2=i^x(-1)^y$, so $\ell_2=x$, $q_2=y$, $u_2=x+2y$. Then $L(x,y)=(0,x)$ and $K=\{x=0\}$. On $F_0=K$: $D_0=I$, $\tilde\tau_{0,1}=1$, $\tilde\tau_{0,2}=(-1)^y$. For $F'=\{(0,0)\}$, $\chi=1$ and $v=(\frac12,\frac12)$: $v_1\tilde\tau_{0,1}+v_2\tilde\tau_{0,2}=\mathbf 1_{F'}\in\Sigma(K)$, so $v\in L_{\mathrm{char}}^{\mathrm{sub}}(\tilde V_0)$ and the clause claims $v\in L_S(V)$.

It is not. The function $t=\frac12(\tau_1+\tau_2)$ has $t(1,0)=\frac{1+i}2=\varpi/2\notin R$, so $t\notin L_V\supseteq L_S(V)$. Directly: $a+b\tau_2$ takes the values $a\pm b$, $a\pm ib$. If $ab\ne0$, equal modulus on all four forces $a\bar b=0$; two zeros would need $a=\pm b$ and $a=\pm ib$ at once, which is impossible; and the sums of squared moduli on the two pairs agree, so one zero in one pair forces one in the other. So $\Sigma(V)$ is the two rays of $\tau_1,\tau_2$, and $L_S(V)=R\tau_1+R\tau_2$.

Addition to X3. The proviso of the route's proof, "when $F'$ is an atom of $u$ on $A$", does not repair the clause: here $u$ is injective, so $F'=\{(0,0)\}$ is an atom and the conclusion still fails. The true condition is that $\sum_lw_l\tau_l$ vanishes on $A\setminus(x_a+F')$, and then the clause is a tautology. So there is no corrected clause (3) worth a card. At $K=A$ it is trivially true, which is all S2902 Case A needs.

Clauses (1), (2), (4) are true and rechecked by hand: S4070, S4071. Recommendation: `refuted`, `superseded_by: S4070`. Your brief asked for a report only, so that plan line carries a `doubt`. The user lines stand either way. They do lower refereed users to effective `proved` until S4070, S4071 get a referee; both repeat text already passed by referee 47.

Users of S2900, clause by clause:

| user | status | clause invoked | effect of (3) failing |
|---|---|---|---|
| S2902 | refereed | (1) in the proof; (4) in Case C; Case A has $K=A$ | none |
| S2904 | stated | (1); (3) in the proof of (2) | step lost at $\varepsilon(A_{M-1})=6$; real use, card already Gap |
| S2940 | refereed | none; clause 4 is direct in route 33 | none |
| S3024 | refereed | none (R12) | none |
| S3402, S3403 | refereed | none; route 08 cites S2900 only in its introduction | none |
| S3463 | stated | (1) | none directly; its clause 3 rests on S2904 |
| S3564 | stated | none; clause 2 lives on $K$ | none |
| S3882 | proved | (1) | none |
| S2950, S3023, S3224 | deprecated, deprecated, refuted | not live | none |

So S2904(2) is the only card that uses clause (3).

## Roots: X3 clauses

- **S2905.** `superseded_by: S3805` (first sentence of (2)). Clause (3) stands from S2165, S2220, but has no user, so no new card. Clause (2) with a separating coset or a full-rank flat is S2481(1), S2165(1).
- **S2906.** `superseded_by: S2580`. The true display is S2580(3) with exponent $s_{\mathbb R}(\mu_0)$. The closure bounds are S2103, S2163, S2221(3). No card needed; S3840 carries the same ceilings for the telescoping web.
- **S3224.** `superseded_by: S2580`, the one clause with a single home. Clause (1) lives in S0425, S2161, S2162, S2221, S2902, S3786, S3787; clause (2), third branch, is S2905(3).
- **S3386, S3387.** Refuted by succ-07, no successor, no line. Only stated cards used them.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2905 | none | S3369 | drop | - | Route 06 never cites it; Theorem 6.1 sums S3367 bounds. |
| S2905 | none | S3463 | drop | - | Punctured-cell card; S3463 is single-flat; its closure sentence is S2906's. |
| S2906 | none | S3369 | drop | - | Route 06 never cites it. |
| S2906 | none | S3383 | drop | - | Route 07 never cites it; all of S3383 is valuation arguments on $\Sigma_T$. |
| S2906 | (1), closure ceilings | S3463 | re-point | S2580 | Last sentence of (3). True ceilings are $s_{\mathbb R}(\mu_0)$. Sealed 8 at $\mu_0=8$ unproved; stays stated. |
| S2463 | (2), Dickson | S3463 | re-point | S3788, S3789 | W2-A's successors; same use as S3400. |
| S3224 | none | S3400 | drop | - | Route 08 names it only for the open regime. |
| S3224 | none | S3406 | drop | - | Route 08 names it only for the open regime. |
| S3224 | none | S3564 | drop | - | Route 16 never cites it. |
| S3224 | none | S3565 | drop | - | Route 16 never cites it. |
| S3386 | (3) | S3388 | drop | - | Refuted, no successor. Bound of (1), second bullet, has no proof; stays stated. |
| S3386 | audit target | S3389 | drop | - | A computation does not rest on it; stays stated. |
| S3387 | degree cascade | S3388 | drop | - | Refuted, no successor. Bound of (2) has no proof; stays stated. |
| S3387 | audit target | S3389 | drop | - | A computation does not rest on it; stays stated. |
| S3166 | (1), (2) | S3388 | re-point | S3983, S3984, S3985 | Cores of size 0, 1, 2. Size 2 only from depth $e_{\mathrm{sh}}+5$ (W2-J). |
| S3384 | Suite 5 | S3389 | re-point | S3700, S3701, S3702 | Surviving ranges; suite fixes $r=0$, no log; stays stated. |
| S3044 | (1), (2) | S3303 | re-point | S3898, S3899 | Swap-class compression and the $D_{k-1}$ bound. |
| S3144 | (1) | S3303 | re-point | S3967 | Degree drop on $A_T\cap\Lambda_k$. Stays stated: no cap on $r_1+3m_2$. |
| S3301 | (1) | S3303 | re-point | S3650 | Shifted-cone compression; (2) has no successor and is not needed here. |
| S2953 | none | S3322 | drop | - | Cited for a periodicity it does not hold; route uses S3320, S3321. Core S3673 goes in `related`. |
| S3362 | (1) | S3369 | drop | - | The step is S3703, already in `uses`. |
| S3246 | (1) | S3247 | re-point, stated | S4029 | Six-formula lock; four-set needs an unstated filter. Rerun needed. |
| S3162 | two-circle | S3522 | drop | - | S3979 already in `uses`; W2-J-note section 9 is the proof. |
| S3001 | none | S3325 | drop | - | Route 04 never cites it; stays stated for the boundary regime (succ-04). |
| S3101 | none | S3278 | drop | - | Theorem 7.4 counts over pair flats; S3101 is not invoked. |
| S3060 | (1), (2) | S3066 | re-point | S3750, S3924 | Laws 1, 2. Stays stated: nothing uses optimality. |
| S3061 | (2) | S3066 | re-point | S3900, S3926 | Law 3, sibling law. |
| S3062 | holonomy | S3066 | re-point | S3901, S3902 | Law 3; rooted forest only, undirected form false (W2-G E1). |
| S3063 | route 3.1(2) | S3066 | re-point | S3903 | Law 4; emptiness of pure cells has no proof. |
| S3064 | tree bound | S3066 | re-point | S3904, S3905 | Law 4, Lagrangian tail. |
| S3065 | bullets | S3066 | re-point | S3900 | Already a target; route 5.1(2) false. |
| S3200-S3205 | all | S3206 | refute | - | Suite 2 size false at $(d,c,d_0)=(4,2,2)$; Suites 2, 5 absent; S3205 false. Users all dead. |
| S3100 | arithmetic | S3831 | drop | - | $D_k(T_*)=O_k((\log n)^k)$ needs no card. New card, `new_card`. |
| S3164 | setting | S3700, S3701 | statement_replace | S3970 | Same $H$, $g_T^H$, indicators. `uses` already re-pointed in P4. |
| S3160 | setting | S3707 | statement_replace | S3970 | Same $H$, $T_*$, $M$, $g_T^H$. `uses` already re-pointed in P4. |

S3206: the hand count. Take $x_0=0$, $B=b+D$, $\dim D=2$ in $\mathbb F_2^4$, $b\notin D$. A 2-plane $U$ meets $B$ iff $\bar b$ lies in the image of $U$ in $\mathbb F_2^4/D$. The 16 complements of $D$ qualify, and 6 of the 18 planes meeting $D$ in a line qualify, so 22 in all. The sealed size $\left[{3\atop0}\right]_2$ is 1. That is W2-L's alternative (d), with a case inside the sealed $(d,c)$ list. Its users S3540, S3546, S3547, S3549, S3550 are all deprecated or refuted, so nothing live is tainted.

## Real losses

1. **S3206**, computation: no audit of S3200-S3205 survives, and none exists for S4012-S4024.
2. **S3247**, computation: demoted. The sealed four-value lock is the filtered case of S4029; clause 2 tests no $d_{\mathrm{cut}}$.
3. **S3388**: the $M$-free bounds of (1) and (2). S3386, S3387 are refuted with no successor, and S3985 stops at depth $e_{\mathrm{sh}}+5$.
4. **S3389**, Suite 5: nothing it claims about S3384-S3388 stands as sealed.
5. **S2904(2)**: the step from S2900(3), so the corank-1 reduction at $\varepsilon(A_{M-1})=6$ has no proof.
6. **S3463**, clause 3: the $\mu_4$ log law at $M=7,8$ and the ceiling 8 at $\mu_0=8$. Already stated; the proved ceiling is 10.
7. **S3066, S3303**: no proof of any law; re-pointing only removes taint. Both are candidates for deprecation, with S3693, S3902 as the true content of S3066.

Clauses lost with their roots, all without a live user: S2905(1) and the last sentence of (2); the parenthesis of S2906(2) and depth 6 at $\mu_0=8$; S3224(1)(iv), (2) branch $k=1$, and the bound $2\mu_0-2$ for $\mu_0\ge16$. S2905(3) is true and uncarded, one line from S2165, S2220.

## Flags not chased

- **S3406(2)** claims $\varpi^4\mathbf 1_Kt'\in L_S(V)$ from S2162. That is the failed lift again, and $\mathbf 1_Kt'$ need not lie in $V$. It does not list S2900. Stated.
- **S2902 Case C**, last branch at $M=8$: X3's flag. "Its dual ray is a subflat indicator in $L_S(V)$" may be the same lift. Not read further.
- **S2108** at $\mu=8$, **S2221(3)** "$8=2\lceil\log_28\rceil$": X3's flags, recorded only.
- **S3522**: W2-J asked for a `proofs` pointer to `W2-J-note.md#sec-9`; the schema has no field for it. Coordinator to add.
- **S3369, S3388, S3463**: sealed text still names deprecated ids in preambles. Sealed, stated, left alone.
- **S3831**: its Description cites S3100. Not sealed; left.
- **Route 31**, Lemma 1.1(3): the "atom" proviso is insufficient, as shown above.
- Status caution: S4070, S4071 are `proved`, so S2902 and its user S3024 read effective `proved` until a referee passes them.

## Plan checks

Done by eye and grep, no script run. 32 lines, each ending in `}`. Every `uses_remove` was read in the card's current `uses` in the scratch copy. Every target exists in the scratch copy or in `cards-W2-F/`, `cards-W2-G/`, `cards-W3-E/`. No cycle: the only cards using S3066, S3303, S3322, S3325, S3278, S3369, S3389, S3463 are S3304, S3326, S3331, S3333, S3334, S3339, S3354, S3356, S3357, S3464, S3540, S3544, none of them a target here; S4070, S4071 use only S0100, S2160, S2462. S3703 stays in S3369, S3979 in S3522.

Tool note. One compound read-only Bash call was denied, so I read the remaining cards with Read and used only single grep, sed and ls calls afterwards. I did not retry the denied call. `ledger/`, the scratch copy and the private directories were not touched.
