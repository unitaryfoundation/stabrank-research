# Referee batch R13 (round 37)

Cards: S4013, S4016, S4025, S4027. Proof pointer read: `attacks/round35-repair/W2-L-note.md`, sections 0, S4011, S4013, S4015, S4016, S4025, S4026-S4028; route 46 Theorems 2.1 and 6.1. Each verdict was reached from the Statement and the pointer, before any History, and every computation below was redone by hand.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4013 | Correct | yes | Union bound on $F_E$ with the two tails each at most $2^{-\lceil b\rceil-3}$ contradicts the lower bound $2^{-b-1}$; S3805 gives $\mathrm{codim}_E(F_E)\le\lvert S_{\mathrm{low}}\rvert$. All constants re-derived. |
| S4016 | Correct | yes | S2824(2) applies at layer $k-r_1$ to the projected hull; $k-r_1\ge1$ follows from $d_*\ge1$; weights lift by $r_1$; S4011 and the union bound give both displays. |
| S4025 | Correct | yes | Each point of $F_*(T)$ uses all of $T$, so meets at most one further flat; the union misses $\Omega_T^\circ$; sum $<1$ excludes four terms of size $\frac14$. |
| S4027 | Correct | yes | Reduction modulo $\varpi^4$ gives $\rho=1$ and $\sigma-i\equiv\varpi(r_1+r_2)\pmod{\varpi^2}$; both bullets and both valuation claims follow; checked on explicit coefficient triples. |

## Clauses that stand

Not needed: all four cards are Correct.

## `uses` corrections

- S4013: S4015 is listed but the proof of the sealed Statement never invokes it. It serves only sufficient condition (b) in the Description. Dropping the edge changes nothing in the Statement's proof. Nothing is missing.
- S4016: none. S2781 is used by the parenthetical degree bound ($D_T^*\le3(\lvert T\rvert-1)$, S2781(2)), and S2820 by the parity step behind S2824(1).
- S4025: S4014 is invoked for $c^*_l\ge2$, which is not sealed. "At most three with $c^*_l=2$" follows from sum $<1$ alone, so S4014 is dispensable. Nothing is missing.
- S4027: none. The note cites S2401(3); the card rightly lists its successor S4080(3), the same clause.

## Notes

