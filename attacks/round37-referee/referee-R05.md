# Round 37 referee, batch R05

Referee: R05. Date 2026-10-31. Cards S3784, S3792, S3793, S3794, S3798. Each verdict was reached from the sealed Statement and the proof pointer, before any History or earlier referee file was read. Math read by hand; nothing was run.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3784 | Correct | yes | Paths have at most $e$ edges, each adds at most $m_*$ to codimension, $\ell(h)\le1+m_*\ell(h-1)$ gives $(m_*+1)^e$; every leaf has $M\le I_*$. All three bounds check. |
| S3792 | Correct | yes | Rank 6 is S2462(3). In rank 5, every profile and every $k$ of S3791 is covered; Lemma 9.1 and the $m=4,5,6$ branches all check. |
| S3793 | Correct | yes | $\bar\tau_j$ normalisation makes the level set an atom of $V_5$; S4241 gives $a_{\max}(V_5)\le4$, S0541 gives $k_0\le2$, S0540 adds it. |
| S3794 | Correct | yes | $\varpi^4c_a(\tau_a-\tau_b)\in R^A$ and valuation at most 2 give $\varpi^6c_a\in R$; then $\varpi^6t\in L_S(V)$. Three lines, hypothesis explicit. |
| S3798 | Minor | yes | The pointer cites S2880 on $F$, beyond its sealed global setting. S2880's steps are pointwise and rerun on $F$; the rest (S3783, S0047) checks. Repair in the note. |

## 2. Clauses that stand

No card is below Minor, so nothing is listed.

## 3. `uses` corrections

- S3784: none. S2360 is invoked only for the shape of the split, which the Statement cites; keep.
- S3792: none. All six are invoked (S0100 definitions, S2100 for $s_{\mathbb R}(6)=6$, S2462(3), S3788 and S3789 for the profiles, S3791 for $A^{-1}$).
- S3793: none. The note and Description say S2161; the card correctly lists S4241, whose first display is the same.
- S3794: none.
- S3798: none. The rerun of S2880 needs no card beyond the four listed.

## 4. Notes

**S3784.** Internal nodes are exactly those with $M>I_*$, so a code child is a leaf and only the last edge of a path can be a code edge. Hence $M(F^{s-1})\le M_0-(s-1)r_{\min}$ and $M(F^{s-1})>I_*$ give $s-1<(M_0-I_*)/r_{\min}\le e$, so $s\le e$. Code and complement edges both add at most $m_*$. The recursion closes: $1+m_*(m_*+1)^{h-1}\le(m_*+1)^h$. Small case: $M_0=3$, $I_*=0$, $m_*=r_{\min}=1$ gives a chain of 3 splits, 4 leaves, $e=3$, $4\le8$, codimension $3\le3$. Hypotheses that cannot be met (for instance $M(F)<r_{\min}$ at an internal node) are vacuous, not counterexamples.

**S3792.** Renormalisation: with $\ell_1=0$, squaring gives $\ell'_l=\ell_l$, so $K$ is unchanged and $N'_K=N^{\mathbb R}_{F_a}$. Then rows lie in $Q_{w_0}$ with the all-ones row present, so S3788 and S3789 apply, and $Z$ can include that row for S3791. Coverage: $k\le3$; $k=2$ forces $\max|w_0|=1$, and clause 3 excludes $(1^6)$, so $(0,0,0,0,1,1)$ (any $k$, treated first) and $(0,0,1,1,1,1)$ are the only $k=2$ cases. Size: $\varpi^5=-4(1+i)$, so $v\ge5$ forces $|\mathrm{Re}|+|\mathrm{Im}|\ge8$; values for $L_1=8$ check. Lemma 9.1: both reductions check, using $i\equiv1+\varpi$ mod $\varpi^2$; $\psi(0)=0$ kills $D$ and $D_1$. At $m=6$: alignment needs all $w_l\ne0$ (true) and $\tau_1=1$ (true after renormalising); an affine hyperplane missing 0 spans, so $\ell_l=0$, $K=A$, a contradiction. At $k=2$, $m=4$: $4A^{-1}=pq^T+2E$ gives $\nu,\tilde p,r$; $\kappa\psi\equiv\nu\lambda$; if $\kappa$ is a unit then $\nu$ is and $\lambda\ne0$; $\psi=\pm\tau_a\mathbf 1_H$ with the sign from $4=-\varpi^4$. The route's wrong steps are not used.

