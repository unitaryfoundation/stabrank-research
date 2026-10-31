# Round 37 referee batch R12

Cards: S3862, S3865, S3867, S3869. Verdicts formed before reading any History of these cards and before opening any referee file.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3862 | Correct | yes | Support off $B$ lies in $\Omega_T^\circ$; Reed-Muller gives the first term; S2780(3) or $W=F$ at $d=d_0$ gives a clean $d_0$-flat, contradicting the definition of $d_0$. |
| S3865 | Correct | yes | Support containment from S2621(1) plus the union bound give the display; pigeonhole on $\mathcal I$ gives the upper codimension bound; S4156(2) gives $\ge2$. |
| S3867 | Correct | yes | Off-layer support off $U_{\le T_*}$ lies in a starred flat; the count $D_k(d)+M2^{d_{\mathrm{up}}}<2^{d-D}$ holds under both negated bounds, using $d_{\mathrm{up}}\ge T_*$. |
| S3869 | Minor | yes | Every clause is proved by the $N(x)$ count. Slip: $\mathrm{Ov}$ is not defined in the setting chain and $\mu$ is not said to be an integer; repaired by S3766's index count, $\mu\in\mathbb Z$. |

## Clauses that stand

All four cards hold in full, so nothing is listed.

## `uses` corrections

- S3862: none. All of S2620, S2621, S2780, S3760, S3860, S4090 are invoked, and nothing else is.
- S3865: none. S2621, S3760, S4156 are invoked. S3860 appears only in a non-sealed remark in the Description, so it is rightly absent.
- S3867: none. S2621, S3760, S3860, S4090 are invoked.
- S3869: S2620, S2621, S3760, S3868, S4090 are invoked. The sealed $\mathrm{Ov}_{m+\mu+1}(H)$ needs a definition; the ledger's is in S3766's Statement, which is otherwise not invoked. Add S3766 to `related`; rule 3 ("including definitions") would allow `uses`.

## Notes

**S3862.** The route proves the case $D=D_T(F)$, $\dim F>d_0$. The card's own proof covers the two extensions, and I rechecked both.
- $d_0\ge D+1\ge1$, because $2^0>D_k(D)$ fails. So the denominator is nonzero, $d>D$, and the $\lceil\cdot\rceil$ term is $\ge1$.
- $D\ge0$: $P_T^{\ne0}(x_0)=1$ by S2621(1), so $P|_F\not\equiv0$ and S3860 applies.
- First term: if $x\in\mathrm{supp}(P|_F)\setminus B$ then $x\in C_T^H\setminus U_{\le T_*}$, so $x\in\Lambda_k$ by S2621(1), so $x\in\Omega_T^\circ$. S2620(3) on $F$ with $\mathcal S=\mathbb C\setminus\{0\}$ finishes.
- Second term: $x_0\notin B$, so S2780(3) applies for $d>d_0$ (it needs $1\le d_0<d$, and its clause 3 allows any $B\subseteq A\setminus\{x_0\}$). At $d=d_0$, $|B|<1$ forces $B=\emptyset$. On $W$, $\deg(P|_W)\le D$, so $2^{d_0-D}\le|W\cap\Lambda_k|\le D_k(d_0)$ by S2620(3) and S4090(1), against S3860.
- Sharpness check: $\mathbf 1_{\Lambda_1}=\mathbf 1_{\mathbb F_2^n}-\sum_{x\notin\Lambda_1}\mathbf 1_{\{x\}}$, $T_*=0$, $T$ the full piece, $F=\mathbb F_2^n$, $D=0$, $d_0=2$. Then $|B|=2^n-n$, equal to the first term.

