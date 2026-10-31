# Round 36 referee N16

Batch: S3783, S3785, S3786, S3787, S3788, S3789, S3790, S3795, S4070, S4071.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3783 | Correct | yes | Isolation with at most $a$ forms, pairing, and Ax-McEliece at $k\ge2$ all recheck, including negative $\dim A_s-a$ and empty $A_s\cap W$. Layer corollary follows from monomial separation. |
| S3785 | Correct | yes | Shift law, homomorphism, $P\tau_l=\tau_l$, action formula recomputed. $\psi_x$ splits on $R_U\oplus U'$, giving valuation exactly $2k-r$; $\phi$ is a Pauli-group projection of a stabilizer state. |
| S3786 | Correct | yes | On $H_{1-b}$, $\tau_2=-\xi\tau_1$, so $\varpi^et$ is an $R$-combination of $\tau_1,\tau_l$ ($l\ge3$) and $\phi=\tau_1\mathbf 1_{H_{1-b}}\in\Sigma(V)$. |
| S3787 | Correct | yes | (H) gives one character per class on each coset; S0424 on $U$ (rechecked by a subgroup-averaging argument) gives $\varpi^{e_U}t_\alpha(x_C)\in R$; a sign moves it along the coset. |
| S3788 | Correct | yes | Whole hand enumeration redone: bound $|w_l|\le3$, all multisets, all ranks, all counts. Rank depends only on absolute values. Total $625$ and every $|Q_w|$ confirmed. |
| S3789 | Correct | yes | Both rank-5, $|Q_w|=5$ profiles give five disjoint non-zero degree-$\le2$ indicators, density $\ge5/4$. Row lists and $\sigma\oplus k_{3+j}$ rechecked. Consequences read off the table. |
| S3790 | Correct | yes | $B$ is a basis of the parity lattice when $|\det B|=2^{\rho-1}$; in case 2, Cramer exchange and $\|y\|=1$ force columns and rows $\pm$; all-ones row and column fix signs. |
| S3795 | Correct | yes | Lemma 9.1 rechecked mod $\varpi$, $\varpi^2$. $L_1=4$ gives $m\le4$; cases $m\le2$, $m=3$, $m=4$ each give $\varpi^6t\in L_S(V)$; at $m=4$, $\psi=\pm\tau_a\mathbf 1_H\in\Sigma(V)$. |
| S4070 | Correct | yes | $t(x_a+z)=(N^{\mathbb R}D_ac)(z)$ with $N^{\mathbb R}$ real, and $R=\mathbb Z_{(2)}[i]$; the sign rules are $\tau_l(x_a)=i^{a_l}s_l(a)$. Route 31 Lemma 1.1(1),(2). |
| S4071 | Minor | yes | Route 31 Lemma 1.1(4) omits the term $2\sum(\tilde\alpha_l\text{ div }2)\ell_l$, so its display fails at $\tilde\alpha_l=2$. Repair: Clifford phases are a multiplicative group, so $\psi$ is one. |

No Wrong, Gap, Overclaimed or Unverifiable verdict, and no counterexample was found. Every proof was recomputed by hand (no script run). No referee file, no History of a batch card and no author report was opened; R01, R02, R12 and `W2-A-report.md` were not read. One incidental exposure: a grep for the definition of $e_B$ displayed one Description line of S3787 and the History line of S2461 (out of batch), both summarising R02's example. S3787 was rechecked directly from its sealed text, so this does not carry its verdict. The note itself names R01, R02, R12 in passing.

## 2. Clauses that stand

Not applicable: every card is Correct or Minor, so all clauses stand.

## 3. `uses` corrections

- S3783: none. S0047 is invoked for the isolation lemma and $h_E$; S0052 for the Gauss-sum lemma; S0041 for $\Lambda_k$; S0100 for $R$, $\varpi$.
- S3785, S3786, S3795, S4070, S4071: none.
- S3787: none. S3785 supplies only the notation and shift law.
- S3788, S3790: none; `uses: []` is right. The inputs (Hadamard bounds $48$, $16$, divisibility by $2^{n-1}$) are classical.
- S3789: S2421 is invoked only for the minimum distance of $\mathrm{RM}(2,m)$, a textbook fact S2421 does not state as a clause. Remove it. It makes S3789 depend on a group A card for nothing.
- S3795: `proofs` should also name `W2-A-note.md#sec-9`: Lemma 9.1 and the size bound live there, not in sec-10.

## 4. Notes

