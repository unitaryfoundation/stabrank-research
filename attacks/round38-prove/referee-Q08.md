# Referee Q08, round 38, group P04

Referee Q08, 2026-10-31. Independent of prover P04. Nothing was run; every computation below is by hand. No private directory was opened.

## Verdicts

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4355 | Correct | yes, given S4345 | All four clauses follow from S4345(2), (3), (4): partial sums, $\Omega_{T,\xi}\subseteq A_{T,a(\xi)}$, and $D_p=\Lambda(c)-\Lambda(c-d)$ with $\mu_4$ coefficients acting on an $R$-module. |
| S4356 | Correct | yes | Clauses 1, 2 recomputed from S3928, S2240(1) and $1\pm i$. Both examples of clause 3 recomputed entry by entry and realized by S3688. Extra tests at gaps 1, 2 agree. All cited cards refereed. |

## Roots

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3336 | Outcome B: sealed text has no well-defined content and rests on S3335; true core S4352, with S4354, S3932 | yes | $\mathcal{D}_5$, $k_{\mathrm{eff}}$ undefined; S2683 is no bound; $T_*\ge4$ lies outside S2240 at $k=5$; second step has no hypothesis; route 04 Theorem 5.2 states something else. Hadamard point blocks cell-phase corrections only. |
| S3345 | Outcome B: clause 1 true; "sign" has two readings of different truth value; $\gamma_{12}$ undefined; true core S4356, with S3694, S3685 | yes | Example S4356(3a) meets the sealed congruence with both signs. Type $(2+2)$ left side is $2\varpi^2\equiv0$ always. $\gamma_{12}$ has no definition; the $e_3=e_{\mathrm{sh}}+2$ example defeats every top-pair reading. |

## Notes

**S4355.** Setting checked: $e_1=e_2>e_3>\dots>e_p\ge e_{\mathrm{sh}}+3$, inherited from S4345. Clause 1 is S4345(4) verbatim. Clause 2: the telescoping $\sum_{j\le m}d_{l_j}\tau_{l_j}=D_m\tau_{l_m}$ on $\Omega_{T,\xi}$ is S4345(3), and $g=D_p\tau_{l_p}$ there since $\Omega_{T,\xi}\subseteq A_{T,a(\xi)}$. Clause 3: off $A_{T,a(\xi)}$, $g=0$; on it, the set equality of S4345(4) applies. Clause 4: $\Lambda$ has coefficients in $\mu_4\subset R$, and $\Lambda(c)=C_p\in M$ by S4345(2). Ranges: $d=0$ gives $g=0$; $d=c$ gives $C_p\in M$; $p=3$ test recomputed: $C_2=-i\varpi^{-3}$, $\xi_3=i$, $C_3=0$, and $D_3=d_{l_3}-i(d_{l_1}+d_{l_2})$ is $L_h$ of S3670. As a sanity check I re-derived S4345(1), (2) and the injectivity in (4); see flags.

**S4356, clauses 1, 2.** $l_4\in H_{\mathrm{deep}}$ gives $e_4\ge e_{\mathrm{sh}}+1$, so $e_1\ge e_4+2\ge e_{\mathrm{sh}}+3$ and S3928 applies. With $\tau_{l_1}=\overline{\eta}\tau_{l_3}$, $\tau_{l_2}=\zeta\overline{\eta}\tau_{l_3}$, the three leading terms are $\tilde{c}\tau_{l_3}$. Then $v_\varpi(\tilde{c})=-e_4$, and $\varpi^{e_3}\tilde{c}\equiv1-\overline{\eta}\eta^*$ has valuation $1$, so $\overline{\eta}\eta^*=\pm i$. For $\eta=si\eta^*$: $\varpi^{e_3}\tilde{c}=(1+si)+\varpi^3(r_{l_3}-sit)$, and $1-i=-i\varpi$, so $\varpi^{e_4}\tilde{c}\equiv1$ or $-i$ modulo $\varpi^2$. The last step needs $e_4-e_{\mathrm{sh}}\ge2$, which is the sealed floor. Normalization of all four pieces is in the hypothesis.

**S4356, own tests of clause 2,** $e_{\mathrm{sh}}=0$, $r=0$, $\tau_{l_1}=1$. Depths $(4,4,3,2)$, $\zeta=i$: $w=1$, $\eta^*=-1$; scaled balance $\varpi^{-1}(1+\eta)+\eta\theta\in\varpi^2R$ gives $\eta=-i$ iff $\theta$ even. Depths $(5,5,3,2)$, $\zeta=1$: $w=-i$, $\eta^*=i$; $\eta=-1$ iff $\theta$ even. Both agree with the clause, and so do the note's tests at $(6,6,4,3)$.

**S4356, clause 3.** (a) $\varpi^{e_4}f=\varpi^{-1}(1+i)-1=0$ at $x_1=0$; $=\varpi^{-1}(1-i)+i=0$ at $x_1=1$. Phases are Clifford: $(-i)^{x_1}=i^{x_1}(-1)^{x_1}$. $w=1$, $\eta^*=-1$, $\eta=i(-1)^{x_1}$; $\theta=i$, then $-1$, as clause 2 demands. (b) $\varpi^{e_{\mathrm{sh}}}f=1$ at $x_1=0$, $=-2i\varpi^{-1}=-\varpi$ at $x_1=1$, using $2=-i\varpi^2$; $\theta=1$ everywhere, $\eta$ takes both values. S3688: blocks $\{x_1=a\}$ have dimension $n-1>T_*$; values lie in $\varpi^{-e_{\mathrm{sh}}}R$; $0$ and $e_1$ are off $\Lambda_k$ for $k\ge2$, so both blocks are hit. Smallest case $k=2$, $T_*=2$, $n=4$ checks.

