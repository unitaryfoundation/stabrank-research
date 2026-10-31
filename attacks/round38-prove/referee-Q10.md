# Referee Q10, group P05

Round 38, date 2026-10-31. Independent referee of the prover's note `attacks/round38-prove/P05-note.md`. All checks by hand, no scripts.

## Verdicts

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4365 | Correct | yes | All four clauses are unit algebra over $\mu_4$, rechecked term by term; clause 3 is S2240(1) on a pure cell. Only a `uses` addition for the symbol $C_Q^{\mathrm{deep}}$. |
| S4366 | Correct | yes | Clauses 1, 2 rederived. Clause 3 family checked on all 10 rank $\le1$ values of $\beta$; null space recomputed by Fourier inversion; $x=(0,v_y)$ gives $\tilde I_1=\emptyset$. No cards needed. |

## Roots

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3354 | "Exact hyperplane" false; lock needs $+3$; clause 2 rests on refuted cards, undefined terms | yes | Example checked entry by entry: decomposition legal, equation reads $1=1$ on all of $F\cap A_T$. S3689 $m=4$ breaks containment at $+2$. S3348, S3351 refuted; "1-flat", "coalesce" undefined in card and `uses`. |
| S3388 | $\mathrm{Ov}^{\mathrm{vis}}$, $d_0^*$ undefined; cites refuted cards; size-two cores unproved below $+5$; not literally refuted | yes, except one fault | Rejection stands. But "$d_0^*$ defined nowhere" is false: S3860 defines it, reached through S3864 in `uses`. The real undefined symbol in clause 3 is $d_{0,\mu_4}^{*,+}$. |
| S3564 | Clause 1 and three displays true; last sentence has unquantified $x$; readings differ in truth value | yes | $\forall x\exists v$ is true, S4366(2). $\exists v\forall x$ is false, $M=8$, weight 8, checked. Clause 1 is S4365(2),(4) at $p=4$; route's $v$ gives no drop. |

## `uses` corrections

- S4365: S2240 defines only singleton cells, so add S3870 for $C_Q^{\mathrm{deep}}=\{x:T_{\mathrm{deep}}(x)=Q\}$. S2240 itself is invoked, clause 1 only, and is `refereed`.
- S4366: `uses: []` is right. No card is invoked.

## Notes

**S4365.** From the three relations, $\tau_{l_3}=\bar\xi\tau_{l_4}$, $\tau_{l_1}=\bar\eta\bar\xi\tau_{l_4}$, $\tau_{l_2}=\zeta\bar\eta\bar\xi\tau_{l_4}$, so $u$ is as sealed, and the nested form expands to $\sum_ju_jd_j$. Clause 2: $\sum_ju_jc_j-\sum_{j\ne p}u_jc'_j=u_pc_p-\sum_{j\ne p}u_jd_j=u_pc_p+u_pd_p=u_pc'_p$. Clause 3 needs $\Omega\ne\emptyset$ to pick $x$; the card has it. Clause 4 expands directly. At $p=4$, $\xi=\zeta_{34}$ this is the sealed rule and residual of S3564. Ranges: $\Omega=\emptyset$ makes clauses 1, 2 vacuous or purely algebraic. $c_u$ in clause 4 is not introduced by the card, but the identity holds for any value. The note's test, $u=(-1,-i,-i,1)$ with $\sum_ju_jc_j=0$, is right.

**S4366, clauses 1, 2.** $S_0\pm S_1=0$ from $x$ and $x+v$. A one-element $I_b$ gives $w_l\sigma_l(x)=0$, impossible. Clause 2: constant $\tilde\sigma_l$ on the support would give null vectors of weight 2, against $\mathbb Qw$ with $\mathrm{wt}\ge3$. Then $l\in\tilde I_1$, $l_*\in\tilde I_0$, each has size $\ge2$, and they partition the support. Ranges: $K=0$ forces $M=2$, so clause 2 is vacuous; $|K|=2$ likewise cannot have weight 3. $v=0$ is fine in clause 1. The note's test at $K=\mathbb F_2^2$ is right.

**S4366, clause 3.** $w_C$ on $(a,b,c,d)$: $1000\mapsto-$, $0100\mapsto+$, $0010\mapsto+$, $0001\mapsto-$, $1110\mapsto-$, $1101\mapsto+$, $1011\mapsto+$, $0111\mapsto-$. I summed directly at $\beta=0$ and at the rank-1 matrices $1000$, $0100$, $1100$, $0011$, $1010$, $0101$, $1111$; each sum is $0$, and $0010$, $0001$ follow by the symmetry $a\leftrightarrow d$, $b\leftrightarrow c$. Null space: $\hat w'$ vanishes on rank $\le1$, $\hat w'(\beta+\mathbb D)=-\hat w'(\beta)$ kills $1101,1011,0111,1110$, and inversion gives $w'_C=\frac18\hat w'(\mathbb 1)(-1)^{a+d}$ on odd $C$. So rank 7, corank 1. Every $q_C$ vanishes on $\{s=0\}\cup\{y=0\}$, so $\tilde I_1((0,v_y);v)=\emptyset$ for each $C_*$.