**S3783.** For $y\in S\setminus E$ and $p_1$ with $\deg\le k$, $p_1|_E=0$, $p_1(y)=1$: halving gives $p_2$ with at most $\lceil\log_2|S\setminus E|\rceil\le a$ affine forms. The pairing gives $1=\sum_sb_s\sum_{A_s\cap W}\tau_sp_1$. Gauss lemma rechecked directly: for $\ell$ non-constant, $X+iY=(X+Y)+(i-1)Y$ gives $v\ge\min(2\lceil d'/k\rceil,1+2\lceil(d'-1)/k\rceil)\ge2d'/k$ exactly when $k\ge2$. $\deg(q+p_1)\le k$ needs $k\ge2$ too. If $\dim A_s<a$ then $\lceil2(\dim A_s-a)/k\rceil\le0\le\lceil2d'/k\rceil$, so the hypothesis still bounds the term. $E=\emptyset$ makes the hypotheses unsatisfiable ($p_1=1$), consistent with the conclusion.

**S3785.** Test cases: $d=1$, $\tau_l=1$, $\tau_j=i^x$, $U=\mathbb F_2$: $(I+X)(1,i)^T=\varpi(1,1)^T$, $2k-r=1$. $d=2$, $\tau_j=(-1)^{x_1x_2}$, $U=\langle e_1\rangle$: value $2\cdot\mathbf 1_{x_2=0}$, $r=0$, codimension $1$. $\rho|_{R_U}$ is a character, so finitely many equations cut $F$. $\phi$ is $\mu_4$-valued because $2^{k-r}$ and $G_x$ are $\mu_4$ times powers of $\varpi$. Injectivity: a shift by $y\ne0$ is not the identity.

**S3786.** $\phi=\frac12(\tau_1-\xi^{-1}\tau_2)$ checked on both hyperplanes. The coefficient $-2\xi\varpi^ec_2$ lies in $R$ because the remainder lies in $R^A$ and $\phi$ has a unit entry on the non-empty $H_{1-b}$. Then $\varpi^eL_V\subseteq L_S(V)$ is $a_{\max}\le e$.

**S3787.** Direct check of the S0424 step: for $\alpha_0$, choose $W\le U$ with $\dim W\le\lceil\log_2s\rceil$ on which every $\chi_\alpha\chi_{\alpha_0}$, $\alpha\ne\alpha_0$, is non-trivial (halving). Averaging against $\chi_{\alpha_0}$ on $W$ gives $2^{\dim W}e_{\alpha_0}\in R$. $s=1$ is trivial. $e_B$ is not defined in the sealed text; I read it as $\max_{t\in L_V}e(B,t)$ from S0100, the exponent of $L_V/L_B$, and the bound holds for that reading.

**S3788.** Flipping a sign of $w_l$ maps $\{v:v\cdot w=0\}$ to itself by a diagonal $\pm1$ matrix, so the rank depends only on the multiset of $|w_l|$. Multisets are exactly those with $a+c$ even for $a,b,c$ the numbers of $1,2,3$, $\gcd1$, and a zero-sum signing; the note's list is complete for $s\le6$. Row counts up to sign, recounted by subset sums: $11123$: 3; $11233$: 2; $12333$: 3; $11222$: 3; $12223$: 3; $22233$: 1; $112233$: 5, with rank 4 (four rows $(+,-,\alpha,-\alpha,\beta,-\beta)$ span 3 dimensions, plus $\mathbf 1$); $122223$: 4; $122333$: 3. Forced relations $v_1=v_4$, $v_3=v_6$, $v_4=v_5=v_6$ rechecked. Survivors: rank $s-1$ checked by explicit differences. Counts: $15+45+120+10+105+30+300=625$. $|Q_w|$ is half of $|X_{w'}|2^{6-s}$, which gives the table. So this card is a proof by hand, not a computation.

**S3789.** Rows of $N$ lie in $\pm Q_{w_0}$, with $\mathbf 1$ at $z=0$, and rank 5 puts $w_0$ on the S3788 list; $|Q_w|=5$ then forces all five patterns. Profile $(1,1,1,2,2,3)$: solving $3+2(g_2+g_3)+g_4+g_5+g_6=0$ gives exactly the rows $R_1,\dots,R_5$ of the note. $\sigma\oplus k_{3+j}$ vanishes on $R_1,R_2$ and picks one of $R_3,R_4,R_5$. Each $k_l=q_l+q_{l_0}+$const has degree $\le2$. Sums of the five remaining profiles: $2,4,6,6,8$, each with a coordinate of modulus 1.

