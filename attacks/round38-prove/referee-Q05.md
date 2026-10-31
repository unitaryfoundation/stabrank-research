# Referee Q05 (round 38, group P03)

Referee of `attacks/round38-prove/P03-note.md`, independent of the prover. Nothing was run. Every cited clause was read on its card. `attacks/dicke-program/` and `writeup/dicke-proxy/` were not opened.

## Verdict table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4340 | Correct | yes | All three regimes redone: S4341(1) for $\zeta$, valuations for $\eta$, parity modulo $\varpi^2$ at $\delta_{34}=1$, depth of $\gamma$, (R6) for vanishing. Case (iii) is S3321(1) with S3672 clauses 2, 4. |
| S4341 | Correct | yes | Part 1: gap-1 parity subtraction and S3664(3) redone; a constant ratio gives proportional columns. Part 2: S2400(1) leaves 2 or 4 leaders; rank 4 forces $f=c$; $\epsilon=4$ bounds the depth. |
| S4342 | Correct | yes | The split on $\lvert J\rvert$ is exhaustive; S2940(3) places the flats; coefficients telescope to $f$; the definition of clean closes $\lvert J\rvert=4$. Clause 2 is ultrametric, S3622, S4341(2). |
| S4343 | Correct | yes | S3621(1) hypotheses checked with $e_\alpha=\max(0,-v(b_\alpha))$ of S3620; every piece clears its threshold; $\Lambda_k\subseteq E$ handled apart; the Hilbert bounds are subadditivity plus S4342(2). |
| S4344 | Correct | yes | Reduction modulo $\varpi^3$ gives clause 1; the ultrametric inequality on S2240(1) gives clause 2, vacuously at $\tilde c=0$; S3750's $\eta$ is $\eta^*$, which gives clause 3. |

## Roots

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3325 | Formula $D\tau_{l_4}$ false on the boundary; successor S4340 | yes, with a caveat | Example checked entry by entry: $\Delta_d$ is no constant multiple of $\tau_{l_4}$ on one slice. Caveat: "produced by S3330" has no referent, and meeting $\dim W_T=4$ needs the split in note 6. |
| S3322 | $c_0(x)$ undefined, readings differ; S2953 has no periodicity; core S3673 | yes | $c_0(x)$ is absent from the card and its `uses`. Tautological reading and false reading ($\tilde c=i$) both checked. S2953 has no such periodicity. Constancy is refereed S3673. |
| S3332 | Clause 2 misses slices and its type claim is false; core S4345, S4346 | yes, for clause 2 | Sum $0$ at slice $(+1,+i)$ and sum $-\varpi$ at depths $12,10,8,6$ checked; effective profile $(3,3,3,3)$ is neither type. The index point is incompleteness, not falsity. S4345, S4346 not refereed here. |

## Clauses that stand

All five cards hold in every clause.

## `uses` corrections

- S4340: add S3622. The sealed text cites it for $\Omega_{Q,a}^\circ$; it is reached today only through S4341.
- S4343: add S3622. The sealed $\mathcal{R}_4''$ is defined through the Hadamard atoms of S3622; it is reached today only through S4342.
- S4341, S4342, S4344: none. Every listed card is invoked, and nothing is missing.

## Notes

1. **S4341(1).** At $\delta=1$, $e_3>e_4$: $w_+=1+\varpi^2(r_1+ir_2)$, $w_-=-i+\varpi^2(r_1-ir_2)$ recomputed. The bound $\varpi^{e_3}M\subseteq\varpi^2R$ uses $e_3>e_4\ge e_{\mathrm{sh}}+1$. So $\eta(x)-\eta(y)\equiv\varpi$ modulo $\varpi^2$, against (R5). At $e_3=e_4$, $\delta=1$: if $\zeta_1=+1$ at $x$ and $-1$ at $y$, then $\zeta_2'\in\{\pm i\}$ by (R5), so $e_{\mathrm{eff}}\ge e_1-2\ge e_{\mathrm{sh}}+1$, against S3664(3). Reference column: changing $l_1$ in S3622 only flips row signs, so "Hadamard" does not depend on it.

2. **S4340.** Case (ii) at $\delta_{34}=1$ forces $e_3=e_{\mathrm{sh}}+3$, $e_4=e_{\mathrm{sh}}+2$. Recomputed: $\varpi^{e_3}\tilde c(x)=\varpi(1+\varpi^2(r-is))$, $\varpi^{e_3}\tilde c(y)=\varpi(-i+\varpi^2(r+is))$. So $\tau_{l_4}\overline{\tau_{l_3}}\equiv1$ at $x$ and $\equiv i$ at $y$ modulo $\varpi^2$, against (R5). The three regimes are exhaustive and exclusive. In case (iii), $A_{Q,a}=A_{T,a(b)}$ holds because both are the fibre of the same parity map through a point of the atom.

3. **S4342, clause 1.** Checked at $\lvert J\rvert=4$: a 3-flat through $x$ makes $(J,a_0)$ not clean by definition, so $x$ is either telescoped (in $\mathcal{H}_4$) or in $\mathcal{E}_4$. At $\lvert J\rvert\ge5$ the definition of $\mathcal{O}$ does all the work. At $\lvert J\rvert\le2$, S3921(2) needs $d$ admissible, which is assumed; condition (c) is used only here. If $g=0$ on a 3-atom then $f=\tilde c$, so $\Delta_d=0$ and the atom was clean: no contradiction with the selection rule. The prover's test with $f=(-\frac12,0,0,\varpi^{-2})$ was recomputed.

