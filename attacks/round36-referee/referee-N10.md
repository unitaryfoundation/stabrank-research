# Referee N10 (round 36)

Cards: S2780-S2785 (proof file `attacks/round31-argon/25-local-sl-punctured-kraft-slicing.md`), S3220-S3223 (own pointers).

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2780 | Minor | yes for $B=\bigcup_lB_l\ne\emptyset$; literal "any subset": no | Clauses 1, 2 and the existence criterion check. In clause 3 the final $\le$ needs $B\subseteq\bigcup_lB_l$ and the strict $<$ needs $B\ne\emptyset$. |
| S2781 | Correct | yes | Every clause re-derived: the atom degree count, invariance under the unit $\overline{\tau_{l_1}}$, and the two-cell atom argument. The $x_0$ in $\tilde r_\lambda$ is any point of $F$. |
| S2782 | Minor | yes | Two omitted steps repaired: the threshold set is upward closed ($D_k(d+1)\le2D_k(d)$), and the exponent descends to subflats. Table values checked by hand. |
| S2783 | Wrong | no | Clause 1 fails when $Z:=\dim A_T-r_{\mathrm{low}}-k\log_2\dim A_T-2<0$: a $k=1$ decomposition has $\rho=2$, $Z^2=(\log_2n)^2$. Clause 2(a) is also unproved at $m\ge131$. |
| S2784 | Wrong | no | Clause 3, branch "on $H$ at $e_{\mathrm{sh}}=0$": at $e=(2,2,1)$ a shallow piece absorbs the lock-violating points; an $n=10$, $k=2$ example gives $0\ge3$. Everything else holds. |
| S2785 | Overclaimed | no | Clause 3: the script never asserts the gap-2 lock $\zeta_{12}=+1$, and at gap 1 only uniqueness. Clause 4 checked by hand. Script read, not run. |
| S3220 | Overclaimed | unknown | Clause 2 and the $a_N,T_*,D_k$ bounds hold. $\tilde D_k$ is defined nowhere and unproved; as a layer capacity it is false. |
| S3221 | Minor | yes | Hypothesis is the "namely" clause, implied by S4063; no proved step gets it from S2149. Proof works from S3220(2) alone; the cited S2346 is deprecated and unnecessary. Rests on S2880(3), batch N14. |
| S3222 | Wrong | no | Clause 4 drops the size hypotheses of S2862: an example with three deep pieces has $c=0<r_{12}=1$ and $\mathrm{Ov}_4(H_{\mathrm{deep}})=\emptyset$. Other six clauses hold on one reading of $\Delta_3$. |
| S3223 | Wrong | no | Clauses 2 and 3 drop the $|L|2^{T_*}$ term: with all other pieces points, $H=T$ and the forced $l'$ does not exist. Clause 1 holds. |

## 2. Clauses that stand

- **S2783.** Stands: the recursion, closed form and sums $0,2,8,17,29$; clause 2(b) for all $\mu_0$; clause 2(a) for $\mu_0\le130$; in clause 1 the inequality $12\sqrt{\rho\log_2(2\rho)}\ge d'-k\log_2d'-2$, and the sealed bound when $Z\ge0$.
- **S2784.** Stands: clauses 1 and 2; clause 3 for $e_3\ge e_{\mathrm{sh}}+2$ (even without the $-D_k$ term), for $e_{\mathrm{sh}}=0$, $e_3=1$, gap $\ge2$, and for gap 1 with $\mathrm{Ov}_4(H)$ in place of $\mathrm{Ov}_4(H_{\mathrm{deep}})$.
- **S2785.** Stands: clauses 1, 2, 4, the linear locks of clause 3, and $\zeta_{12}=-1$ at gap $\ge3$. Clause 2 is vacuous at $m=3,4$, since $d=6$.
- **S3220.** Stands: all of clause 1 except the $\tilde D_k$ sentence, and clause 2, given S2880(3) and $c_l\in\mathbb Q(i)$.
- **S3222.** Stands: clauses 1, 2, 3, 5, 6, 7, reading $\Delta_3$ as the discrepancy of the $e_{\mathrm{cut}}=2$ exchange (at $e_{\mathrm{sh}}=0$ a cell $(3,3,2)$ stays in $\Delta_3$, so "$e_3\ge3$" fails). Clause 5 needs $A_{123}\cap\Lambda_k\ne\emptyset$. Clause 4 holds under the hypotheses of S2862.
- **S3223.** Stands: clause 1; in clause 2 the facts $E\subseteq A_T$, $\dim E\ge s-1-k$, $E\cap\Lambda_k=\{x_0\}$; in clause 3 the restriction to $\mathcal Q_T$, full-support promotion and shell reconstruction.

