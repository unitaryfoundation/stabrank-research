# Referee N90 (round 36)

Cards: S0400, S0401, S0403, S0405. Proof pointer for all four: `attacks/round26-towers/03-invariant-subwebs.md`. Verdicts were written before reading any card's History or any other referee file.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0400 | Wrong | no | Only the last clause fails. For $t=\mathbf 1_{\{x_1x_2=0\}}\otimes\delta_0$, $P=Z_3$, $W=\{1\}$ in the depth-2 pair, the S0203 bound reads $0\le2$, not $e^{\min}(t)\le e^{\min}(t)$. All eigenvector clauses stand. |
| S0401 | Correct | yes | Prop 1.1 applied to $Z^b$ for each hyperplane containing $F$, with $b\ne0$; a flat is the intersection of those hyperplanes. Uses only the clause of S0400 that stands. |
| S0403 | Minor | yes | Lemma 2.2 does not carry over verbatim at $4\mid n$, where $\lvert S\rvert=2^{n-2}=\lvert O\rvert/2$. $\mathrm{aff}(S)=O$ repairs both steps. The $n=7$ flat bound is rechecked by hand. |
| S0405 | Correct | yes | Additivity gives the leaves; Prop 1.1 on the nodes and children gives commutation and independence; $\min_xv$ drops by at most 2 per non-$Z$ step. Every clause checked. |

## 2. Clauses that stand

**S0400.** Every clause except the last holds for all $t\ne0$ and Hermitian $P\ne\pm I$ with $Pt=\epsilon t$: every piece of every rank-attaining decomposition has $Ps_l=\epsilon s_l$, and every sub-web has $PV_W=V_W$, $\Pi_{\epsilon P}w_W=w_W$, $\Pi_{-\epsilon P}w_W=0$.

The last clause stands for $W=[M]$, with the conventions $e_\emptyset=0$ and $e^{\min}(0)=0$. For proper $W$ the correct reading is $e^{\min}(t)\le\max(e_{[M]\setminus W},e^{\min}(w_W))$, which S0141 already gives with no projection content.

## 3. `uses` corrections

- **S0400:** add S0100 (the sealed text uses $e^{\min}$). S0203 is needed only for the failing clause and its $W=[M]$ form.
- **S0401:** none. It invokes only the eigenvector clause of S0400.
- **S0403:** add S0120 (the sealed text says "rigid"). Nothing listed is unused.
- **S0405:** S0141 is listed but never invoked. S0203 is cited only for the $P_{k+1}$-invariance of the split span, which S0400's eigenvector clause gives directly on the children, so it can go too. Nothing is missing. S0201 is named in the Description, but the valuation step is proved directly.

## 4. Notes

**S0400.**
- Prop 1.1 checked. $S_l$ is maximal, so $P\notin\pm S_l$ gives $Q\in S_l$ anticommuting with $P$. Then $\Pi_{\epsilon P}\Pi_{-Q}t=\frac12t$ gives $\chi(t)\le\chi(\Pi_{-Q}t)\le M-1$. The sign step is fine. This agrees with S0316.
- Last clause. For $(W,P)$ S0203 gives $e^{\min}(t)\le\max(e_{[M]\setminus W},e^{\min}(\Pi_{+P}w_W),e^{\min}(\Pi_{-P}w_W))$, here $\max(e_{[M]\setminus W},e^{\min}(w_W))$. That is $e^{\min}(t)$ only at $W=[M]$. Route §0 has the right form; the last sentence of Cor 1.2 drops it, and its proof does not address it.
- Counterexample, $n=3$: $t=\mathbf 1_{\{x_1x_2=0\}}\otimes\delta_0$, $P=Z_3$, $\epsilon=1$. The support has 3 points, so $\chi(t)\ge2$. Also $t=\mathbf 1_{\{x_1=0,x_3=0\}}+\delta_{100}$ has depth 0, so $\chi(t)=2$ and $e^{\min}(t)=0$.
- The pair $t=\frac12s_1+\frac12s_2$, with $s_1=\mathbf 1_{\{x_3=0\}}$ and $s_2=(-1)^{x_1x_2}\mathbf 1_{\{x_3=0\}}$, is rank-attaining of depth 2: on $x_3=0$ the sum is $\frac12(1+(-1)^{x_1x_2})$. For $W=\{1\}$, $e_{\{2\}}=2$ and $e^{\min}(\frac12s_1)=2$, so the bound reads $0\le2$.
- Attack on it. All hypotheses hold, and the sealed text quantifies over every sub-web. The only escape is to read the clause at $W=[M]$, which is the repair. The failure is one phrase in a commentary clause, not an error in the eigenvector result; S0401 and S0405 do not touch it. Replace it by the $W=[M]$ form plus the proper-$W$ form in section 2.

