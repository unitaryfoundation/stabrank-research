# Referee N91 (round 36)

Date 2026-10-30. Cards: S3953, S3955, S3966, S3982, S3985, S3993, S3995, S4028. Each verdict was reached from the Statement and its proof pointers, without reading the card's History or any referee file.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3953 | Correct | yes | Both clauses rechecked: S2620(3) and S2303(2) on $F_p$ and $G$, S2621(1) for the covering, S3951 for $\rho_{l'}\ge2$, top monomial survives pinning, division by $2^{p-3}$ gives the display. |
| S3955 | Minor | yes | Maximum matching union hits every support; deleting a coordinate and S4090(1) give the bound. Repairs: $k\ge1$ is implicit (needed for $D_{k-1}$), and $h_E$ is defined only in the S0047 pointer. |
| S3966 | Correct | yes | Note section 4 is exact: support count $2^{d_0-3(m-1)}\le M2^{\bar d(m+1)}$, recursion gives $\bar d(m)-1$, S3965(1) converts to $d_{\mathrm{pair}}$, $s_{\max}$. |
| S3982 | Correct | yes | Clause 1 is S3980 plus S2621(1) and S4090(1). Clause 2: every inequality of note section 5 rechecked, both branches of $D_k(d)<2^{b-1}$, and $\rho\le|T|$ with the S4031 recursion. |
| S3985 | Correct | yes | S3983 and S2880(1) put the two-term sum in $\varpi^{-(e_{\mathrm{sh}}+2)}R$; strict triangle forces equal depth; at $e\ge e_{\mathrm{sh}}+5$ the sum lies in $\varpi^3R$, so it vanishes; equal roots give $r_{\mathrm{deep}}=0$. |
| S3993 | Correct | yes | Partition is exhaustive; S3992(1) gives the cone membership and $T_{\mathcal F}(y)\subseteq K^{(0)}$; both double counts hold for any $U$, $\mu\ge1$, $1\le t\le\mu$, using S2722(1). |
| S3995 | Correct | yes | Clause 1 is set theory from the S2882 partition. Clause 2 is S2761(1),(2),(3) inside $\mathbb F_2^S$ with $H'=H_{\mathrm{prop}}$; the hypothesis $y_0\notin U$ is not needed. |
| S4028 | Correct | yes | From $u_1+u_2\rho+\varpi u_3\sigma\in\varpi^3R$: modulo $\varpi^2$ gives $\rho=\pm i$, then $1+si=\varpi i^{(s-1)/2}$, then division by $\varpi$ gives the congruence. Consistent with S4080(4). |

## 2. Clauses that stand

No card is below Minor. Every clause of all eight cards stands.

## 3. `uses` corrections

- S3953: none needed. S2822, S2841 duplicate S3360(1) here, and S2824 is cited by analogy only: the 2-pin monomial step is proved inline. Harmless, keep.
- S3955: add S0047 for the symbol $h_E(k)$, which S0041 and S4090 do not define. No proof step needs it beyond rank at most the number of points.
- S3966: none. S3964 only through the setting of S3965.
- S3982: none.
- S3985: none.
- S3993: none.
- S3995: none. S2882 supplies the partition only.
- S4028: none. S2401 is rightly absent from `uses`; S4080 replaces it.

## 4. Notes

**S3953.** Lower bound: $g(x_1)=1$, so $P\not\equiv0$, and $\psi_*$ is weaker than the max of the two bounds since it carries the ceiling. The Clifford phases on $F_p$ have the form $\omega i^{\lambda}(-1)^q$, and $\lambda$ as an XOR converts to a $\mathbb Z_4$ form $m\cdot x+2q'$, so S2303(2) applies with $s=m$. Upper bound: $y\in F_p\subseteq A_T$ off $\Lambda_k\cup U_{\le T_*}\cup\bigcup_{l'}A_{l'}$ lies in $C_T^H\setminus U_{\le T_*}$, so $g(y)=0$. $\rho_{l'}\ge2$ from S3951, since $x_i\notin A_{l'}$. Clause 2: a monomial mapping to $\prod_{S_*}c_j$ after pinning has degree $r+a+b$, so $a=b=0$ by maximality. Case $r=0$, $p=3$ checked: $G$ is a point. Note that the proof pins inside $(c_1,\dots,c_{p-1})$; $c_p$ being an affine function changes no degree.

**S3955.** At $k=0$, $E=\{0\}$ the display reads $1\le0$ with $D_{-1}=0$. This is not a counterexample: S4090 defines $D_j$ for $j\ge0$, so $D_{k-1}$ presupposes $k\ge1$, and route 42 section 1 fixes $k\ge1$. Otherwise: $E\subseteq\bigcup_{i\in U_{\mathrm{hit}}}(\{y\in\mathrm{aff}(E):y_i=1\}\cap\Lambda_k)$; deleting $i$ is injective on that flat, lands in $\Lambda_{k-1}$ of $\mathbb F_2^{n-1}$, and $D_{k-1}$ is non-decreasing. Checks: $k=1$, $E=\{e_1,e_2\}$ gives $2\le2$. $h_E(k)$ as in `attacks/round24-k5/02-schur.md` is the rank of restriction, at most $|E|$.

**S3966.** Hypothesis use: $y\ne x_0$ in the support is off $\Lambda_k$ by S3965(3); if $y\notin U_{\le T_*}$ then $T'=T\cup\{l'\}$ meets $(E_0\setminus\{x_0\})\setminus U_{\le T_*}$. Count: $1+|L|+|H\setminus T|=1+M-m\le M$, $\bar d(m+1)\ge T_*$ from the recursion. $E_0\subseteq A_T$ by S3965(2). S3965 is `proved` but unrefereed; its clauses (1)-(3) were rechecked here: disjoint even-weight $u$ gives $|y|\ge k+2$, and $\sum_w r_w\le k-r_1(B)$ since coordinates constant 1 are singleton classes.

