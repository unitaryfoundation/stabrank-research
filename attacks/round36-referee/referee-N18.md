# Round 36 referee N18: S3750, S3923, S3926, S3774, S3775

## 1. Verdict table

Each verdict was reached from the Statement and the proof pointer, by redoing the computation, before any History or referee file was opened. None was opened afterwards either.

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3750 | Correct | yes | Reductions mod $\varpi^3$ at scales $\varpi^{e_1}$, $\varpi^{e_3}$ redone; every clause follows from S2240(1), S2342(1). Hypotheses $e_3\ge e_{\mathrm{sh}}+3$ and three-piece normalization are sealed. |
| S3923 | Correct | yes | All three evaluations of $\eta$ recomputed; agree with E1 and with $u=(1,-1+2i,1)$, $e=(4,4,3)$ by direct calculation. |
| S3926 | Correct | yes | Unit clause of S3750 fixes the depth, so $\eta$ is common; subtracting the two $\tilde c$ gives the congruence. Third pieces are sealed as normalized. |
| S3774 | Correct | yes | Functional $\pi$ valid (zero $b_l$ harmless); congruence (K) recomputed; case split and the $\mathbb Q(i)$ clause with $\pi=\mathrm{id}$ all hold. |
| S3775 | Correct | yes | Identification of forms in S2620 recomputed; the even relation drops $r_{\lambda,\mathrm{rel}}$ to $m-2$ at $\rho=m$; S2620(1) bound rederived by hand. |

## 2. Clauses that stand

Not needed: every card is Correct, so all clauses stand.

## 3. `uses` corrections

- S3750: none. S2240(1) and S2342(1) are the only inputs.
- S3923: none. S3750 is cited only for the definition of $\eta$, which the Statement repeats, so it is not a logical input; harmless to keep.
- S3926: none.
- S3774: none. S2621(1) and the notation of S3760 are the only inputs.
- S3775: none. S2621 enters only through S3760 and S3774.

## 4. Notes

**S3750.** With $\rho=\overline{\tau_{l_1}(x)}\tau_{l_3}(x)$, S2240(1) gives $c_{l_1}+\zeta c_{l_2}+c_{l_3}\rho\in\varpi^{-e_{\mathrm{sh}}}R$, since only $T$ is deep-active. Scaling by $\varpi^{e_1}$, with $e_1-e_{\mathrm{sh}}\ge4$: $1+\zeta+\varpi^\delta\rho\equiv0\pmod{\varpi^3}$, and $v_\varpi(1+\zeta)=\infty,2,1,1$ gives the three cases, with the exact value 2 at $\delta=2$. Scaling by $\varpi^{e_3}$ gives $\varpi^{e_3}(c_{l_1}+\zeta c_{l_2})\equiv-\rho$, hence the unit claim and $\rho=\eta$ by injectivity. Substituting gives $g=\tilde c\,\tau_{l_3}$, so $\tilde c\in\varpi^{-e_{\mathrm{sh}}}R$. Checked on the note's E1 ($e_{\mathrm{sh}}=0$: $\zeta=i$, $\eta=-1$, $\tilde c=0$), E2 at $e_{\mathrm{sh}}=0$ ($\zeta=1$, $\eta=i$, $\tilde c=0$), E3 ($\zeta=-1$, $\eta=1$, $\tilde c=1$).

