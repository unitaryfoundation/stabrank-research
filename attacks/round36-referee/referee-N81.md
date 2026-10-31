# Referee N81, round 36: S4152, S4153, S4154

Date 2026-10-30. Proof pointers: `attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md`, `attacks/round36-referee/referee-N13.md`, and each card's Description. For S3680, S3681, S3684 also `attacks/round35-repair/succ-05a-note.md`, sections 0, 1, 3.

Judged from the Statement, `uses` and those pointers. No card History was opened, and no referee file other than N13, which is these cards' own pointer.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4152 | Minor | yes | Every clause rederived from the balance mod $\varpi^3$. Slips: $\ell_{12}=m_1\bmod 2$ is S3680, not S3681, and clause 3 at $\delta\le0$ is left unsaid; there $X=\emptyset$ makes it vacuous. |
| S4153 | Correct | yes | Alternatives exhaustive by construction. The case $c=r_{12}$, $\gamma=1$ checks in both sub-cases; all constants and the pigeonhole on $l_4$ check. |
| S4154 | Correct | yes | $|S_{12}|\ge\frac18 2^{d_{12}}$ in all cases of $\ell_{12}$; counts $2^{r_{12}-3}$, $2^{r_{12}-1}$ and the half-cover check, including $r_{12}=1$ and $m=0$. No false clause remains. |

## 2. Clauses that stand

All three cards are Correct or Minor, so all clauses stand as sealed.

## 3. `uses` corrections

| id | invoked, not listed | listed, never invoked |
|---|---|---|
| S4152 | S3680 (the equation $\ell_{12}=m_1\bmod2$ for $\delta\ge1$; now reached only through S3681 and S3684) | none; S2240 and S2342 supply the setting |
| S4153 | none | S0001 (definition only, reached through S2860) |
| S4154 | none | S0001 (same); S2240 and S2342 supply the setting only |

## 4. Notes

**S4152.** Definitions used: $C_T^{\mathrm{deep}}=\{x:T_{\mathrm{deep}}(x)=T\}$ and $\operatorname{Ov}_m=\{|T_{\mathrm{deep}}|\ge m\}$ (S2400, S2243, S3870). The opening identity for $A_{123}\setminus X$ follows at once from these.
- Clause 1. At $x\in X$, S2240(1) gives $1+\omega_{12}+\varpi^\delta u_3\omega_{13}\in\varpi^3R$ for $\delta\ge1$, with $u_3$ a unit, whether or not $l_3$ is normalized. $\delta\ge3$: $\omega_{12}=-1$. $\delta=2$: $1+\omega_{12}\equiv\varpi^2$, so $\omega_{12}=+1$; $e_3=e_{\mathrm{sh}}+1$ needs nothing extra. $\delta=1$: $\omega_{12}=\pm i$, and dividing by $\varpi$ gives $\beta_{12}\oplus\ell_{13}$ constant, where $\ell_{13}$ is affine on $A_{123}$ and a $\mu_4$ phase on $l_3$ shifts only the constant. $\delta\le0$: a unit times $\varpi^{-E}$ or $\varpi^{-e_3}$, not in $\varpi^{-e_{\mathrm{sh}}}R$. Hand test at $\delta=1$: $(\tau_1,\tau_2,\tau_3)=(1,-i,\pm i)$ balances, with $\beta_{12}=\ell_{13}=1$.
- Clause 2. S2860(3) on the right fibre; the off-fibre half adds for non-constant $\ell_{12}$; $\delta\le0$ and the wrong constant give $X=\emptyset$. The minimum of the two forms gives the "in particular".
- Clause 3. $\delta\le0$ is vacuous since $A_{123}\ne\emptyset$. Otherwise S3684, whose proof I rechecked: a non-constant $\ell_{12}$ or the wrong constant leaves at least half off $X$; rank $2\rho\ge2$ leaves at least a quarter by Dickson; a totally isotropic subspace has codimension at least $r_{12}$ in $W_{12}^0$.

**S4153.** Let $c=r_{12}$, $\gamma=1$. If $\ell_{12}$ is non-constant on $A_{123}$, then S4152(1) leaves half outside $X$. If it is constant, then $\operatorname{dir}(A_{123})\le W_{12}^0$ has codimension $r_{12}-1$ there, so rank at least 2 by S2860(2), hence at least a quarter by Dickson. S2860(3) itself does not apply here since $c\not<r_{12}$; S2860(2) plus Dickson does, as the card says. At $r_{12}=0$ the constant sub-case cannot occur, since then $A_{123}=A_{12}$.
Subtraction: $(A_{123}\setminus X)\setminus(\Lambda_k\cup U_{\le T_*})\subseteq A_{123}\cap\operatorname{Ov}_4$, with $D_k(d_{123}),\,|L|2^{T_*}\le\frac1{16}|A_{123}|$. At $L=\emptyset$ the term $\log_2 0$ is undefined, but the bound needed holds trivially. Pigeonhole: $2^{\mathrm{codim}}\le 8(|H_{\mathrm{deep}}|-3)$.

**S4154.** Clause 1. $|S_{12}|$: $\ell_{12}\equiv0$ gives at least $\frac14 2^{d_{12}}$ for $r_{12}\ge2$ and $\frac18 2^{d_{12}}$ for $r_{12}=1$; $\ell_{12}\equiv1$ gives $\frac78 2^{d_{12}}$; non-constant gives $\frac12 2^{d_{12}}$ (from $|Q_{12}(-1)|\le\frac38 2^{d_{12}}$). Dividing half of each by $|B|\le2^{d_{12}-r_{12}-\gamma}$ gives the sealed counts. At $r_{12}=1$, $S_{12}\ne\emptyset$ forces $\mathcal F_{\mathrm{iso}}\ne\emptyset$, and $2^{-2}\le1$.
Clause 2. $x\in S_{12}\setminus\operatorname{Ov}_4$ has $|T_{\mathrm{deep}}(x)|\in\{2,3\}$. Size 2 is excluded by S2242(2), since $x\notin Q_{12}(-1)$. So $x$ lies in a 3-cell, and S2403(2) puts $l_3$ in $H_{=E-1}\cup H_{=E-2}$. Those levels are deep because $E\ge e_{\mathrm{sh}}+3$. The union bound uses $|\mathcal I_{12}^{\ge r_{12}}|\le m$. Then $m2^{d_{12}-r_{12}}\le\frac1{16}2^{d_{12}}\le\frac12|S_{12}|$. At $m=0$ all of $S_{12}$ lies in $\operatorname{Ov}_4$, consistent with the clause.

## 5. Flags outside the batch

1. S2342: Part 2 of its proof cites S2241, which is not in its `uses`.
2. S3684 is at `proved` only; its proof was rechecked here for S4152(3) and holds.
3. S2240 does not state $c_l\in\mathbb Q(i)$, which $v_\varpi(c_l)$ needs; S3870 does. S4153 and S4154 inherit the implicit assumption.
4. $\lceil\log_2(16|L|)\rceil$ and S2240(3)'s $\lceil\log_2(2|L|)\rceil$ are undefined at $L=\emptyset$. Harmless in this batch; other users not checked.
