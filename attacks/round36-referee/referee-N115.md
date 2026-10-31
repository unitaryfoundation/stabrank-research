# Referee N115

Round 36, batch N115: S4240, S4241, S4242, S4243, S4244. Date 2026-10-31. Verdicts written before any card History was read. Bash blocked: no script was run; every script a clause rests on was read line by line. Hand checks below can be repeated on paper.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4240 | Correct | yes | Route 22 Theorem 2.1 and Corollary 2.2 re-derived; $e_\mu\le e_*(\mu)$ from S2100(ii), S0420, bordering; clean case from S0425; $\chi_R$ via S0101. |
| S4241 | Correct | yes | Dual reduction, Lemma 1.6, $\beta$ argument and scripts sound; Consequence re-derived at each $\mu_B$. Computation outputs quoted, not re-run. |
| S4242 | Correct | yes | All bullets re-derived, including the partition (span drops mod constants), chains for every $L$ (ranks of exact regions), S0424 on cosets. |
| S4243 | Minor | yes | Clause 1 re-derived, witness and $\lvert\det C\rvert=16$ checked by hand. Clause 2 needs one line from rational $c$ to the $K$-span. $M=8$ output quoted, not re-run. |
| S4244 | Correct | yes | Clause 1 is value arithmetic on S2100(ii). Clause 2: every identity of the $n=6$ example recomputed; hypotheses met; $\epsilon_T(V)\ge8$. |

## 2. Clauses that stand

No card here is below Minor, so every clause of all five stands.

## 3. `uses` corrections