**S3865.** $F\subseteq A_T$ because $E\subseteq A_T$.
- Containment: $\mathrm{supp}(P|_F)\subseteq(F\cap\Omega_T^\circ)\cup(F\cap U_{\le T_*})\cup(F\cap U_T^H)$, by the S2621(1) step above. This gives the right inequality, and $|F\cap U_T^H|\le\sum_{l'\in\mathcal I}|F\cap A_{l'}|=2^d\mathcal K_H(F)$ gives the left one.
- Partner: the extra hypothesis gives $\mathcal K_H(F)\ge2^{-D-1}>0$, so $\mathcal I\ne\emptyset$ and $|H\setminus T|\ge1$; the logarithm is defined. If $H\setminus T=\emptyset$, the display contradicts the extra hypothesis, so the clause is vacuous. Some term is $\ge2^{-D-1}/|\mathcal I|$.
- Codimension $\ge2$: S4156(2) with punctures the $l'\in H\setminus T$ meeting $A_T$. These are proper because $T$ is active. $\Omega_T=C_T^H\supseteq E$.
- Same example as S3862: $\mathcal I=\emptyset$ and the display reads $0\ge0\ge0$.

**S3867.** The Statement has no activity hypothesis and needs none; the support size is assumed. Assume $d$ exceeds both terms.
- $d\ge d_0^*(D+2,k)$ gives $D_k(d)<2^{d-D-2}$ by S3860.
- $d$ an integer gives $d\ge d_{\mathrm{up}}+D+\lceil\log_2M\rceil+3$.
- A support point off $\Lambda_k\cup U_{\le T_*}$ is not in $C_T^H$ by S2621(1), so it lies in a flat $l'\in H\setminus T$, and that flat meets $(F\setminus\Lambda_k)\setminus U_{\le T_*}$ at the point itself. So the hypothesis applies to exactly the flats needed.
- Count: $|L|2^{T_*}+|H\setminus T|2^{d_{\mathrm{up}}}\le M2^{d_{\mathrm{up}}}\le2^{d-D-3}$, with $d_{\mathrm{up}}\ge T_*$ used here. With S4090(1) the support is $<2^{d-D-2}+2^{d-D-3}<2^{d-D}$.
- The route's sentence (line 266) is wrong for in-layer points of deeper cells, as the card says. W2-E-note section 3 repairs it, and the repair is sound.

**S3869.** Setting from S3868; $r=0$ is allowed and harmless.
- Slip. $\mathrm{Ov}$ is defined in none of S3868, S3760, S2621. Read it as S3766: $\mathrm{Ov}_r(H)=\{x:\#\{l\in H:x\in A_l\}\ge r\}$, counting indices. $\mu$ must be an integer, as a subscript and as the route's $\mu_0-m$: for $\mu=3/2$ the hypothesis gives only $N(x)\le2$. With $\mu\in\mathbb Z$ every clause holds, so no counterexample arises.
- $N(x)\le\mu$: $x\in F_J$ lies in the $m$ flats of $T$ and in $N(x)$ flats of $\mathcal R\subseteq H\setminus T$.
- $\sum_{x\in F_J}N(x)=\sum_{l'\in\mathcal R}|F_J\cap A_{l'}|$ gives $\Sigma=2^{-d_J}\sum_xN(x)$, hence $\beta\le\Sigma\le\mu\beta$. $N=0$ on $\Omega_T^\circ$ gives $\beta\le1-\omega$.
- Cap: each counted flat contributes $\ge2^{-c}$ to $\Sigma$, and $\omega\ge2^{-d_J}>0$ because $x_0\in F_J\cap\Omega_T^\circ$.
- Lower bound: a support point off $\Omega_T^\circ$ lies in $U_T^H$, since $F_J$ misses $U_{\le T_*}$. Its flat is in $\mathcal I$ because the point is in $F$, and is not an $l_j'$ because $F_J$ misses those, so it is in $\mathcal R$. S2620(3) on $F_J$ with $P(x_0)=1$ gives $2^{d_J-D}\le2^{d_J}(\omega+\beta)$; S4090(1) gives the last step.
- The Description's caps $3$ and $7$ follow: the count is an integer $<\mu2^c$.

## Flags outside the batch

- The Descriptions of S3862, S3867, S3869 cite [[S2420]](1), and those of S3865, S3868 cite [[S2842]](2), both superseded. Frontmatter `uses` is already right (S4090, S4156), so this is cosmetic.
- $\mathrm{Ov}_r(H)$ has no definition card: S3766 and S3870 define it in passing, and other Statements use it bare.
- Route 35 Theorem 1.1(3)(a) calls S2780(3) at $\dim F=d_0^*$, outside that lemma's range $d_0<d$. S3862 repairs this; any other user of the route text would not get the repair.