**S3790.** $L_\rho$ has index $2^{\rho-1}$ and contains every $\pm1$ column, so $|\det B|=2^{\rho-1}$ gives $B\mathbb Z^\rho=L_\rho$; $2\mathbb Z^\rho\subseteq L_\rho$ gives $2B^{-1}$ integral. Exhaustion: $|\det|\in\{1\},\{2\},\{4\},\{8,16\}$. Exclusivity: $8\ne16$. In case 2, $y=\frac14B^Tc$ has $\|y\|=1$, entries in $\{0,\pm\frac12,\pm1\}$, so one $\pm1$ or four $\pm\frac12$, and Cramer excludes the second. Rows: $r|_I=\pm B_z$ and independence give $r=\pm N_z$ on all columns. Columns then extend from $Z$ to $Y$. Signs: the all-ones row forces every column to be $+1$ there, the constant column is then $\mathbf 1$ and forces every row to be $+1$ there, so no pair $\pm$ can occur. A rank-$\rho$ intersection of a row basis and a column basis is nonsingular, so the choice of $Z$, $I$ is legal. An empty matrix ($\rho=0$) is excluded by "$\pm1$ matrix" read as non-empty.

**S3795.** Lemma 9.1: $\tau_l\equiv1+\varpi\ell_l\pmod{\varpi^2}$ since $i\equiv1+\varpi$, $-1\equiv1$. $\kappa=\varpi^{4+m}\gamma\in R$ because $\varpi^4\gamma S=\varpi^4t-\sum d_l\tau_l\in R^A$. $m\le4$: a non-zero $z\in\mathbb Z[i]$ with $v(z)\ge5$ has $|\mathrm{Re}\,z|+|\mathrm{Im}\,z|\ge8>4$. At $m=4$ every non-zero value is $4u$, $u\in\mu_4$, so the triangle equality aligns the four terms, $\psi=\mp\tau_a\mathbf 1_H$, and $\psi\in V$ since $\psi=\varpi^{-4}S$. $S\not\equiv0$ by independence, and $\lambda\ne0$ since $\psi$ has a unit value.

**S4070.** Checked from S2462(1): $\tau_l(x_a+z)=\tau_l(x_a)N^{\mathbb R}(z,l)$. $\mathrm{Re}$ and $\mathrm{Im}$ of $R$ lie in $\mathbb Z_{(2)}$ because $a/b=a\bar b/N(b)$ with $N(b)$ odd, so S0100's $R$ is $\mathbb Z_{(2)}[i]$. The four sign rules follow from $i(x_l+iy_l)=-y_l+ix_l$.

**S4071.** Route 31 Lemma 1.1(4) claims $\sum\tilde\alpha_l(\ell_l+2q_l)$ has mod-2 part $\bigoplus(\tilde\alpha_l\bmod2)\ell_l$ and carry built only from $\tilde\alpha_l\bmod2$. At $M=2$, $\tilde\alpha_2=2$ the sum is $2\ell_2$ and the display gives $0$. Repair: $i^{\ell}(-1)^q$ with $\ell$ linear, $q$ quadratic is closed under products ($i^{\ell}i^{\ell'}=i^{\ell\oplus\ell'}(-1)^{\ell\ell'}$) and conjugates, so $i^{\tilde\alpha\cdot u}=\prod_lh_l^{\tilde\alpha_l}$ is such a phase on $A$. $\bar s\circ L$ is one too, as $L$ is linear onto $W$. With $g_1=\mathbf 1_A$, $g_l=h_l$ on $A$, so $\psi\in V$ when $\sum c_lg_l=\psi$; $\psi$ lies in $\Sigma(V)$ up to a $\mu_4$ choice of ray representative, and in $L_S(V)$ either way.

## 5. Flags outside the batch

- S2421 is in group A (batch N02). A bad verdict there would taint S3789 and its users for no reason; drop it from S3789's `uses`.
- Route 31 Lemma 1.1(4) display is false at even $\tilde\alpha_l$; any card that copies that formula, rather than the conclusion, needs the same repair. S2900 is already refuted.
- S2902, S2903 and S2941 are declared `refereed` but effective `proved`, with S4070 or S3790 as the blocker. They lift when these cards move to `refereed`, subject to their other dependencies.
- W2-A sec-3: the sufficient form $d\ge a-1+\lceil\frac k2(e+3)\rceil$ of S3783's hypothesis needs $k\ge3$ (rechecked); at $k=2$ a user needs $d\ge a+e+3$. S3783's sealed ceiling form is unaffected. Users applying the shorter threshold at $k=2$ were not checked.
- `e_B(V)` appears in S3787, S2161 and S2462; S0100, S0420 and S2462 do not define it, and the search for a defining card was not exhaustive. A one-line definition may be needed.
