# Referee N103: S3700, S3701, S3702, S3704, S3706, S3707, S3708

Date 2026-10-30. Round 36, batch N103. All verdicts were written before reading any History section, referee file or author report. Only proof pointers and the Statements of the cards in `uses` were opened.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3700 | Correct | yes | The three valuations follow from $1+\omega$ having valuation $2$, $1$ below $\varpi^3$; $g_T^H=-g_S^H$ on $A_{T'}$ gives both vanishings; the equivalence is $v_\varpi(c_1-c_2)=3-e+v_\varpi(r_1-r_2)$. |
| S3701 | Correct | yes | $\omega\ne-1$: top pair has valuation at most $2-e_1<-e_3$ and at most $-2$. $\omega=-1$: valuations differ by hypothesis, so the minimum is at most $-e_3\le-1$. |
| S3702 | Correct | yes | S3987(1) with S3381(1) gives $v_\varpi(g_T^H(x))=2-e_1$; the phantom identity transfers it to $S$; each of the three emptiness cases contradicts that finite value. |
| S3704 | Correct | yes | $F_{I_A}\subseteq F_p\cap A^{(k)}$ of dimension $s_A-1$ from S3703, and $F_p\cap A^{(k)}$ lies in both $A\cap F_p$ and $A^{(k)}$; $s_A=0$ is covered by $\dim\emptyset=-1$. |
| S3706 | Correct | yes | S2240(1) minus the $T_0$ sum leaves the residual sum in $\varpi^{-e_{\mathrm{sh}}}R$; a single residual term has valuation at most $-e_{\mathrm{sh}}-1$. |
| S3707 | Correct | yes | Degree at most $D$ (S2620(1)), S3365(2) at $F'=F_p$, exactness at off-layer points, pigeonhole over $[M]\setminus T_0$. All numerics recomputed; the S3365(2) case used was re-derived by hand. |
| S3708 | Correct | yes | $p=B+1$ meets S3707's threshold and gives $\dim(F_p\cap A_{l^*})\ge\max(T_*,d)+1>d$, a contradiction; classical Erdos-Rado gives $|E|\le k!\,B^k$. |

## Clauses that stand

Every card is Correct, so every clause stands.

## `uses` corrections

- S3700: none. S3701: none. S3704: none. S3706: none. S3707: none.
- S3702: none. The note's Section 3 cites the deprecated S3380 for the anchor formula; the card's `uses` correctly has S3987 in its place.
- S3708: S3124 is invoked only as a citation of the classical Erdos-Rado lemma. S3124(1) is about a realized cell $E_T$, and $E$ here is arbitrary, so it is not what is applied. The edge can be replaced by a literature pointer.

## Notes

**S3700.** Put $\tau_2=\omega\tau_1$. Then $\varpi^e g_S^H=\tau_1((1+\omega)+\varpi^3(r_1+\omega r_2))$ with $r_j\in R$. Since $v_\varpi(2)=2$ and $v_\varpi(1\pm i)=1$ are below $3$, the values $2-e$ and $1-e$ are exact, and at most $-1$ because $e\ge3$. At $\omega=-1$ the sum is $(c_1-c_2)\tau_1$. On $A_{T'}$, $g_T^H=-g_S^H$, and $-\mu_4=\mu_4$, $-R^\times=R^\times$, so both displayed conclusions follow pointwise. The case $c_1=c_2$ gives $g_S^H(x)=0$ at $\omega=-1$, which is neither in $\mu_4$ nor a unit. The hypothesis $S\subseteq H_{\mathrm{deep}}$ is never used, so the symbol being defined only through S2342 and S2240 does no harm. Route 07 Theorem 5.1 proof (1) gives the same valuations.

**S3701.** Here $e_1\ge e_3+3\ge4$. For $\omega\in\{1,\pm i\}$, $v_\varpi(c_1+\omega c_2)\in\{2-e_1,1-e_1\}$ by the S3700 computation. That is strictly below $-e_3$, so the third term cannot cancel and $v_\varpi(g_S^H(x))\le2-e_1\le-2$. For $\omega=-1$, $g_S^H=(c_1-c_2)\tau_1+c_3\tau_3$, and $v_\varpi(c_1-c_2)\ne-e_3=v_\varpi(c_3)$ gives the minimum, at most $-e_3\le-1$ (the term is absent if $c_1=c_2$). Normalization of $c_3$ is not needed. I also rechecked the sums $\sum c_l\omega_l=1$ of E1, E2, E6 and Lemma 0 of the note: the sharpness claims in the Description hold.

**S3702.** From S3761, $\overline{\tau_{l_1}}\tau_{l_j}=(1-2\hat q_{1j})\zeta_{1j}^*$ on $F_*(T,a)$, and $g_T^H(x_0)=1$ gives $\overline{\tau_{l_1}(x)}g_T^H(x)=\eta_0-2\Sigma_T(x)$, which is S3987(1) with $I=T$, $b=c$. At $\hat q_{12}(x)=1$, $v_\varpi(\Sigma_T)=-e_1$ since the tail lies in $\varpi^{-e_3}R$ with $e_3<e_1$. So $v_\varpi(2\Sigma_T)=2-e_1\le-1<0=v_\varpi(\eta_0)$. Emptiness cases: $+\infty$ in the first; all terms at least $3-e_1$ in the second; in the third $\varpi^{e_{\max}}g_S^H\equiv|S_{\max}|\equiv1\pmod\varpi$, so the valuation is exactly $-e_{\max}$. For a phantom-reduced core the formula holds with $g_{T_{\mathrm{red}}}^H$ in place of $g_T^H$, which agree on the flat.

**S3704.** $A^{(k)}\subseteq A$, so $F_p\cap A^{(k)}$ lies in $A\cap F_p$ and in $A^{(k)}$, and each of those lies in $A$. Dimension is monotone on flats with $\dim\emptyset=-1$. Edge cases checked: $s_A=0$; $A\cap\Lambda_k=\emptyset$ (all middle terms $0$). The sealed text does not contain the false link of S3362(2).

**S3706.** For $x\notin U_{\le T_*}$, S2240(1) gives $\sum_{l\in T_{\mathrm{deep}}(x)}c_l\tau_l(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Here $T_0\subseteq T_{\mathrm{deep}}(x)$ because $T_0\subseteq H_{\mathrm{deep}}$ and $x\in A_{T_0}$, so the subtraction is legal. $\tau_{l'}(x)$ is a unit and $v_\varpi(c_{l'})\le-e_{\mathrm{sh}}-1$ by definition of $H_{\mathrm{deep}}$. The case $T_0=\emptyset$ is S2240(2). The "in particular" is $|T_{\mathrm{deep}}(x)\setminus T_0|=|T_{\mathrm{deep}}(x)|-|T_0|$.

**S3707.** $p\ge D+4$ since $T_*\ge0$ (S2621), so $d'=p-1\ge r+2$, where $r:=\deg P\le D$. S3365 is only `proved`, so I re-derived what is used. S3360(1) gives $F_p\cap\Lambda_k=\mathcal X$, an affine basis of $F_p$, so $\phi(0)=x_1$, $\phi(e_i)=x_{i+1}$ makes the petals the weight at most $1$ vectors. Pinning two coordinates outside a top monomial to $1$ avoids them and keeps that monomial's coefficient, since any other monomial reducing to it would have degree above $r$. Reed-Muller gives $2^{p-3-r}$ support points. At such $y$, $0=g_{T_0}^H(y)+\sum_{l\notin T_0}c_l\tau_l(y)\mathbf 1_{A_l}(y)$. Then $\dim(F''\cap A_{l^*})\ge p-3-r-\log_2M\ge p-3-D-\lceil\log_2M\rceil$, and dimension above $T_*$ excludes $l^*\in L$.

**S3708.** $B\ge3$ gives $p\ge4$, so the sunflower hypothesis applies. $p=\max(T_*,d)+D+\lceil\log_2M\rceil+4>T_*+D+\lceil\log_2M\rceil+3$. S3707's bound equals $\max(T_*,d)+1$. $F_p\subseteq A_{T_0}^{(k)}$ is monotonicity of aff, which contradicts maximality of $d$; if $H=T_0$ then $l^*\in\emptyset$ is already a contradiction. Erdos-Rado: more than $k!\,B^k$ distinct $k$-sets contain a $(B+1)$-sunflower, and a classical sunflower of distinct $k$-sets has non-empty petals and core size below $k$, as S3360 requires.

## Flags outside the batch

- S3381's sealed Statement links the deprecated S3380 and S3160; its `uses` already has S3987 and S3970, so no action beyond awareness.
- `attacks/round35-repair/succ-07-note.md` Section 3 cites S3380 for the anchor formula; S3987(1) is the citation to keep.
- Not an error: the note's "$\psi_*(m)=3(m-1)$ for $m\le131$" is right at the boundary, $3\cdot130=390=\lceil389.3\rceil$ and $3\cdot131=393>392=\lceil391.03\rceil$.
