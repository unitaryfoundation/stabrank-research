# Referee batch N51: S1901, S1902, S1903

Date 2026-10-30. Proof pointer for all three: `attacks/round30-structure/15-multiplicity-form.md` (Sections 0, 1.1, 2). Judged before reading any History or referee file. Also read: S0100, S0710, S0820 (definition), S0821, S0825, S1722, S1723, S1920, S0828, and route 06 Sections A, C, D.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S1901 | Correct | yes | Saturation over the DVR gives direct summands, so $(V_1\otimes V_2)\cap R^{N_1N_2}=L_1\otimes L_2$; elementary tensors and $s\otimes s'$ give the exponent sum; multiplicity is pointwise $\prod_i\lvert T_i(x_i)\rvert$. |
| S1902 | Correct | yes | Half-sum identity, the count $5^{\lvert T'\rvert}-1$, $V\subseteq V''$ and $2^{\lvert T\rvert}\mathbf 1_a\in L_S(V'')$ all check, including dependent spanning sets. |
| S1903 | Minor | yes | Exponent, dimension and $V'=V$ clauses check. Corollary 2.4 assumes $n\ge2$, which the card drops, and applies S1723(a) to factors with $n_i=1$; repaired in two lines (note below). |

## 2. Clauses that stand

Every card is Correct or Minor, so all clauses stand.

## 3. `uses` corrections

- S1901: none. S0710 is used for $r$, S0821(iv) for $s\otimes s'$ (see notes).
- S1902: S0710 listed, never invoked: $r$ occurs in neither the Statement nor the proof of Proposition 2.2. Nothing to add.
- S1903: S0710 listed, never invoked, for the same reason. S1722 is invoked only through S1723(a), but keep it, since the $n_i=1$ repair reads its bound directly. Nothing to add.

## 4. Notes

**S1901.** $L_i=V_i\cap R^{N_i}$ is saturated, so $R^{N_i}/L_i$ is finitely generated and torsion-free over the DVR $R$, hence free, and $R^{N_i}=L_i\oplus P_i$. An element of $(V_1\otimes V_2)\cap R^{N_1N_2}$ has zero components in the three other summands, because these stay independent over $K$. So it lies in $L_1\otimes L_2$; induct on $j$. The exponent clause goes through elementary tensors, and the $r$ clause takes $e_i=r(V_i,V'_i)$, finite since $V_i\subseteq V'_i$. Citation check: S0821(iv) does not say "tensor products of stabilizer states are stabilizer states" in those words, but $\chi_R(s\otimes s')\le1$ with unit entries on the support gives it, and it is immediate from S0100 (flat $A\times A'$, phase a product of the normal forms). A point of a product lies in $\prod_i\lvert T_i(x_i)\rvert$ product pieces, and the maximum is taken coordinatewise.

**S1902.** $t\in L_V$ is a function of the signature, so it is constant on the sets $a(T,\zeta)$ with values in $R$, and $t=0$ off the supports. For a dependent spanning set, take a basis inside it: the spanning-set signature refines the basis signature, and it vanishes where the basis signature does, so S0825 applies. Inclusion-exclusion needs $\lvert T'\rvert\le\mu$, which holds. With unique $a_l,b_l\in\{0,1\}$, $\tau_l=\zeta_l$ iff $\lambda_l=a_l$ and $q_l=b_l$. Since $F\subseteq A_{T'}\subseteq A_l$ for $l\in T$, the product formula is an identity on $F$, and $(-1)^{\sum_Sq_l}\mathbf 1_F$ is a real stabilizer state or $0$. These states depend only on $(T',T,a,S)$, not on $b$, which gives $4^{\lvert T\rvert}$ per pair and $\sum_{\emptyset\ne T\subseteq T'}4^{\lvert T\rvert}=5^{\lvert T'\rvert}-1$. Then $2^{\lvert T\rvert}\mathbf 1_a\in L_S(V'')$ and $\varpi^{2\mu}=(2i)^\mu$ give the exponent. Every atom indicator lies in $V''$, so $V\subseteq V''$. $N\le\sum_{k\le\mu}\binom Mk\le(M+1)^\mu$ by counting maps $[\mu]\to[M]\cup\{*\}$; this also holds if $\mu>M$. Pointwise check on $s_1=\mathbf 1$, $s_2=(-1)^{x_1x_2}$: $\tfrac12(1-(-1)^{x_1x_2})=\mathbf 1_{11}$.

**S1903.** Exponent: $e(1)=0$, $e(2)=2$, $e(\mu)=2\mu$. $2\mu/\log_2\mu$ increases for $\mu\ge3$ (derivative sign $\ln\mu-1$), and $c(\mu_0)\ge c(3)>3.78\ge2$ covers $\mu=2$. At $\mu_0=3$, $\mu=3$ equality holds exactly. The case $\mu_i=2$ needs S1920, not S1902: $e=4$ would break $c(3)$. Lattice form of S1920: apply its "in particular" clause to the coordinates of $t$ in $B_i$. Its proof checks, since $(R/\varpi^3)^\times\cong\mu_4$ and a sum of two fourth roots of unity is $0$ or has valuation $1$ or $2$. Dimension: $M_i=\lvert B_i\rvert\ge\mu_i\ge3$ and $5(M+1)\le M^{\log_320}$ for $M\ge3$, with equality at $3$. $V'=V$ clause: $V'_i=V_i$ and S1901.

Moreover clause: S1723(a) needs $n,M\ge2$, and the card has no $n\ge2$. Repair, with $n_i$ the block size. (1) If $n\ge2$ and a factor has $n_i=1$, S1722's bound is monotone in $n$, so $\dim V'_i\le((2n+5)(M_i+1))^{\mu_i}\le(nM_i)^{3\mu_i}$, with $M_i\ge\mu_i\ge2$. (2) If $n=1$, then either $V=Ks$ with $L_V=Rs$, or $V=K^2$ with $L_V=R^2$ spanned by the two point states. In both cases $L_V\subseteq L_S(V)$, and $V'_0=V$ meets the bound ($1\le1$, resp. $2\le2^{3\mu_0\max(1,\log_2\mu_B)}$). $n=0$ is outside the ledger's convention. Then $\prod_{\mu_i\ge2}(nM_i)^{3\mu_0}\prod_{\mu_i=1}M_i\le(n^{j'}M)^{3\mu_0}$, and $j'\le\log_2\mu_B$ gives the exponent $\max(1,\log_2\mu_B)$.

Attacks tried on S1903, all failed: the case $\mu_i=2$ inside $\mu_0\ge3$ (handled by S1920); $M=1$; all $\mu_i=1$; towers, $e=2m=2\log_2\mu_B$. A zero factor $V_i=0$ makes $\log_2\mu_B$ undefined and is degenerate, not a counterexample.

## 5. Flags outside the batch

None.