**S3354.** $\tau=(1,i,i,-1)$, $c=(\varpi^{-3},\varpi^{-3},\varpi^{-2},\varpi^{-1})$ sums to $0$. S3688 with $f=0$ applies: one block of dimension $n>T_*$, depths $\ge1$ at $e_{\mathrm{sh}}=0$. $m_1=m_2=1$, within the sealed cluster. $\omega_{12}=\omega_{13}=i$, so $\beta_{12}\equiv0$, $\ell_{12}\equiv\ell_{13}\equiv1$. The sealed equation is $0\oplus1=1\oplus1\oplus1$, true everywhere. The example also obeys S3680, S3681. The decomposition is not minimal, but S3354 assumes nothing about $M$. $L_{12}=\emptyset$ here; the sealed "(and on $\widetilde L_{12}$)" covers it. Fault 2: in S3689 $m=4$ the sealed lock reads $\beta_{12}=1$ while the pure cell contains $\{q=0\}$. Route Theorem 6.1 is indeed a different statement: its parts 1, 2 match S3904, S3905.

**S3388.** Grep over all cards: $\mathrm{Ov}^{\mathrm{vis}}$ occurs only on S3388 and on refuted S3386, which is not in `uses`, with index $|T|+2$ and no definition beyond a parenthesis. $\hat q_{\mathrm{lock}}$ occurs only on S3385. Branch A is a property of the flat $F$ (S3382(2)(c)). One softening the note misses: S3982, refereed, defines $\mathcal N_{\mathrm{vis}}(T)$ on $A_T$ as a function of $T$, with no Branch A exclusion. That does not define $\mathrm{Ov}_4^{\mathrm{vis}}(H_{\mathrm{deep}})$. S3386, S3387 are refuted, `superseded_by` empty. S3205 is refuted, but S3388 never uses $d_{\mathrm{tr}}$, so that half of Fault 4 is only a dead citation.

$d_0^*$: S3860 (refereed) has $\min\{d\ge D:2^{d-D}>D_k(d)\}$, equal to the prover's reading since $2^{d-D}<1$ for $d<D$. S3864 is in S3388's `uses` and cites S3860. All table entries agree with S3860 for $D\le6$; I checked $D=7$ by hand: $D_3(16),D_3(17)=697,834$; $D_5(22),D_5(23)=35443,44552$; $D_7(27),D_7(28)=1285624,1683218$, giving $17,23,28$. $d_{0,\mu_4}^{*,+}$ occurs on S3388 only.

The example of Fault 3 sums to $0$: on $W_0$, $2\varpi^{-4}+i\varpi^{-2}=-\frac12+\frac12$; on $W\setminus W_0$, $0$. It needs $n-2>T_*$, which holds for instance at $k=3$, $n=21$, $T_*=18$, and at $k=7$, $n=46$, $T_*=43$. It removes three pieces at once, so it is not optimal, and with $M=\chi(D^n_k)$ sealed it is no refutation. The prover says exactly this.

**S3564.** Family of S4366(3) meets every sealed hypothesis: $q_C$ quadratic, primitive $w$, $M=8$, weight 8. It has the sign pattern of the route's $M=8$ row. "Realized" is undefined on the card; I read it as "occurs". By scope, "for all $x,v\in K$" opens the sentence, so the natural reading is $\forall x\exists v$, which is true. So the card is ill-quantified, not refuted. The note's phrase equating $\forall x\exists v$ with $\exists x,v$ is loose: the second is weaker. Both are true, so nothing changes. Route's choice of $v$: for $C_2+C_*=\mathbb 1$ the kernel of $B_{l_2}-B_{l_*}$ is $\{0\}$, as claimed.

## Flags outside the batch

- S4363(2) and its Description: "the undefined $d_0^*$ of S3388" is wrong. Its clause 2 repeats S3860 with one new column $D=7$, under the same name. It should cite S3860 in `uses`.
- `attacks/round38-prove/P05-note.md` section S3388, Fault 4, and the row S3388 of `P05-report.md` carry the same error.
- $\mathcal N_{\mathrm{vis}}$ now has two meanings: S3982 ($T$ only, on $A_T$) and S4362 (depends on $E$ and $\Theta$, line 32). Rename one.
- S4361, S4362, S4363, S4364 are the prover's targets for these roots. I did not referee them and rely on none of them above.
- S3565 stays `stated` through S3564; the prover's re-pointing to S4365, S4366 is a coordinator task.