**S3793.** $f\mapsto\bar\tau_jf$ is a bijection of $R^A$ preserving stabilizer states on subflats of $A$, so $a_{\max}$ is unchanged. After it, the level sets in the hypothesis are the atoms of $V_5=\mathrm{span}(\tau_m:m\ne l)$ on $A$. $\tau_l\notin V_5$ by independence. S0541's Statement says "not constant on every atom"; its proof covers the reading used here, non-constant on some atom, since a congruence mod $\varpi^3$ forces constancy on each atom separately.

**S3794.** Both $\varpi^4t$ and $\varpi^4t'$ lie in $R^A$. Pick $x$ with $\tau_a(x)\ne\tau_b(x)$ (independence); the difference has valuation 1 or 2, so $v(c_a)\ge-6$. Then $\varpi^6t=\varpi^2(\varpi^4t')+\varpi^6c_a(\tau_a-\tau_b)\in L_S(V)$. The derivation of the hypothesis is not claimed.

**S3798.** Sectors: pieces active on $F$ split as $L(F)$, $\mathrm{Sh}(F)=\{l\in H_{\mathrm{sh}}:\dim(A_l\cap F)>T_*\}$, $F_{\mathrm{full}}^{\mathrm{deep}}$, $F_{\mathrm{prop}}^{\mathrm{deep}}$, with no overlap and no omission. So $t_{\mathrm{prop}}=\mathbf 1_{\Lambda_k}-t_{\mathrm{sh}}-g_{\mathrm{full}}\in\varpi^{-e_{\mathrm{sh}}}R$ on $F\setminus U_{\le T_*}(F)$.

Repair of the transfer. Sealed S2880 is about a global decomposition, and its proof uses only $t(x)\in\varpi^{-e_{\mathrm{sh}}}R$ at each $x\notin U$. So edges, roots, $\tilde c_l$ and the identity of (1), (2) rerun with $H_{\mathrm{deep}}\to F_{\mathrm{prop}}^{\mathrm{deep}}$ on $F\setminus U_{\le T_*}(F)$. Off $\mathrm{Ov}_3$: one active piece is impossible, $e_1\ne e_2$ is impossible, and the rest are unchanged pairs or anti-aligned edges (Type I and Type II rechecked by hand). So $G=\mathbf 1_{\Lambda_k\cap F}$ off $E$.

Then S3783 with $a=a_N$: $2(T_*+1-a_N)/k\ge e_{\mathrm{sh}}+5$, so shallow pieces score at least 5 and replaced pieces at least 3; the expansion is the hypothesis. $S\subseteq\mathrm{cl}_k(E)$ gives $h_S(k)\le h_E(k)$ (trivially if $S\subseteq E$), and subadditivity with the cover bound of S0047 gives the sealed chain. The Description's two sufficient thresholds also check.

## 5. Flags outside the batch

- S3797: $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$ is defined by reference to S2880(3), which is sealed only globally. Explicit form: $\{x\in\mathrm{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))\setminus U_{\le T_*}(F):\sum_{\mathcal K}c_{r_{\mathcal K}}\sum_{l\in T(x)\cap\mathcal K}\tau_l(x)\ne0\}$; it depends on the chosen roots.
- S0541: "not constant on every atom" should read "non-constant on some atom"; S3793 relies on that reading, which is what the proof gives.
- S3793 Description and W2-A note section 9 cite refuted S2161; the first display is unchanged in S4241, so the text only needs re-pointing.