**S4013.** $x_0\in\Omega_T^\circ\subseteq C_T^H\setminus U_{\le T_*}$ gives $x_0\notin A_l$ for all $l\in(H\setminus T)\cup L$, so each $E\cap A_l$ with $l\in S_{\mathrm{low}}$ is proper in $E$ and S3805 applies with $A=E$. Suppose $r=\mathrm{codim}_E(F_E)\le k_0$. The hypothesis at $F=F_E$ gives $\lvert F_E\cap\mathcal P_T\rvert>2^{d'-b-1}$. A high $l$ meeting $F_E$ lies in $\mathcal A\setminus S_{\mathrm{low}}$, so S3806 gives codimension at least $c_*+1-k_0=\lceil b\rceil+\lceil\log_2(2\lvert\mathcal A\rvert+1)\rceil+2$. For $l\in L$, $d'-T_*\ge\lceil b\rceil+\lceil\log_2(2\lvert L\rvert+1)\rceil+2$. Each tail is at most $2^{-\lceil b\rceil-3}$, using $a/(2a+1)\le\frac12$; the total is at most $2^{-b-2}$. Edge cases: $S_{\mathrm{low}}=\emptyset$ gives $F_E=E$; $\lvert\mathcal A\rvert=0$ or $\lvert L\rvert=0$ give an empty tail. The Description's conditions (a) and (b) also check.

**S4016.** The projection onto the variable coordinates is injective on $F_*(T)$, so $\widetilde F$ has dimension $d_*$. The image of $\Omega_T^\circ$ lies in $\Lambda_{k-r_1}$ and spans $\widetilde F$, hence $\mathrm{aff}(\widetilde F\cap\Lambda_{k-r_1})=\widetilde F$: take $A=\widetilde F$ in S2824. The hypothesis forces $d_*\ge1$; if $r_1=k$ then $\Omega_T^\circ$ is one point and $d_*=0$, so $k-r_1\ge1$. $Q(x_0)=1$ by S2621(1), so $Q\ne0$. $d_*-D_T^*\ge k-r_1+1$ gives a pinning set outside the maximal monomial. Pinned points of $\widetilde F$ have weight at least $k-r_1+1$ and parity $k-r_1$, so at least $k-r_1+2$; add $r_1$. $\dim F_+\ge D_T^*\ge0$, so $F_+\ne\emptyset$. Both displays follow from S4011 with $F_+\cap\Lambda_k=\emptyset$, and $\lvert F_+\cap U_{\le T_*}\rvert\le\lvert L\rvert2^{T_*}$. The card states only $b^*(T,F_+)$, so it avoids the route's unproved passage to $b^*(T,F_*(T))$. Hand check: $k=1$, $n=3$, $A_l=\{x_1+x_2+x_3=1\}$, $c=\tau=1$, singleton $-\delta_{111}$, $T_*=1$: $d_*=2$, $r_1=0$, $D_T^*=0$, $F_+=\{111\}$, weight $k+2$, both displays hold.

**S4025.** $F_*(T)\subseteq A_T$ because $A_T$ is a flat containing $\Omega_T^\circ$, and $T\subseteq H'$, so each point lies in at most one flat of $H'\setminus T$. This covers two indices with the same flat. Sizes then add, and $\Omega_T^\circ\ne\emptyset$ misses every $A_l$ with $l\in H\setminus T$, so the union is proper. The empty index set gives $0<1$. The route's overlap condition at $H'=H_{\mathrm{deep}}$, $\lvert T\rvert=4$ is the card's.

**S4027.** At $x$, S2240(1) gives $u_1+u_2\rho+\varpi^2u_3\sigma\in\varpi^{e_1-e_{\mathrm{sh}}}R\subseteq\varpi^4R$. Modulo $\varpi^3$: $1+\rho+\varpi^2\equiv0$. Testing $\mu_4$: only $\rho=1$ works ($2+\varpi^2=2\varpi$ has valuation 3), which agrees with S4080(3) at $\zeta_{12}=-1$. Modulo $\varpi^4$: $u_1+u_2=2+\varpi^3(r_1+r_2)$, $2=-i\varpi^2$, and $\varpi^2u_3\sigma\equiv\varpi^2\sigma$. Dividing by $\varpi^2$ gives $\sigma-i\equiv\varpi(r_1+r_2)\pmod{\varpi^2}$. If $r_1+r_2\in\varpi R$ then $\sigma=\pm i$ and $v_\varpi(\sigma-i)\in\{2,\infty\}$. Otherwise $v_\varpi(\sigma-i)=1$ and $\sigma=\pm1$. Since $\tau_{l_3}-i\tau_{l_1}=\tau_{l_1}(\sigma-i)$, both valuation claims follow. Checks at $e_{\mathrm{sh}}=0$, $e_1=e_2=4$, $e_3=2$: with $r_1=r_2=r_3=0$ the sum $c_1+c_2+\sigma c_3$ is $-\frac12(1+i\sigma)$, integral for $\sigma=\pm i$ and of valuation $-1$ for $\sigma=1$. The Description's decomposition with $r_1=1$ was also rechecked: $c_1+c_2+c_3=-i$, $\sigma=1$, the second bullet.

## Flags outside the batch

- S4010 item 3: $\tilde r_\lambda(T,F)$ depends on the basis $I_F(T)$ (rank 2 family $1,(-1)^x,i^x$: value $0$ or $1$), so $b^*(T,F)$ needs a fixed choice. Harmless: S2781(2) holds for each choice.
- S4027: the sealed text says "in the setting of [[S2401]]", a refuted card, for the setting only. S2401 is not in `uses`, so no taint.
- W2-L note, sections S4026 and S4028, cite S2401(2) and S2401(4). Clause 2 and the first bullet of clause 4 stand, but S2401 is refuted; those cards should list S4080.