**S0401.** $b\ne0$ gives $Z^b\ne\pm I$. $f\ne0$ gives $F\ne\emptyset$. $Z^bs_l=(-1)^cs_l$ is exactly $A_l\subseteq\{b\cdot x=c\}$. The case $F=\mathbb F_2^n$ is empty. "In particular" is the case $F=\mathrm{aff}(\mathrm{supp}\,f)$.

**S0403.**
- Type (N) checked: $2^{m(S)}\ge|A_1|/2>|S|/4$. It is excluded at $n=7$ by $m(S)\le2$, at $n=8$ by Lemma 3.1 alone ($m\le4$, $64\not<64$), at $n=9$ by $136\ge64$, and at $n\ge10$ by the size formula, which I re-derived.
- $m(S)\le2$ at $n=7$ by hand, so Part E is not needed. An 8-point flat in weights $\{1,5\}$ has at most 2 points of weight 1, since three would sum to weight 3. So at least 6 complements are edges of $K_7$, and any three must sum to weight 2 or 6. Not all are disjoint, as $K_7$ has no matching of size 6. Two adjacent edges $ab,bc$ force every other edge to contain exactly one of $a,c$; a second adjacent pair then confines the edges to a 4-cycle. So at most 4 edges: contradiction. The log agrees ($n=7$: dim 2).
- The slip. Lemma 2.2's proof uses "$|S|$ not a power of 2" for $\chi=2$ and "$|S|\ne2^{n-1}$" to exclude $R$ odd on $S$. At $4\mid n$, $|S|=2^{n-2}$ is half of $O$. Repair: $S\supseteq\{e_i\}$, so $\mathrm{aff}(S)=O\ne S$; hence $S$ is not a flat and not a hyperplane of $O$.
- The rest is correct. $A\supseteq O$. $\mathbf 1_S=e_1+e_3$ has degree 3, so $A=O$. The ratio is $\pm\rho_0(-1)^{e_2}$. $2\beta_1\tau_1=1$ on $S$ gives $v(\beta_j)=-2$.
- Rigidity by S4181(iii): the level sets $S$ and $\{|x|\equiv3\ (4)\}$ both have affine hull $O$, so neither is a flat. Read "Pauli" as Hermitian, as in S0133; then S0133 with $W=B$ gives the last clause, and I checked it directly from S0122.

**S0405.**
- Clause 1: leaf count $\chi(f)$ by induction on additivity.
- Clause 2: Prop 1.1 for $g_k$ puts all pieces in $E_k$. Prop 1.1 on the two children gives a rank-attaining decomposition of $g_k$ with $P_{k+1}$-invariant span $V\ne0$. Anticommutation would give $P_{k+1}V\subseteq V\cap E_{-\sigma_j}(P_j)=0$. A product of earlier $P_j$ acts as $\pm1$ on $E_k$, killing a child. Nonzero children exclude $\pm I$ and give the drop in $\chi$.
- Clause 3: $\Pi_{\pm P}g=\frac12(g\pm Pg)$ with $v(\frac12)=-2$. $Z$-type steps are restrictions. Coefficients lie in $\mathbb Q(i)$, so the leaves are admissible for S0100.
- Description only, not sealed: "sieve target with $4\nmid n$ has no split tree" needs $n\ge7$ (route Ex 4.2(c)). At $n=2$ the target is rank 1.

## 5. Flags outside the batch

- S1961 and S1962 list S0400 in `uses`: check that they invoke only the eigenvector clause.
- S0203's bound needs the conventions $e_\emptyset=0$ and $e^{\min}(0)=0$. S0100 states neither, though both are the natural reading.
- Route `03-invariant-subwebs.md` Cor 1.2 repeats the S0400 phrasing, and its Prop 3.2 "verbatim" carries the $4\mid n$ slip. Cards outrank the route, so only the cards need the fix.