4. **S4342, clause 2.** Hadamard case: $f=c$ by S4341(2), $Q\subseteq H_{\mathrm{top}}$, so $\tilde c_l\in M$; the 3-level terms have depth at most $e_{\mathrm{sh}}+2<e$, so $v(g_l)=-e$ for every $l$. The sealed equality $e(Q,a)=e$ holds. A Hadamard atom with no piece in $H_{\mathrm{top}}$ is clean, so $\mathcal{R}_4''$ sits at the two depths only.

5. **S4343.** $T^\flat=T_\#(e_{\mathrm{cut}}+2)$ is immediate from S3920. $a_\#\ge\min(k,\lceil\log_2\lvert P\rvert\rceil)$ because $\lvert P\rvert\le\binom nk$. $e_\alpha\le e(Q,a)$ because $e(Q,a)$ is the maximum over $l$ of the same quantity. $D_k$ and $T_\#$ are monotone. With no $H_{\mathrm{top}}$ every atom is clean and the card reduces to $\binom nk\le\lvert L\rvert D_k(T_*)$ at depth $\le e_{\mathrm{cut}}+2$, as S3621 alone gives.

6. **S3325.** $e_{\mathrm{sh}}=0$, $c=(\varpi^{-4},\varpi^{-4},\varpi^{-3},\varpi^{-2})$, phases $1,i,-i,-i(-1)^{x_1}$. Sum: $\varpi^{-3}-i\varpi^{-3}=-i\varpi^{-2}$, plus $-i\varpi^{-2}(-1)^{x_1}$, which is $-\frac12(1+(-1)^{x_1})$. Values $-1,0$ on blocks of dimension $n-1>T_*$, so S3688 applies. Reading $\zeta_{34}$ by the S3660 formula gives $\zeta_{34}=-1$; with $d_{l_3}=1$, others $0$: $D\tau_{l_4}=i(-1)^{x_1}$ against $\Delta=-i$, wrong at $x_1=0$. The note's $d=(c_1,c_2,c_3,0)$ is S3670's root shift with $r=0$, and gives $\gamma=\varpi^{-2}$ and the same failure.
   - Caveat 1: sealed "$d_u\in M$ produced by a forest elimination (S3330)" has no joint referent. $d=(0,0,1,0)$ meets the first half, the root shift the second, and S3330 is refuted. Both natural readings fail; the literal conjunction is empty of content (S3670 records that $d=0$ satisfies S3330 literally).
   - Caveat 2: $\dim W_T=4$ is undefined in the card and its `uses`. S3334 reads $W_T$ as a sum of four normal spaces, which vanishes when all $A_l=\mathbb{F}_2^n$, and S2940's $W_T$ has dimension $3$. The example repairs for the first reading: split piece $j$ into two pieces on $\{y_j=0\}$, $\{y_j=1\}$, with $y_1,\dots,y_4,x_1$ distinct coordinates and $n\ge\max(T_*+2,5)$. The function is unchanged; take $T$ on $y=0$; the points $0$ and $e_{x_1}$ are off $\Lambda_k$ since $k\ge2$.

7. **S3322.** $A=1-\varpi^{-4}+i\varpi^{-3}$; $c_{l_2}=\varpi^{-7}(1+\varpi^3(1-\varpi^4-i\varpi))$ is normalized. Sum $=A+\varpi^{-4}-i\varpi^{-3}=1$. Then $\tilde c_{123}=1+i\varpi^{-3}$, $\zeta_{34}=-i$, $\tilde c_{1234}=i$, and $\tilde c\,\tau_{l_4}=1$; $i\not\equiv1$ modulo $\varpi^3$. The route's Theorem 2.1 has no $c_0$ either. Comment: "sealed $R=\mathbb{Z}[i]$" is harmless on a non-empty slice, since $\tilde c\in\{0\}\cup\mu_4$.

8. **S3332.** $m=2$: $2\varpi^{-4}+(i-1)\varpi^{-3}=-i\varpi^{-2}+i\varpi^{-2}=0$. The route's labels are $\zeta_1=-1$, $\zeta_2=+1$, $\zeta_3=+i$, $\zeta_4=-i$, so $+i$ is outside $\{1,2\}$. This shows clause 2 is incomplete, not false: the clause asserts nothing about uncovered slices. $m=4$: $c_{2r}=\varpi^{-e}(1-\varpi^{e-3})$ is normalized for $e\ge6$; pair sums are $\varpi^{-3}$; $4\varpi^{-3}=-\varpi$. The slice label is $(1,1,1,1)$, which is covered, and the profile $(3,3,3,3)$ fails the card's own strict Type A and Type B. This is the real failure.

## Flags outside the batch

- New cards taken as given where cited: S4341 (by S4340, S4342) and S4342 (by S4343). Both are refereed in this batch.
- S4345, S4346 carry the S3332 core and S4347 the S3333 core. They are not in this batch, so root S3332 is confirmed for clause 2 only.
- S4341's title drops the qualifier of sealed clause 2. Hadamard atoms also occur on cells missing $H_{\mathrm{top}}$: $e_{\mathrm{sh}}=0$, $c=\varpi^{-1}(1,1,1,1)$ with Hadamard rows has sums $4\varpi^{-1}$ and $0$. Titles are not sealed; fix the title or leave it.
- S3331 also has $c_0(x)$, undefined (grep of `ledger/cards/`). It is not in my list.
- Round 38 note, section S3322: the remark on $\mathbb{Z}[i]$ versus $\mathbb{Z}_{(2)}[i]$ is not a reason for failure; see note 7.