**S3982.** $T$ need not be flat-closed: a non-closed $T$ has empty cell, excluded by hypothesis. $\overline{T\cup\{l'\}}^H$ is not defined on the card; it means $\{l\in H:A_l\supseteq A_T\cap A_{l'}\}$ as in S2622, so $A_{T'_{l'}}=A_T\cap A_{l'}$. Clause 2 numbers: $b\ge d_{\mathrm{cut}}(|T|+1)+\lceil\log_2M\rceil+3\ge T_*+3$; $d_{\mathrm{cut}}(1)-T_*\ge3(|T|-1)\ge3(\rho-1)$; $D_k(d+1)\le2D_k(d)$; low and visible terms total at most $M2^{d_{\mathrm{cut}}(|T|+1)}\le2^{b-3}$; so $2^b<2^{b-1}+2^{b-3}$. S3980 (unrefereed) rechecked: $\mu_4$-invariant predicate applied to the expansion on $I(T)$ of S3972.

**S3985.** $\mathcal K(l)$ and $e_{\mathcal K}$ are not defined in S3983 or S2880; they mean the component of $l$ and its depth, constant since edges join equal depths, and isolated vertices are singleton components. Then $v(c_{r_{\mathcal K}})=-e_{\mathcal K}$. Fact (F) of the note checked on $1+\zeta$. S3983's identity rechecked: on the punctured cell $T_{\mathrm{deep}}(x)=T$ in S2880(2), and residual clusters vanish on $A_T$.

**S3993.** $\Lambda_k^{(0)}(W_l)\ne\emptyset$ forces $0\in W_l$ (S2722(1)). $W_{T'}\ne\emptyset$ for $T'\subseteq K^{(0)}$, as all contain 0, so every summand is defined. For a $t$-subset $T'$ of $T_{\mathcal F}(y)$, S3992(1) at $T'$ gives $y\in\Lambda_k^{(0)}(W_{T'})$. The set $\mathcal A^{(0)}_\mu$ contains $T_{\mathcal F}(y)$ for $y$ in the cone off $U$.

**S3995.** Dimension: with $a_0,a_v$ the parts of $\mathrm{supp}(y_0)$, $\dim E_{\ker}=s_0-a_0+\sum_v\max(0,s_v-a_v-1)\ge s_0+d_{\mathrm{pair}}-k$. A point of $E_{\ker}$ is $y_0+z$ with $z$ disjoint from $y_0$, and $y_0\notin W_{l''}$. S2882's $s_{\mathrm{full}}\ge1$ is not needed for the partition; if $F_{\mathrm{full}}$ is empty, $T=T'$.

**S4028.** Setting of S2401 is that of S2400, with $\varpi^3$ normalization from S2342(1). $e_1-e_{\mathrm{sh}}\ge3$ gives the right side in $\varpi^3R$. Two signs: $s=-1$ gives $1-i=\varpi\cdot(-i)$. Against S4080(4b) with $\kappa_1=\kappa_3=1$, $\zeta_{12}=-1$: agrees, since $i\equiv-i\pmod{\varpi^2}$. Route 18 proof (3) gets the same by subtraction of $\varpi^{-e_l}$.

## 5. Flags outside the batch

- S3965, S3980, S3983 are `proved` and unrefereed; the clauses used here were rechecked, but they need their own referee.
- S4028's sealed Statement names refuted S2401 as its setting. Harmless: the setting equals that of S2400 and S4080.
- S3955's Description cites S2420(1); the live card is S4090.
- S0047: $h_U(k)$ is defined only in its pointer, so every card using $h$ inherits this (already noted by N35).
