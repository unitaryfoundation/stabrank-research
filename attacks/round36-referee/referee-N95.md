# Referee N95

Batch: S3979, S3980, S3981, S3983, S3984. Proof file: `attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md`. History sections and earlier referee files were not read before these verdicts.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3979 | Minor | yes | Route's two linear equations give the sealed lock, re-derived and tested on an example; base point $x_0$ of $\ell$ must satisfy $\psi_2(x_0)=\eta_2$, and the route's own $\varpi^{-1}$ forms are false, as the card says. |
| S3980 | Correct | yes | S3972 gives an independent family of size $\rho\ge1$; S2620(1),(3) with $\mathcal S=\mu_4,R^\times$ give degree and support; S2621(1) gives agreement on the punctured cell. Only $I(T)\subseteq T$ is used. |
| S3981 | Correct | yes | $g_T^H=-g_S^H$ on $A_{T'}$ and $-\mu_4=\mu_4$. All three cases checked; (c) needs only $e_{\max}(S)\ge1$, not $S\subseteq H_{\mathrm{deep}}$, so the dropped hypothesis is harmless. |
| S3983 | Correct | yes | Additivity of $r_P^{\mathrm{deep}}$ over disjoint $P$, the S2880(2) identity with $T_{\mathrm{deep}}(x)=T$ on the cell, and the definition of $\Delta_3$. S3160 is not needed. |
| S3984 | Correct | yes | $c_{r_{\mathcal K}}\tau_{l_*}$ has valuation at most $-(e_{\mathrm{sh}}+3)$; $\mathbf 1_{\Lambda_k}-\widetilde G_H$ lies in $\varpi^{-(e_{\mathrm{sh}}+2)}R$ by S2880(1) and the definition of $H_{\mathrm{sh}}$. The "in particular" family of pairs is maximal. |

## Clauses that stand

No card in this batch is below Minor, so every clause stands.

## `uses` corrections

- S3979: none. S2620 is invoked for the form $\omega i^\lambda(-1)^q$ of $\psi_2$.
- S3980: none. All of S2620, S2621, S3970, S3972 are invoked. S3973 appears only in the Description, for an unsealed chain; $\rho\ge1$ follows from S3972 directly (an empty sum would give $g_T^H\equiv0$).
- S3981: none. The symbol $P_T^{\ne0}$ comes from S2621 through the setting of S3970.
- S3983: none. The route cites S3160 for the additivity step; the card rightly does not.
- S3984: none.

## Notes

**S3979.** Dividing by $\tau_3$ gives $c_1\psi_1+c_2\psi_2+c_3=0$. Injectivity each way gives $|\mathrm{im}\,\psi_1|=|\mathrm{im}\,\psi_2|$, and the two circles give at most 2. With two values, the opposite-opposite case forces $c_3=0$. In the adjacent-adjacent case write $\zeta_j'=\epsilon_ji\zeta_j$; $\epsilon_1\epsilon_2=1$ makes $\psi_1=\kappa\psi_2$ and forces $\psi_2$ constant, so $\bar\psi_2\psi_1$ is opposite and the permutation $(1,2,3)\mapsto(1,3,2)$ applies. Lock: at $\ell=0,1$ the equations give $2c_3=-(1+i)\eta_2c_2$ and $2c_1\eta_1=-(1-i)\eta_2c_2$. Since $\varpi^{-1}=(1-i)/2$ and $-(1+i)/2=\varpi^{-1}(-i)$, the sealed display follows, and $c_1/c_3=-i\bar\eta_1$. Test: $A=\mathbb F_2$, $\tau_3=1$, $\tau_1=(-1)^x$, $\tau_2=i^x$, $c_2=1$ gives zero at $x=0,1$.
The repair to the route: $\psi_2=\omega i^\lambda(-1)^q$, adjacent values lie in different classes $\{\pm\omega\}$, $\{\pm i\omega\}$, so $\lambda$ is non-constant, and $\ell$ is $\lambda$ or $\lambda\oplus1$, chosen so that $\ell=0$ exactly where $\psi_2=\eta_2$. The route's $x_0$ must be such a point. "After a permutation" re-defines $\psi_1,\psi_2$ with the permuted labels, as in the proof.

**S3980.** The $\rho_T$ of S2620 for the family $I(T)$ is $|I(T)|=\rho$ by independence, and the basis subset is $I(T)$ itself. $r_{\lambda,\mathrm{rel}}$ does not depend on $l_0$ (span of differences). $\mu_4$ and $R^\times$ are $\mu_4$-invariant, and S2620 allows arbitrary complex coefficients, so $\hat c_{T,l}\in\mathbb Q(i)$ is not needed. For $z\in\mathbb Q(i)$, $v_\varpi(z)=0\iff z\in R^\times$, and $0$ has infinite valuation. The claim holds for every $I(T)$ allowed by S3972. Non-vanishing of $P_T^{\in\mu_4}$ at a point of the layer cell triggers S2620(3).

**S3981.** (a) $c_{l'}\tau_{l'}(x)\in\mu_4\iff c_{l'}\in\mu_4$. (b) $g_T^H=g_S^H=0$ on $A_{T'}$. (c) $R$ is a DVR with residue field $\mathbb F_2$, so units and $\mu_4$ are $\equiv1\pmod\varpi$; terms outside $S_{\max}$ have positive valuation after scaling even if $e_l\le0$; so $\varpi^{e_{\max}(S)}g_S^H(x)\equiv|S_{\max}|\equiv1$, giving $v_\varpi(g_S^H(x))=-e_{\max}(S)<0$. The hypothesis of (c) covers only $l\in S$, while S3970 defines $P_T^{\in R^\times}$ when all $c_l\in\mathbb Q(i)^\times$. The clause holds under both readings: on $A_{T'}$, $g_T^H=-g_S^H\in\mathbb Q(i)$, so the indicator is meaningful there.

**S3983.** I read $C_T^{\mathrm{deep}}=A_T\setminus\bigcup_{l\in H_{\mathrm{deep}}\setminus T}A_l$ and $T_{\mathrm{deep}}(x)=\{l\in H_{\mathrm{deep}}:x\in A_l\}$, as in S3870 and S4151. S2880(2) rechecked: off $U_{\le T_*}$ the difference is $\sum_{l\in H_{\mathrm{deep}}}(c_l-\tilde c_l)\tau_l\mathbf 1_{A_l}$, zero on $H_{\le e_{\mathrm{sh}}+2}$ and $c_{r_{\mathcal K}}$ on $\mathcal K$. On the cell $T\cap\mathcal K=(T\cap H_{\ge e_{\mathrm{sh}}+3})\cap\mathcal K$. Maximality is not used. The route's larger $T_*$ is not needed: only S2880(1),(2) are used. Edge cases $r=0$ and $T=\emptyset$ hold.

**S3984.** Edges of $\widehat\Gamma_2^{\mathrm{deep}}$ join equal $e_l$, so $e$ is constant on $\mathcal K$ and at least $e_{\mathrm{sh}}+3$; singleton components are covered. S2880(1) as sealed speaks only of $l\in H_{\mathrm{deep}}$; on $H_{\mathrm{sh}}$ the bound $v_\varpi(c_l)\ge-e_{\mathrm{sh}}$ is the definition, and $\mathbf 1_{\Lambda_k},\tau_l\in R$. I rederived S2880(1) for both edge types as a check: $e-e_{\mathrm{sh}}\ge3$ (resp. $e-e_{l_3}\ge3$) forces $\tau_{l_1}+\tau_{l_2}=0$ and the difference lock. Direct test of the "in particular" with $T=\{l,u,v\}$: $c_u\tau_u+c_v\tau_v=(c_u-c_v)\tau_u\in\varpi^{-(e_{\mathrm{sh}}+2)}R$, so $c_l\tau_l$ would be too, a contradiction. Maximality: any further cluster lies in the singleton, and $c_{r_{\mathcal K}}\tau_{l_*}\ne0$ on $A_T\ne\emptyset$.

## Flags outside the batch

- S2880: its sealed text uses $C_T^{\mathrm{deep}}$, $T_{\mathrm{deep}}(x)$, $\mathrm{Ov}_3$, $H$, $H_{\mathrm{sh}}$ without defining them; route 30 Section 1 gives $H$, $H_{\mathrm{sh}}$, and S3870, S4151 give the cell.
- Route 44 still displays the false $\varpi^{-1}$ forms (Lemma 3.1) and $I_F(T)\subseteq T_{\mathrm{red}}$ (Theorem 1.2(2)); readers must take S3979 and S3972 instead.
- S3979 Description: the remark on S3522's $\delta$ is unsealed and was not chased.
- S3981 Description: the link to S3385, S3387, S3388 is unsealed and was not chased.