- **S4240:** S0741 listed, never invoked (only the route's $e^{(K)}$ form uses it, which is not sealed). S0821 dispensable: S0101 alone gives the last display.
- **S4241:** S0420 listed, not invoked by the Proof: the Consequence takes its values from S2100(ii), and $a_{\max}\le e_B$ is immediate.
- **S4242:** none.
- **S4243:** S2103 not invoked in the proof; it only names $V^{\rm aff\text{-}cell}$, while S2163 defines $V^{\rm acell}$, the same space. S0100 and S0710 (definitions of $a_{\max}$, $r$) are used in the sealed text but reached only transitively: add.
- **S4244:** none.

## 4. Notes

**S4240.**
- Theorem 2.1 rechecked at $\mu=0$ and $\mu\ge1$: flat $T\in\mathcal I_{\le\mu}$ has $\lvert T(x)\rvert=\lvert T\rvert\le\mu$ on $A_T$, so $A_T\cap H_\mu=\emptyset$; flat cells are disjoint; off $H_\mu$ all subsets of $T(x)$ lie in $\mathcal I_{\le\mu}$, so Moebius gives $g_{\le\mu}=\varpi^et_0$; $h\in L_\Delta$.
- Bound: $\epsilon_T(V)$ and $a_{\max}(V_T)$ are at most $s(\rho_T)$, taking $\rho_T$ independent columns, with $M=1$ trivial. Monotonicity: with $c,r$ the first column and row of $N'$, the bordered matrix reduces to $N'\oplus(-2r_1)$.
- "For instance $H_4=\emptyset$": a realised non-flat $\lvert T\rvert=4$ needs a point of multiplicity $5$. Clean case: $s(3)\le3$ and S0425.
- $s$ is defined in route 22 Lemma 1.4, the card's own pointer, not in sealed S2100.
- Attempts to break it: $\mu=0$, $\mu>M$, $W=\emptyset$, dependent families. All fine.
- Description's example recomputed: the identity holds at all four points, $v(c_2)=-5$.

**S4241.**
- $P$ and $\epsilon(P)$ are not defined in the sealed text; route 25 Section 1.3 defines them: $P=u(A)$, $\epsilon(P)=v(d_5(N_P))$.
- Reduction: re-normalising at a deepest piece multiplies by a Clifford phase, keeps $P\bmod2$ linear and $L_S$; depth $e>7$ scales to $7$. Every step of Lemma 1.3, Lemma 1.6, Theorem 1.5 and the $\beta$ argument rechecked; the four $S_4$ reductions, `div_varpi_e`, the $W$ scan, `is_stab_on_W` for $n_s\le8$ and `smith_exponents` are sound.
- `is_stab_on_W` at $n_s=16$ is not reached: $S=\{l\ge2:z_l\text{ odd}\}$ has odd size and $S\perp W$ (reduce mod $\varpi^2$), so $\dim W\le3$.
- $e=5$: $P_a\subseteq Q_a$ gives at least 4 singletons; $\{\beta=0\}$ is a coset of size $\ge4$; size-2 fibres must lie in the four triples. The branch $\beta=0$ is carried by `r30_28_check_M5_30.py`, over every rank-5 choice of one point per fibre.
- Consequence: $\mu_B=1,2,3,4$ from $s(1..4)$; $\mu_B=5$: non-flat $\lvert T\rvert\le4$ gives $\le5$, flat rank 5 gives $\le6$, flat rank $\le4$ gives $\le5$. Last clause is S2101(iii).

**S4242.**
- Partition: let $D(F)$ be the dimension of the restricted span modulo constants. Splitting by a nonconstant affine $f$ in the span kills $f$, so $D$ drops by at least 1, and $D(A_{T,a})\le\lvert T\rvert$. Starting with a basis of $\mathcal L_{T,a}$ gives the refinement.
- Chains, for every $L\ge1$: exact regions are $N_0$, $F^0_a$, $N^k_a$, $H^k_a$ ($1\le k<L$), with all phases constant, rank 1; and the flat cells $T^L_a\times L$ with $T=\{B^{L-1}_a,u'^L_a\}$. $t_0$ passes the S2100 inversion. On top, $q^L_a$ lies in $\mathcal L_{T,a}$, so $\pm\mathbf 1_{H^L_a}$, $\pm\mathbf 1_{N^L_a}$ are in $B^{\rm pcell}$. $L_{B^{\rm cell}}\subseteq L_{B^{\rm acell}}\subseteq L_{B^{\rm pcell}}$.
- Clause 2: duplicate rays on $F$ only change $L_B$ by signs; S0424 applies with $\Phi$ a basis of the linear parts and $M=\rho_F$. "Flat phase-cell" is defined in route 25 Section 2.1; the clause never uses flatness, so it holds on every nonempty $A_{T,a}$.

**S4243.**
- Clause 1: $N\sim\mathrm{diag}(1,-2C)$, so $d_8=2d_7(C)$. $\lvert\det C\rvert=32$ gives $\lvert\det N\rvert=8^4$, Hadamard, $8N^{-1}$ integral. Otherwise $v_2(\det C)\le4$. Witness: all seven $z$-sums are 16; elimination gives $\lvert\det C\rvert=16$; $z$ has an odd entry, so $v_2(d_8)\ge5$.
- Clause 2, script: scaling makes one odd $z_l$ ($l\ge2$) equal to 1, and permutation sorts the rest, so the enumeration over $(1,\text{sorted})$ is complete; $k\ge6$ is excluded by clause 1. If $c$ has depth $2k$, $k\in\{4,5\}$, then $Q=P_z\supseteq P$ is rank 8 with $\epsilon(Q)\ge8$, so it is in the deep list.
- Repair: the dichotomy "depth $\ge8$ or $\le6$" is for rational $c$. Since $N$ is real, $\{c\in K^M:Nc\in R^P\}=R\otimes\{c\in\mathbb Q^M:Nc\in\mathbb Z_{(2)}^P\}$ and $L_{\rm char}$ is an $R$-module, so the bound passes to the $K$-span, which clause 3 needs.
- `Y_mat` has rank 8 always: $\alpha=0$ and $\alpha=e_j$ are columns of $N_P$, so they pass the span test. N32's flag 2 is void. Top exponent of `snf_2_exponents` is then $\epsilon_{\rm char}$.
- Consistency: at the clause 1 witness, $\epsilon_{\rm char}=4$ is what $\mathrm{rank}_{\mathbb F_2}C=6$ predicts when $\lvert P_z\rvert=8$.
- Clause 2, $M\le7$: $M=2$ needs S0420 or S0425's $2\log_2$ form, not just $\le4$. Clause 3, $\mu=8$: $\lvert T\rvert=8$ forces $\Omega_T=A_T$, hence $\Omega_{T,a}=A_{T,a}$, so non-flat has $\lvert T\rvert\le7$ in both bullets.

**S4244.**
- Clause 1: $s=0,2,\le3,5$ against $2,4,4,6$ at $\mu=2,\dots,5$; real $4,6$ against $6,6$ at $\mu=6,7$.
- Clause 2: $z\cdot x=8$ at all six points; $\frac1{16}(2+\sum_lz_l(1-2x_l))=1-\frac{z\cdot x}8$. $d+e+f-2c-3a-3b=-8e_6$ recomputed. $a,b$ give $e_4,e_5$; $c-e_6$ and $d,e,f$ minus $e_4+e_5$ give $e_1+e_2+e_3$ and the three pairs, hence $e_1,e_2,e_3$.
- Basis: on $\Omega$ only $s_0,\dots,s_6$ are active, and $N_T$ is invertible. $7+57=64$. $\lvert T(x)\rvert=7$ on $\Omega$, $8$ off it. Uniqueness forces coefficient $\frac1{16}$, valuation $-8$.

## 5. Flags outside the batch

- N32's flag 2 on `scripts/r30_28_real_M8.py` is void: the character set always contains the columns of $N_P$, so S3882 at $\rho=8$ does not rest on $\lvert P_z\rvert=8$.
- No output log exists for `r30_25_mu4_M5.py`, `r30_25_univ_M5.py`, `r30_25_inspect_e5_and_M7.py`, `r30_28_check_M5_30.py`, `r30_28_real_M8.py`, and they have now been read but not run by several referees. S4241 has 126 cards downstream and S4243 has 34; one logged run would close this.
- Route 28's "2,430 subsets with even column sums" does not match `r30_28_check_M5_30.py`, which filters on rank 5 and $0\in P$ only. Harmless: the script's set is the larger one.
- S2100's sealed text uses $s$, $s_{\mathbb R}$ without defining them, and users rely on monotonicity it does not state.
- `is_stab_on_W` in `r30_25_univ_M5.py` is unsound at $n_s=16$. Safe here because $\dim W\le3$ at $e\ge2$; check any reuse.