`uses` of S4356 is exact. The note's heading also lists S2860, which only the S3345 section needs; no correction.

**S3336.** Terms: $\mathcal{D}_k$ and "Dicke-hierarchy state" occur only in S3335-S3337 in `ledger/cards` (the hit in S2507 is an unrelated digraph), and not in route 04. $k_{\mathrm{eff}}$ occurs only in S3335-S3337, as a label. Route 04 Theorem 5.2 is a conditional lower bound on $|L|$; neither sealed clause is in it, which supports the prover's reading. Entry checks:
- Profile $(4,4,4,3)$ has three leaders, empty by S2400(1), and no Type $(2+2)$ or $(2+1+1)$ cell has it. This makes that item vacuous, not false.
- Hadamard example: $4=-\varpi^4$, sum $-\varpi^{4-e}\mathbf{1}_{x_1=x_2=0}$, four blocks of dimension $n-2$, S3688 applies. Rows $(1,s,t,st)$ are a Hadamard matrix, so $f=c$ is forced, as S3622 and S4341(2) say. This refutes only a correction by the cell's phases. "Collapsed" has no definition, and with linear signs one flat piece of depth $0$ does it. The note says so.
- $T^\flat(5,0)=a_\#+12$ checked. Stronger than the note: $T_*=4<k$ is outside S2240.
- If $e_{\max}=4$ is a hypothesis, S3931 at $e_{\mathrm{cut}}=2$, $d=0$ already gives $\binom{n}{5}\le|L|\,D_5(a_\#+17)$: $H_{\mathrm{top}}=\emptyset$, $\mathcal{B}=\emptyset$, $\mathcal{O}(0)=\emptyset$. No P03 card is needed.
- S2683 has no rank bound and is refuted; S3621 keeps $k$ in its threshold.
- For $\psi=\mathbf{1}_{\Lambda_5}$, $\chi\le\binom{n}{5}$ makes "$\mathrm{poly}(L,n)$" empty.
- New: sealed clause 2 says $H_{\ge4}$ meets only Type $(4)$ cells and $(4,4,3)$, $(4,4,4,3)$ cells at $e_{\mathrm{sh}}=1$. False: $c=(\varpi^{-4},\varpi^{-4},\varpi^{-3},\varpi^{-3})$, $\tau=(1,1,1,i)$ constant, sum $-i\varpi^{-1}\in\varpi^{-1}R$; S3688 gives a $(4,4,3,3)$ cell.

**S3345.** Clause 1 holds, and "$\in R^\times$" is a slip: $e_1\ge1$. First bullet: $e_1-e_{\mathrm{sh}}\ge\delta_{13}+2$, so the display reduces the lock. On (3a), with $\delta_{13}=1$ and units $1$, the left side is $\varpi(1+\zeta_3+\varpi\zeta_4)$, which is $0$ at $(\zeta_3,\zeta_4)=(i,-1)$ and at $(-i,i)$. So $\zeta_3$ is locked in $(R/\varpi^2R)^\times$ only; both signs in $\mu_4$ occur at one $\zeta_2=i$, one coefficient tuple, and $\zeta_4\equiv1\pmod\varpi$. Second bullet: $1+\zeta_2=-i\varpi^2$, and $\varpi\zeta_3(1+\omega_{34})=\varpi^2\zeta_3(-i)^{\beta_{34}}\equiv\varpi^2$, so the sum is $\equiv0\pmod{\varpi^3}$ always. $\gamma_{12}$: it occurs only in S3340, S3341, S3345, S3348, S3682, S3685; S3682 and S3685, both in `uses`, deny it a definition. The equation of S3340 fails at $\ell_{12}=0$ (valuation $\ge2$ against $1$), and also at $\ell_{12}=1$ (valuation $1$ against $2$). Example at depths $(E+3,E+3,E+2,E+2)$, $E=e_{\mathrm{sh}}$: $\varpi^Ef=\varpi^{-1}(i^{x_1}-i)$, values $-i$, $0$. On it $\omega_{12}=1$, $\omega_{34}=i$, $\rho_{12}=0$, $\ell_{13}=x_1$. Top-pair data are constant, so no reading of $\gamma_{12}$ from them saves the bullet at this depth. Users: only S3348, S3359, both refuted.

## Flags

1. S4355 rests on S4345 (P03, new, unrefereed), taken as given. My re-derivation of S4345(1), (2) and of injectivity in (4) found no fault; it is not a referee of that card.
2. The S3336 row covers the rejection only. Its successor S4352 rests on S4350, S4351, hence on S4342, S4343 of P03, none of which I refereed. S3932 (refereed) is the fallback holding the two-level form.
3. The Hadamard objection under S3335, S3336, S3337 blocks a proof route; it is not a counterexample. No card gives a lower bound on pieces at quadratic Hadamard atoms.
4. S3339 (`stated`) uses S3335-S3337, and S3337 uses S3336. Deprecating them taints S3339 unless its edges are re-pointed. The prover flagged this too.
5. S3685's Description says the $\gamma_{12}$ equation fails at $\ell_{12}=0$; it fails at both values of $\ell_{12}$. Harmless, as S3685 does not use the equation.
