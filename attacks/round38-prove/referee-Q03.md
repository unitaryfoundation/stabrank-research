# Referee Q03 (round 38, group P02)

Independent referee of `attacks/round38-prove/P02-note.md`. Date 2026-10-31. Every cited clause was reread on its card. All cited cards are `refereed`, except S4331, new this round and also checked in this batch.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S3366 | Correct | yes | Clause 1: pigeonhole on the off-layer flat $c_1=c_2=1$ of size $2^{p-3}$. Clause 2: S2620(3), S4103(3)(a) on $F'$, off-layer count rechecked in all three $s'$ cases. No degree hypothesis needed. |
| S4330 | Correct | yes | S3708 per hub, $0<B(T_0)\le B$, union bound, $|\mathcal T|\le\binom M{m_0}$. Rate: $\log M=O(\log n)$ and $M^{m_0}B^k=o(n^k)$. |
| S4331 | Correct | yes | Reduction $(*)$ at scale $\varpi^{e_{l_3}}$ recomputed: leader sum valuation $D$ or $\ge D+1$, so $w$ is constant; congruence mod $\varpi^2$ gives the parity in each case. Proportional columns exclude Hadamard. |
| S4332 | Correct | yes | Off $U\cup\mathrm{Ov}_5$ a point of $B_{Q,a}$ has $T_{\mathrm{deep}}=Q$ and S4331 separates atoms by $\pi_Q$. S3621 hypotheses rechecked with $a_\#$. Cap: non-Hadamard, $\bar\epsilon=2$, $\dim B_{Q,a}\ge\dim A_Q-1$. |
| S4333 | Correct | yes | $v(d_r(N))\le v(d_{\mathrm{top}}(N'))$ by Smith factorisation, then S3623 depth, selection, fibre codimension, subadditivity. Table $2,4,4,6,8,10$ agrees with S3840, S2162(1), S4243(1). $2M^{\mu_0}$ count checked. |

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3265 | Refuted: locks false under every reading of undefined $[v_l]$ | yes | $[v_l]$ has no definition in the card, its `uses`, or the route. Examples B, C recomputed entry by entry: $z_4-z_3$ unlocked at (2,2,1,1); three parity tuples at (3,3,2,1). Types hold under both readings. |
| S3276 | Sealed text fails; true core is S3624, S4333 | yes | $D_k(d)\le\binom dk$ is false for every $d$ (S0041). Web S3263 is deprecated. Depth $e_{\mathrm{sh}}+3$ at $m=4$ fails in phase form; the sealed cap fails at $k=9$, $n=65$ with $a_N$. |

## Clauses that stand

S3265: under the reading with valuation Types, the lock of $z_2$ alone is S2943(2). S3276: the rate $o(\binom nk)$ survives with $D_k$ in place of $\binom\cdot k$.

## `uses` corrections

- S3366: the proof invokes exactly S2620, S2621 (notation), S3360, S3703, S4103, S4302. S0425, S2142, S2240, S2303, S2822, S2882, S3365 are not invoked. Agrees with the prover.
- S4330-S4333: `uses` are exact. S4332 lists no S3626 and needs none. $h$ and $D_k$ come through the setting of S3624.

## Notes

**S3366.** Reading $\dim\emptyset=\max\emptyset=-1$ is the convention of S3708. $M=1$: then $\Lambda_k$ is a flat and $p\le2=B$; tight at $n=2$, $k=1$. Clause 2 hypothesis at $M=1$ is unsatisfiable, since $Y\ne\emptyset$ forces $M>|T|$. Numerics rechecked: $u\ge\lceil\log_2M\rceil+\delta+2$ uses $T_*\ge1$; at $s'\ge2$, $s'\le d'+1\le(u+1)+(3m-3)\le3\cdot2^{u-2}$. Dimension of $F'\cap A_{l'}$ follows from its size, a power of 2.

**S4330.** $B(T_0)\ge2$, since $d\ge-1$. Setting is S3970, so S2621, with no restriction on $k$. Empty $E_{T_0}$, empty $A_{T_0}$, $\mathcal T=\emptyset$ are all fine.

**S4331.** $E\ge2$ in both cases: (a) uses $e_{l_4}\ge e_{\mathrm{sh}}+1$. Tests rerun: (4,4,2,1) with $\hat u=-i$ forces $\xi=\pm1$; (4,4,2,2) forces $\omega=\pm1$; (3,3,1,1) shows $E=1$ fails. Depths and parities are unchanged by S2342(1), which only moves a constant in $\mu_4$.

**S4332.** Level 4 selection does not feed back: $e(Q,a)$ depends on level 3 only. $\pi_Q$ separates active atoms: $z_2,z_3$ fixed in (a), $z_2,z_4-z_3$ fixed in (b). Case $\Lambda_k\subseteq E$ handled by layer independence. $T\ge k$ holds for S2240, including $a_\#=0$ at $n=k$.

**S4333.** $s_{\mathbb R}$ is non-decreasing by the definition in S4104, and $s_{\mathbb R}(3)=2$. Hand check of $s_{\mathbb R}(6)=6$: $z=(1,1,1,1,2,2)$ gives $8\mid d_6$, and $\det B\le5$ gives the upper bound. $t\ge t_3\ge T$ is needed for $D_k(T)\le D_k(t)$ and holds.

**S3265.** Term check: `P}^2` occurs only in S3261, S3264, S3265, S3279 and route 01, none with a definition. The route's one property is line 257: $[v_1]=[v_2]$ gives $q_1-q_2$ affine. The prover's $\theta$ factor keeps each $v_l$ non-zero, as $\mathbb P^2$ requires.
Example A: $g=\varpi^{-2}\theta(1+i^{x_1})(1-(-1)^{x_2x_3})$, zero at $0$, $e_1$; $z_2$ differs. Example B: $\tau=(1,-1,1,-1)$ at $e_1+e_2$, $\tau=(1,1,i,-1)$ at $e_3$, $g=0$ at both, $z_4-z_3=x_3$ differs. Example C at $0,e_2,e_1$: $\tau=(1,i,i,-1),(1,i,-i,i),(1,-i,1,i)$, $g=0$ at all three, tuples $(1,1,0),(1,1,1),(1,0,1)$, so only $z_2$ is locked and $r_{\mathrm{lock}}=1$. All $u_l=1$ in B, C, so these are already normalized for S2342(1). Example D: at $k=3$ use $e_1+e_2+e_3+e_6$ for the pattern $(1,1)$, since the prover's weight-3 point would be on the layer. Then $\tilde c=0$ (no 2-cells), no active 3-atoms, $g_l=c_l=\frac14$, depth 4.

**S3276.** Fault 3 is the literal falsity: $D_k(d)\ge\binom dk+1$ for $k\ge1$, and the odd-weight flat bars an in-layer reading. Fault 2 sharpened: $k=9$, $\mu_0=4$, $n=65$, Example D, $e_{\mathrm{sh}}=0$. Then $a_N=35$, $T_*(2)=57$, $T_*(3)=61$, $T_*(4)=66$. Depth 4 and $\dim A_{Q,0}=65\le66$ leave the atom unselected at $a_N$, while $65>T_*(3)+3=64$ breaks the sealed cap. In the sealed constant web the coefficient is undefined on this atom, so this is a phase-form statement.

## Flags

1. S4332 cites the new card S4331, taken as given there and checked here. No other new card is used.
2. S4331 Description: "gap 1 fails in (b) at (2,2,1,1)" also violates $e_{l_3}\ge e_{\mathrm{sh}}+2$, so it does not isolate the gap. An isolating example, not sealed text: depths (3,3,2,2), $c=(\varpi^{-3},\varpi^{-3},\varpi^{-2},\varpi^{-2})$, $\tau=(\theta,-\theta(-1)^{x_1},\theta i^{x_1},-\theta)$, $g\equiv0$, $\lambda_4-\lambda_3=x_1$.
3. S3276 fault 2 depends on $a_N$: with $a_\#$ the same atom is selected ($T_*(4)=40<65$ at $k=9$), and $t_m$ of S4333 at $\Delta_m=0$ lies below the sealed cap once $a_N-a_\#\ge\frac k2(s_{\mathbb R}(m)-m+1)+1$. The depth is what is false, not the rate.
4. Note P02, Example D says "three at off-layer zeros" without a point; see the $k=3$ repair in the notes. S3265's verdict is unaffected.