**S3923.** $\varpi^{e_1-1}(c_{l_1}+ic_{l_2})=1+\varpi^2(r_1+ir_2)\equiv1+\epsilon\varpi^2$, and $1+\varpi^2\equiv-1\pmod{\varpi^3}$ because $2+2i=2\varpi$. Similarly $\varpi^{e_1-1}(c_{l_1}-ic_{l_2})=-i+\varpi^2(r_1-ir_2)$ gives $\eta(-i)=i(-1)^\epsilon$, and $-i\,\eta(i)$ agrees. $\varpi^{e_1-2}(c_{l_1}+c_{l_2})=-i+\varpi(r_1+r_2)$ gives clause 2; $r_1\equiv r_2\pmod{\varpi^2}$ gives $r_1+r_2=2r_1+(r_2-r_1)\in\varpi^2R$. Direct check at $u=(1,-1+2i)$, $e_1=4$, $e_3=3$: $\varpi^3(c_{l_1}+ic_{l_2})=-1$, so $\eta(i)=1$; $-\varpi^3(c_{l_1}-ic_{l_2})=-2+i\equiv-i$, since $-2+2i=\varpi^3$.

**S3926.** Vacuous for an empty star; $l_3=l_3'$ is trivial. "Normalized" is not a defined word in S3750: it means the sealed form $c_l=\varpi^{-e_l}(1+\varpi^3r_l)$, which is the only reading, and the one S3750 needs for all three pieces.

**S3774.** Attacked at these points: $\pi$ exists since $1\ne0$ in $V$; some $b_l\ne0$ since $h=1$ on the nonempty $\Omega_T^\circ$; $h=\pi\circ g_T^H$ needs only $\tau_l\in\mathbb Q(i)$. For (K), $(-1)^q\equiv1$, $i^\lambda=1+\lambda(i-1)$, $v_\varpi(i-1)=1$, so the parity of $\sum_{l\in S}\lambda_l$ is constant on $\Omega_T^\circ$; an affine function constant on a set is constant on its hull. The freedom $\lambda_l\to\lambda_l\oplus1$ only moves constants. The alternatives are not exclusive and the card does not claim they are: $T=\{1,2\}$, $c=(\alpha,1-\alpha)$ with $\alpha$ transcendental and $\tau_1=\tau_2=1$ on the cell gives both, via $b=0$ and $b=\frac12$. Tests: $\frac13(\tau_1+\tau_2+\tau_3)=1$ falls in case 1; $m=1$ forces $c_l\in\mu_4$ and case 1.

**S3775.** Case 1 gives degree 0, and $3m-4\ge2$. $\rho\le m-1$ gives $3m-6$. For $\rho=m$, on $F_*(T)=x_0+U$ the ratio $\overline{\tau_{l_0}}\tau_j/(\overline{\tau_{l_0}}\tau_j)(x_0)$ is real exactly when $\lambda_{l_j}\oplus\lambda_{l_0}$ takes its $x_0$ value, so $\lambda_{l_0,j}$ is the direction part; with $|S|-1$ odd the sum over $S\setminus\{l_0\}$ is the direction part of a constant, hence 0. That relation is nontrivial, so the rank is at most $m-2$. S2620(1) rests on a batch N05 card, so I rederived it: $\overline{\tau_{l_0}}g$ is a Boolean function of $r$ independent forms and $\rho-1$ quadratics, so its degree is at most $r+2(\rho-1)$. This needs $r$ taken on linear forms, as here.

## 5. Flags outside the batch

- S2620 Statement: "$\deg\lambda_{l_0,j}\le1$" with "$r_{\lambda,\mathrm{rel}}\le\min(\rho_T-1,d)$" is consistent only if the forms are linear ($\lambda(0)=0$); the affine span can reach $d+1$. Sealed text also reads "with zero valuation or integrality assumptions", evidently "no". For N05.
- S2240 Statement never says $c_l\in\mathbb Q(i)$, though $H_{\mathrm{sh}}$, $H_{\mathrm{deep}}$ need $v_\varpi(c_l)$ for every $l$. S3750 inherits this; `W2-H-note.md` section 0 states it. Implicit, not an error.
- Pointers `recard-35-report.md#6-3` and `#6-4` name no anchor in that file: the headings are plain `### 6.3`, `### 6.4`. Unambiguous, but not literal anchors.
- S3760 is `kind: definition`, `status: stated`, so it should not lower the effective status of S3774, S3775; the coordinator may confirm this on the build.