## 3. `uses` corrections

- **S2780.** Listed, never invoked: S0100, S2100, S2480 (comparison only).
- **S2781.** Listed, never invoked: S2241, S2421.
- **S2782.** Listed, not invoked directly: S2142, S2421; S2545 is redundant with S2303. S2483 is named in the Statement; S3805, S3806 carry it.
- **S2783.** Clause 2(a) uses S2240(1) and S2242 through the route of S2422: S2240 is not listed. Listed, never invoked: S2780.
- **S2784.** S2344 (refuted) is named in the Statement; S2401(1) carries it. S2484 is replaced by S3800. Listed, never invoked: S2242, S2780, S2781.
- **S2785.** None.
- **S3220.** S2346 (deprecated) is named in the Statement, not needed. Listed, never invoked: S0065, S0623. S2140, S2820 serve only the $\tilde D_k$ sentence.
- **S3221.** The proof invokes S2346 (deprecated, not listed): replace by S3220(2). Listed, never invoked: S0065, S2422. S0047, S0052, S2342, S2343, S2880 enter only through S3220.
- **S3222.** Listed, never invoked: S2687. S2843 lies in the cited range $S2840$–$S2844$ but is not needed.
- **S3223.** The Statement and proof invoke S2884 (refuted, not listed). S4042 covers only the restriction; the forcing step needs S2882 and clause 2 of S2884, whose successor is S3888. Not named in the proof: S2560, S2562, S2568.

## 4. Notes

**S2780.** Literal failure, not used by any proof in this batch: $d=2$, $d_0=1$, $x_0=0$, $m=1$, $B_1=\{e_1\}$, $c_1=2$, $B=\{e_1,e_2\}$ gives $2^{d_0}|B|/2^d=1>\frac12=2^{d_0}\sum_l2^{-c_l}$; and $B=\emptyset$ gives $0<0$. Repair: state the last two steps for $B=\bigcup_lB_l\ne\emptyset$. The first-moment identity, the $\Pr\le\mathbb E$ step and "$|B|<(2^d-1)/(2^{d_0}-1)$ gives $U$" hold for every $B$, and S2782 uses only those. Literal reading is a coordinator call: Wrong would be defensible, I judged it a scope slip.

**S2781.** Checked $a-b=(a\oplus b)-2b(a\oplus b)$, so $\tilde q_l$ has degree $\le2$. An atom is the product of $\tilde r_\lambda$ affine forms and $\rho-1$ quadratic factors. Clause 3: if $g(y_0)=0\ne g(x_0)$ then both coefficients are non-zero, $\rho=2$, and S2341(1) applies to the pieces restricted to $F$.

**S2782.** Check of clause 1: if $2^{d-b}>D_k(d)$ then $2^{d+1-b}>2D_k(d)\ge D_k(d+1)$, so the proof's contradiction holds for all $d_0\ge d_{\mathrm{SL-RM}}$. For $W\subseteq A_T$ pick a basis $I_W\subseteq I_{A_T}$ with reference in $I_W$; the difference space only shrinks, so $2(\rho(W)-1)+\tilde r(W)\le2(\rho_T-1)+\tilde r_\lambda(T)$. Clause 3 sum: each term is at most $2^{-\lceil b^*\rceil-2}/(2X+1)$ over $X$ terms, stronger than needed. Thresholds $(3,6),(7,9),(13,14)$; $(4,8),(10,11),(16,17)$; $(6,12),(14,16),(21,23)$ all recomputed by hand.

**S2783.** Counterexample to clause 1: $k=1$, $n\ge4$, $T_*=1$, $x_0=e_1$. Let $Q_i=\{x_1+x_2=1,\ x_3=\dots=x_{i-1}=0,\ x_i=1\}$ and $P_n=\{x_3=\dots=x_{n-1}=0,\ x_n=1\}$. Then
$\mathbf 1_{\Lambda_1}=\frac12\cdot1-\frac12(-1)^{x_1+x_2}+\sum_{i=3}^{n-1}(\mathbf 1_{e_i}-\mathbf 1_{Q_i})+(-1)^{x_1+x_2}\mathbf 1_{P_n}-\mathbf 1_{e_1+e_2+e_n}$; I verified all 16 points at $n=4$, and the general $n$ case is the same split $\mathbb F_2^n=F\sqcup\bigsqcup_iP_i$. Take $T$ the two full-space pieces, $S_{\mathrm{low}}=\{Q_3,\dots,Q_{n-1},P_n\}$, $S_{\mathrm{high}}=\emptyset$, hyperplanes $\{x_i=0\}$, so $F=\mathrm{span}(e_1,e_2)$, $d'=2=2k$, and $F$ misses all pieces of dimension $\le1$. Density $0$ meets the hypothesis, $\rho_T(F)=2$, $Z=-\log_2n$. Sealed bound: $2\ge(\log_2n)^2/(288\log_2n+C)$, false for large $n$ at every fixed $C$. For $Z\ge0$: $\rho<Z^2/(288\log_2\dim A_T)$ gives $\log_2(2\rho)<2\log_2\dim A_T$, contradicting $\rho\log_2(2\rho)\ge Z^2/144$. Clause 2(a): $P^{\mathrm{bad}}$ has only the degree bound $3(m-1)$; Sinha-Lovitz bounds $\mathrm{supp}\,g$, not the non-integrality set, and $12\sqrt{m\log_2(2m)}<3(m-1)$ from $m=131$. At $m=2$, $e_1=e_2=e_{\mathrm{sh}}+2$, S2242(2) does not apply, but the integral set is a hyperplane, the whole flat or empty.

