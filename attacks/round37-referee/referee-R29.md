# Referee R29 (round 37)

Cards: S3873, S3875, S3879, S3890, S3954, S3957. Each verdict was written before reading the card's History. No script run; every check is by hand.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3873 | Correct | yes | S3872(1) and S3871 force the atom $\zeta_{12}$ and $e_3=e_{\mathrm{diff}}$; S2240(1) plus $e_1\ge e_{\mathrm{sh}}+3$, $e_{\mathrm{diff}}\ge e_{\mathrm{sh}}+1$ empties the 2-cell; the set identity follows from cell disjointness. |
| S3875 | Correct | yes | Live proof is W3-B note section 5: S3881(i) with $\rho\le2$; three proper flats plus the pair give $\mathrm{Ov}_4$, so the last term is empty. Subadditivity sums over $q$. S2883 is not needed. |
| S3879 | Correct | yes | $F_*(T,a)\subseteq A_{T,a}$ gives $\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}\subseteq\mathrm{Ov}_3^{\mathrm{lo}}$, so S3000(3) applies to any $E_3,E_4$. Second display: maximal hulls and $h_F(k)\le D_k(T_*)$. |
| S3890 | Correct | yes | S3020(1) on $F=\mathcal P_v(x_0)$, $d=s_v-1$, with S4161(1) for the layer count, then Kraft and averaging. The hypothesis forces $d\ge\psi_*(s_{\mathrm{full}})+2$, so S3020(1) applies. |
| S3954 | Correct | yes | Note (2.1) holds: $d\ge T_*$ covers $L$, $T\cup\{l'\}$ qualifies by S2621(1). Case $p-1\ge r+2$ uses S3953(2); otherwise $p\le3M$ and $7M2^d\le3M$ is false. |
| S3957 | Correct | yes | $F=\mathrm{aff}(E)$ is its own layer hull, so S2820(3), S2821(3) bound $|F\cap\Lambda_k|$; S3955 with $\nu(E)\le p_{\max}$; S4302(1) is Erdos-Rado. Case $r_1=k$ is one point. |

## Clauses that stand

Every card is Correct, so nothing to list.

## `uses` corrections

- S3873: none.
- S3875: none. `uses` is already right: S3881 in, S2883 out.
- S3879: none.
- S3890: none. The step invoked is S3020(1), not S3020(2) as sealed; see the note.
- S3954: invoked but not listed: S3360(1) ($|F_p\cap\Lambda_k|=p$ in Case 2), S3950 ($F_p\subseteq A_T$). Listed but not invoked directly: S2303, S2620 (they enter only through S3953). Both added cards are reached through S3953, so no status changes.
- S3957: optional: S0047 supplies the symbol $h_E(k)$ and is reached only through S3955.

## Notes

**S3873.** Part 1: $x\in\Omega_T^\circ$ lies in one atom $Q_{12}(\zeta)$; S3872(1) gives $e_3=e_{12}(\zeta)$. S3871 gives $e_1-1$, $e_1-2$, $\le e_1-3$, so $e_1-e_3\ge3$ forces $\zeta=\zeta_{12}$, $e_3=e_{\mathrm{diff}}$. $l_3\in H_{\mathrm{deep}}$ gives $e_3\ge e_{\mathrm{sh}}+1$, hence the "in particular", also at $e_{\mathrm{diff}}=-\infty$. Part 2: on a 2-cell point off $U_{\le T_*}$, $e_{12}(\zeta)\le e_{\mathrm{sh}}$ by S2240(1); the three possible values are $\ge e_{\mathrm{sh}}+2$, $\ge e_{\mathrm{sh}}+1$, $\ge e_{\mathrm{sh}}+1$. Set identity, both inclusions checked. The route proves only $e_{\mathrm{diff}}\ge e_{\mathrm{sh}}+3$; the range $e_{\mathrm{sh}}+1,e_{\mathrm{sh}}+2$ is proved in the card's Description, not in a pointer.

**S3875.** The Description's proof paragraph and W2-E note section 7 still cite S2883(2), which is refuted. W3-B note section 5 replaces it. Hypotheses of S3881(i): $\dim F_q>T_*$ since $\lceil7k/2\rceil>\lceil5k/2\rceil$; $F_{\mathrm{full}}^{\mathrm{deep}}\ne\emptyset$; $g\in R$; $\rho\le2$. I reran the $\rho\le2$ case: two ratio values give $c_{l_j}\in\varpi^{-2}R$, one gives a single term in $R$; kind (A) of W2-F Lemma 1.1. At $x\in F_q$ off $U(F_q)$ in three proper flats, $x$ has at least 4 deep flats, also if $l_{1,q}=l_{2,q}$. Then $\mathrm{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}})\setminus U(F_q)=\emptyset$. $h$ of a union is subadditive, $|L(F_q)|\le M$. The dimension hypothesis is stronger than the proof needs. R12's phantom hub fails the $\mathrm{Ov}_4$ hypothesis, as it should: a point of $F\cap\Lambda_k$ has $2^r$ deep characters and is off $U(F)$.

**S3879.** Checked S3000(3) back to its proof: web pieces have dimension $>T_*$ and depth $\le e_{\mathrm{sh}}+2$, and S4060 at $e=e_{\mathrm{sh}}+2$ has $T=T_*$. Off-layer points are paid because $E_3,E_4$ are subsets of $\mathbb F_2^n$. The slices of S3000 and S3878 agree (S3870). For a slice with $\dim A_{T,a}\le T_*$, $\Omega_{T,a}^\circ\ne\emptyset$ and $F_*(T,a)\subseteq A_{T,a}$, so the slice is in $\mathrm{Ov}_3^{\mathrm{lo}}$. Second display: each low hull lies in a maximal one; $h_{E_3}(k)\le|\mathcal F|D_k(T_*)$. $T_*\ge k$ holds for $k\ge2$, even at $a_N=0$.

**S3890.** The Description says S3020(2), but its sealed hypothesis has $D_k(d)>\binom{s_v}{r_0}$, so it is stronger than the card's; the card needs the rerun, and I did it. $F_{\mathrm{full}}^H(F)=\mathrm{cl}_{\mathrm{par}}$ since $d>T_*$. $\binom{s_v}{r_0}\ge1$ makes $d-1-\psi_*(s_{\mathrm{full}})\ge1$. $\psi_*(\rho,r)\le\psi_*(s_{\mathrm{full}})$. Then $|U_{\mathrm{prop}}|>2^{d-\psi_*-1}$, so $F_{\mathrm{prop}}^H\ne\emptyset$, and averaging gives codimension $\le\psi_*+\lceil\log_2M\rceil+1$. $l'\in H\setminus\mathrm{cl}_{\mathrm{par}}$ since $T_*<\dim(A_{l'}\cap F)<d$. The Statement cites refuted S2885 for its setting only; that setting is intact in S4161.

**S3954.** Case 1: a pair outside $S_*$ exists since $p-1-r\ge2$, and $P\not\equiv0$ since $g(x_i)=1$. Rechecked S3953(2): the top monomial survives pinning, $|c|\ge3$ on $G$. $2^{p-3-\psi_*}\le M2^d$ is the sealed bound. Case 2: $r\le3(m-1)$ gives $p\le3m-1\le3M$; assuming the bound fails gives $8M2^d\le p+M2^d$. Only $|T'|=|T|+1$ is used.

**S3957.** $E\subseteq F\cap\Lambda_k\subseteq F$ gives $F^{(k)}=F$. Second term: $(k-1-r)/2+1/(k-r)$ decreases in $r\le k-1$, so $\le c_k$. For $r_1=k$: $E$ is one point, $d=0$, every term is at least 1 ($s$ is a max over an empty set; any value $\ge0$ works). A matching of size $\nu\ge2$ is a sunflower with empty core, so $\nu(E)\le p_{\max}$. The Description cites refuted S3124(1); the live citation is S4302(1), already in `uses`.

## Flags outside the batch

- W2-E note section 7, first paragraph, still derives S3875 from refuted S2883(2); only W3-B note section 5 is sound. The same holds for the proof paragraph of S3875's Description.
- S3957's Description cites refuted S3124(1); S4302(1) is the live card.
- S3890's sealed Statement links refuted S2885 for its setting; S4161 carries the same setting.
- S3881's Description still names S0183; its `uses` was re-pointed to S4220.