**S2784.** Counterexample to clause 3: $n=10$, $k=2$, $T_*=2$, $A=\{x_1=x_2=x_3=1\}$ of dimension 7, so $A\cap\Lambda_2=\emptyset$; $\ell=x_{10}$. Pieces on $A$: $\varpi^{-2}\cdot1$, $\varpi^{-2}\cdot i$, $\varpi^{-1}\cdot(-(-i)^\ell)$; one piece $-\mathbf 1_{A\cap\{\ell=1\}}$; 45 point pieces on $\Lambda_2$. On $A$ the three sum to $\varpi^{-1}(1-(-i)^\ell)=\mathbf 1_{\ell=1}$, cancelled by the shallow piece, so the decomposition is exact. $H_{\mathrm{deep}}$ is the three pieces, $e=(2,2,1)$, $U\cap A=\emptyset$, $\mathrm{Ov}_4(H_{\mathrm{deep}})=\emptyset$. Invariant on $F=A$: $(1,\ell)$, non-constant. Sealed: $0\ge2^5-D_2(7)=3$, false. The lock holds only off $\Lambda_k$ on $C_T^H$; a point in a shallow piece lies in $C_T^{\mathrm{deep}}$ with $t_{\mathrm{deep}}$ a unit. Clause 2: all congruences re-derived from $i\equiv1+\varpi$ mod $\varpi^2$, $1-i=\varpi-\varpi^2$, $2\varpi\equiv0$ mod $\varpi^3$.

**S2785.** In `test_deep_3cell_top_pair_phase_locking`: `diff == 1` asserts one matching $\zeta_{12}$ per $\zeta_{13}$, never which one; `diff == 2` asserts only $\zeta_{12}\in\{\pm1\}$; $r_i$ runs over 5 values, so "exhaustive" is loose (harmless mod $\varpi^3$). No log is in the repository. All identities hold by the hand derivation under S2784.

**S3220.** $\binom nk\le n^k$ gives $a_N\le k\lceil\log_2n\rceil$. Clause 2 is S2880(3) at $e_{\mathrm{sh}}=0$ after S2342(1); $T_*\ge k$ holds, and zero-coefficient pieces are harmless by subadditivity of $h$. $\tilde D_k$ appears in neither S2140 nor S2820, whose bound is $D_{k-r_1}$, and the proof is silent on it. As a capacity it fails: $\{x\in\mathbb F_2^{T+1}:|x|\text{ odd}\}$ is a $T$-flat in the parity hyperplane, is the hull of its weight-3 points for $T\ge3$, and holds $\binom{T+1}3$ of them, more than $D_1(T)=T+1$ for $T\ge4$.

**S3221.** Modified decomposition exact over $\mathbb Q(i)$ (S4063), $M'\le\chi+Cn^2$, and S3220(2) on it gives $|L'|\ge\delta\binom nk/D_k(T_*)$; so $\chi\ge|L'|-Cn^2$. $D_k(T_*)=O_k((\log n)^k)$ gives $\Omega_{k,\delta}((n/\log n)^k)\ge n^{2+\epsilon}$ for any $\epsilon<1$ at large $n$, which is S0622 at that $k$, and S0623 gives S0023. S4063 asks for one decomposition; the proof needs no more. `assumes: [S4063]`, `concludes: [S0622, S0023]` are right. The title and the phrase "strengthened $\mu_0=2$ case of S2149" mislead: no proved step derives the hypothesis from S2149 as sealed, and no such implication is claimed once S4063 is the assumption.

**S3222.** Counterexample to clause 4: $k=3$, $n=100$, $N=\binom{100}3$, $a_N=18$, $T_*=25$, $A=\{x_1=x_2=x_3=1,\ x_{30}=\dots=x_{100}=0\}$ of dimension 26, $x_0=e_1+e_2+e_3$, so $A\cap\Lambda_3=\{x_0\}$. Pieces on $A$: $c_1=c_2=\varpi^{-6}$, $c_3=\varpi^{-5}(1-\varpi^5)$; $\tau_1=1$, $\tau_2=i(-1)^{x_4x_5}$, $\tau_3=-1$. At $x_0$ they sum to $\varpi^{-5}-\varpi^{-5}+1=1$. Every other point of $A$ and of $\Lambda_3$ gets a point piece with the coefficient that makes the sum exact. $H_{\mathrm{deep}}$ is the three pieces, $e=(6,6,5)$. No edges in either exchange graph, so all $\tilde c_l=0$ and $x_0\in\Delta_3$ on both readings, in the unique cell $T$. $\omega_{12}=i(-1)^{x_4x_5}$: $\ell_{12}\equiv1$, $r_{12}=1$, $c=0$. Alternative 1 fails ($0\not\ge1$); alternative 2 fails since $\mathrm{Ov}_4(H_{\mathrm{deep}})=\emptyset$. Here S2861(2) holds through $U$, which is why S2862 needs $d_{123}\ge T_*+\lceil\log_2(16|L|)\rceil$ and $2^{d_{123}}\ge16D_k(d_{123})$. Clause 6 re-derived: degree $\le6$ on $F_*$ gives $d^{(k)}\le d_4^{\mathrm{hull}}+k+7+\lceil\log_2M\rceil$.

**S3223.** Clause 1: put $X=d^{(k)}-k-3m+2$; supp has at least $2^X$ points, $|L|2^{T_*}\le2^{X-2}$, so one piece covers at least $\frac34\cdot2^X/M$. Clause 2 fails: $k=2$, $n=6$, $T_*=2$, $m=1$, $x_0=e_1+e_2$, $C=\{3,4,5,6\}$, $A=x_0+\mathrm{Even}(C)$, $\mathbf 1_{\Lambda_2}=\mathbf 1_A-\sum_{y\in A\setminus x_0}\mathbf 1_y+\sum_{y\in\Lambda_2\setminus x_0}\mathbf 1_y$. Here $C=C_v(A)$, $s=4=k+2$, $\dim A=3>T_*$, $H=T$, so no $l'$. Clause 3 fails: $k=3$, $n=4$, $T_*=3$, $\mathbf 1_{\Lambda_3}=\mathbf 1_{\mathbb F_2^4}-\sum_{|y|\ne3}\mathbf 1_y$, $T$ the full piece, $\mathcal Q_T=\mathbb F_2^4$, $g=1\not\equiv0$, $H\setminus\mathrm{cl}_{\mathrm{fc}}(T)=\emptyset$. Both scale to any $T_*<n$. S2762 and S2882(2) keep the $|L|2^{T_*}$ term. Independently, clause 3's $s_0$ bound does not follow from a codimension bound: the parity hyperplane of $\mathcal Q_T$ has codimension 1 and $C_0=\emptyset$.

**Method.** S3220-S3223 were judged from each card's inline Proof and the cited cards, with verdicts written before file 47 was opened. Afterwards I read only its lines 314-376 (Theorems 4.1-4.3) plus the tail, to find them. They add no hypothesis, do not define $\tilde D_k$, and state the same clauses with the same proofs; no verdict changed. S2785's script was read, not run. Bash was denied mid-batch, including the bare `grep`; the rest of the work used Read only.

## 5. Flags outside the batch

- S2880(3), S2643(3): $T_*=a_N-1+\lceil\frac k2(e+3)\rceil$ can lie up to 1 below the threshold $\log_2N+\frac k2(e+3)$ of sealed S0052. S3220(2) and S3221 rest on this; check in N14.
- S2884 clause 2 is used by S3223(3) after refutation of S2884; S3888 is named as successor.
- Route 25 table: "crossover" at $m=116$ is wrong, the true crossover is $m=131$. Not sealed in any batch card.
- S3225 uses S3222 and S3220; cards using S3220 include S3746. Any use of $\tilde D_k$, of S3222(4), or of S3223(2)-(3) needs re-pointing.
- S2346 sealed $D_k(T)$ (order $T^{\lfloor k/2\rfloor}$) has the same capacity problem as $\tilde D_k$; deprecated, but S4062 should be checked for it.
- Reduction cards assuming S2149-type hypotheses should be checked for the same in-layer versus off-layer gap S4063 records.
