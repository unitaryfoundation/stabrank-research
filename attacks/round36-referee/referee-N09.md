# Referee N09 (round 36): S2760-S2766

Proof file: `attacks/round31-argon/24-swap-pair-subcube-protrusion.md`.

## 1. Verdicts

All verdicts were written before opening any referee file or the History of any batch card. The History of two non-batch cards, S2362 and S2566, printed along with their statements. The script was read, not run (round rule).

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2760 | Minor | yes | All four clauses proved. Slips: clause 2's disjointness alternative lies outside the standing hypothesis $E\cap A'\ne\emptyset$; clause 4's containment needs $x_0\in A_T$, which the header does not state. |
| S2761 | Minor | yes | Every dimension and weight claim checks. One slip: $\Lambda_{k+2}\sqcup\dots\subseteq A_T\setminus\Lambda_k$ is false as a set inclusion; read $(\Lambda_{k+2}\sqcup\dots)\cap A_T$. |
| S2762 | Wrong | no | Clause 2, second bullet: a coset with $C\subseteq C_0(A_{12})$ meets a third flat that splits no non-zero class. Explicit $n=6$, $k=1$ decomposition: Split is empty, yet the sum must be $\ge 1/16$. |
| S2763 | Wrong | no | Clauses 1, 2 and the displayed bound of 3 hold. The tail $O_{k,\mu_0}((\log n)^k)$ needs $T_*,\log M=O(\log n)$, not sealed: $\mathbf 1_{\mathbb F_2^n}$ minus off-layer singletons gives $\binom n3$ at $k=3$. |
| S2764 | Minor | yes | Both clauses hold. Sealed text cites refuted S2362(1); S3781 gives the per-piece claim with $\varpi=1+i$. The proof's "unique" Pauli is false; a complement of the pure-$Z$ subgroup repairs it. |
| S2765 | Correct | yes | Coset partition, ratio monotonicity at $r=k$, the $m=1$ case and the $s\ge2k$ tail all check by hand. |
| S2766 | Minor | yes (counts not re-run) | Script exists and its assertions match the card. Slip: one random flat per cell, not "all". Counts sum to 1172 but rest on the log. |

## 2. Clauses that stand

**S2762.**
- Clause 1, all of it: the disjointness claims, $c_{E_0}\ge1$, and both Kraft inequalities. Read $\rho_{T,E_0}$, $r_\lambda(T,E_0)$ as the S2142 ranks computed on $E_0$ (resp. $E$); card and route never define them.
- Clause 2, first bullet, for $c_l\in\mathbb Q(i)$ and $\mu_4$-valued $\tau_l$.
- Clause 2, second bullet, when $E=x_0+\mathrm{Even}(C)$ with $C\subseteq C_v(A_{12})$, $v\ne0$. For any even-swap coset, the bound $\ge\frac14-|L|2^{T_*-d_E}$ stands with the sum over all $l_3\in H_{\mathrm{deep}}\setminus\{l_1,l_2\}$ meeting $E$, not only those in Split.
- Clause 3, all of it.

**S2763.**
- Clause 1 and clause 2, under the sealed superset hypothesis on $T$ (so "Unconditional" in clause 2 is a label only).
- Clause 3, the displayed inequality.
- The tail of clause 3 stands as $O_{k,\mu_0}((T_*+\log M+1)^k)$ when $D_t=d_{\mathrm{cut}}(|T|)$. That is $O_{k,\mu_0}((\log n)^k)$ exactly when $T_*,\log M=O(\log n)$.

## 3. `uses` corrections

| id | invoked, not listed | listed, never invoked |
|---|---|---|
| S2760 | none | S0001, S2140, S2568 |
| S2761 | S0041 (notation) | S0001, S1640, S2140, S2568; S2760 gives only the name $E_{\mathrm{pair}}$ |
| S2762 | none | S0001; S2421 (only the elementary Reed-Muller bound is used); S2566 (the $1/4$ density is direct, see Notes) |
| S2763 | none | S0001, S2240, S2420, S2760; S2421 and S2567 are named only; S2422 appears only in the hypothesis |
| S2764 | none | S0001, S0420, S2568. The sealed text cites refuted S2362(1); S3781 replaces it and is listed |
| S2765 | none | S0001, S1640, S2140 |
| S2766 | none | S2568 (nothing in the script tests it); S2763 only through the emptiness assertion |

## 4. Notes

**S2760.** Checked: $M'u=\sum_a\pi(u)_aw_a$, surjectivity of $\pi|_{\mathrm{Even}(C)}$ onto $\mathrm{Even}([r])$, rank-nullity, quotient $(r-1)-c$, and the sandwich from $r$ distinct points in an affine flat of size $2^c$. Clause 4 checks by dimension count.
Slip 1: under the standing hypothesis $E\cap A'\ne\emptyset$, the alternative "$x_0\notin A'$ and $E\cap A'=\emptyset$" of clause 2 is vacuous. The proof shows it with no such hypothesis, and S2762 uses it that way. Repair: state that sentence without the hypothesis.
Slip 2: the header allows any $x_0\in\mathbb F_2^n$, but $E_{\mathrm{pair}}(x_0)\subseteq A_T$ needs $x_0\in A_T$. The inequalities of clause 4 do not need it.

**S2761.** Checked: $\dim\mathrm{Even}(S)=\max(0,|S|-1)$, the sums using $\sum_{v\ne0}r_v=k-r_0$, additivity of weight on disjoint supports, and weight $\ge2$ of non-zero even vectors. Clause 3 is $\{x_0\}\cap A_{T'}=\emptyset$.
Slip: "$\Lambda_{k+2}\sqcup\Lambda_{k+4}\sqcup\dots\subseteq A_T\setminus\Lambda_k$" fails as an inclusion of sets. The proof gives $E_{\mathrm{pair}}^{(0)}(x_0)\setminus\{x_0\}\subseteq(\Lambda_{k+2}\sqcup\dots)\cap A_T$.

**S2762.** Counterexample to clause 2, second bullet. Take $n=6$, $k=1$, $T_*=0$, $e_{\mathrm{sh}}=0$, $\varpi=1+i$, $c=\varpi^{-5}$, and
$$\mathbf 1_{\Lambda_1}=\sum_{i=1}^6\mathbf 1_{\{e_i\}}+c\,\mathbf 1_{\mathbb F_2^6}+c\,(-1)^{x_1}\mathbf 1_{\mathbb F_2^6}-2c\,\mathbf 1_{\{x_1=0\}}.$$
Exact: the last three terms give $c+c-2c=0$ on $x_1=0$ and $c-c=0$ on $x_1=1$. $L$ is the six singletons, $H=H_{\mathrm{deep}}=\{l_1,l_2,l_3\}$ with valuations $-5,-5,-3$. Take $x_0=e_1+e_2+e_3$: it has $x_1=1$ and weight 3, so it lies in $C^{\mathrm{deep}}_{\{l_1,l_2\}}\setminus U$. Take $E=x_0+\mathrm{Even}([6])$, the odd-weight vectors, with $d_E=5$, and $\zeta_{12}=-1$. The ratio $(-1)^{x_1}$ is non-constant on $E$. Since $A_{12}=\mathbb F_2^6$ has $C_0=[6]$, Split is empty. But $l_3$ meets $E$ at $e_2$, and the empty sum $0$ is not $\ge\frac14-6\cdot2^{-5}=\frac1{16}$.
Is $E$ legal? S2760 calls $x_0+\mathrm{Even}(C)$ an even-swap coset for every $C$, and route section 1 names $C\subseteq C_0(A_T)$ explicitly. For a non-empty $\mathcal P_{\mathrm{nz}}$, add a coordinate: $n=7$, all three flats inside $\{x_7=0\}$, class $\{7\}$ unsplittable, right side $\frac1{32}$. Non-zero classes cannot fail: there $l_3$ misses $x_0$, so S2760 forces a split.
Rest of the card: the polynomial is a function of $\rho$ quadratics and $r_\lambda$ affine forms, as in S2142's Description, so the degree bound holds on $E_0$ too. The density $\ge1/4$ is direct: if the linear part is non-constant the level set has density $\le1/2$, otherwise it is a non-constant quadric, density $\le3/4$. Clause 3: the threshold gives error $\le2^{-3|T|-2}$, then average. S2240 assumes $T_*\ge k$ and S2762 only $T_*\ge0$, but the 1-cell argument never uses it.

**S2763.** Proof checked in its final paragraph only, since the earlier "Wait" passages are abandoned. $d_{\mathrm{cut}}(m)-d_{\mathrm{cut}}(m+1)=3m+\lceil\log_2M\rceil+1$, so Reed-Muller gives $\dim E_0\le d_{\mathrm{cut}}(|T|)-1$, matching the sealed $-1$. Repair: a flat $l'$ with $E_0\cap A_{l'}\subseteq U$ has no closure meeting $A_T\setminus U$, but those points are already counted in $U$; the rest are covered by closures of $T\cup\{l'\}$. The count $1+|L|2^{T_*}+|H\setminus T|2^{d}\le M2^{d}$ holds for $d=d_{\mathrm{cut}}(|T|+1)\ge T_*$.
Counterexample to the tail of clause 3. Fix $k=3$, $\mu_0=1$, $T_*=0$, $n\ge4$: $\mathbf 1_{\Lambda_3}=\mathbf 1_{\mathbb F_2^n}-\sum_{x\notin\Lambda_3}\mathbf 1_{\{x\}}$. Then $H=T=\{l_1\}$ is flat-closed and active on $\Lambda_3$, and no proper supersets exist, so the hypothesis is vacuous. $M>2^{n-1}$ gives $D_t=d_{\mathrm{cut}}(1)=\lceil\log_2M\rceil+4\ge n+3\ge\dim A_T$. So $|A_T\cap\Lambda_3|=\binom n3$, while the sealed chain claims $O_{\mu_0}((\log n)^3)$.
Also: with $D_t=d_{\mathrm{cut}}(|T|)$ the hypothesis $\dim A_T\le D_t$ alone gives $|A_T\cap\Lambda_k|\le D_k(D_t)$, so clause 3 adds no information to the trivial bound. Clauses 1 and 2 hold the real content.

**S2764.** Clause 1 checked by hand on fibres. For $g=X_iX_j$, S3781 gives: case $a\notin U$, $\gamma=1$ and fibre dimension $\le\min(d,n-2)$; case $a\in U$, $\tilde A\subseteq A$ and the fibre drops a dimension because $a$ restricts to $(1,1)$. The clause reads correctly with $\varpi=1+i$, which the card does not define; under refuted S2362's $\varpi=1-\zeta_8$ it would fail.
Clause 2: $K_C$ exists as a complement of the pure-$Z$ subgroup in the preimage of $\mathrm{Even}(C)$, an elementary abelian group. The route's "unique signed Pauli" is false for $\dim A_{l_1}<n$. Then $[K_C:K_C\cap H_{\mathcal C}]\le2^\ell$ and the $X$-projection is injective on $K_C$. A code of dimension $m$ has a word of weight $\ge m$. Contraction and surviving-piece claims match S3782.

**S2765.** Checked $\binom s{r+2m}/\binom sr=\binom{s-r}{2m}/\binom{r+2m}{2m}$, decreasing in $r$; the range $m\le\lfloor(s-k)/2\rfloor$ keeps $r+2m\le s$; the tail needs $\binom s{r}\le\binom sk$ for $r\le k\le s/2$, which is why $s\ge2k$ is there. S2568(2) is a count that uses no decomposition, so the general flat is fine.

**S2766.** Read all of `scripts/r31_24_swap_protrusion_check.py`; no overflow or indexing bug found. Each assertion follows from S2760, S2761 or an elementary identity, so "zero failures" is what the mathematics predicts. Limits: 386+390+396=1172 agrees, but the counts are seed-dependent and were not re-run. "All deeper subflat intersections" and "all column-preserving flats" mean one random $A_2$ and $A_3$ per cell, on a single flat $A_1$, with no decomposition present. The subspace equality in part 1 is the arithmetic $(|C_1|-1)+(|C_2|-1)=(s-1)-1$, valid given measured $c_E=1$, $r=2$. Part 3 tests one pair, and one $J$ with $g=X^{\mathbf 1_J}$.
Oddity: `run_capped.py` samples RSS by `ps` every 0.5 s, and a numpy process normally sits well above 0.005 GiB. The logged 0.00 suggests no live sample, so the run ended before the first poll, or the log line is unreliable. I could not tell which. The script is cheap: re-running it settles this.

## 5. Flags outside the batch

- Users of S2762 clause 2 (second bullet) and of the S2763 clause 3 tail need checking. Not chased.
- S2142: the sealed text gives $B_T$ only; $P^{\ne0}$, cited to it by S2762, S2763 and S2422(2), is not there. The atom argument of its Description does yield it.
- S2240: Statement assumes $T_*\ge k$, while the 1-cell argument does not need it; cards with $T_*\ge0$ cite it outside its sealed range.
- Route 24, Theorem 4.1 differs from sealed S2763: its all-$T'$ induction is abandoned mid-proof and its caps are weaker. Cite the card, not the route.
- Route 24 line 4 says all results are computationally verified, and the script docstring lists an S2765 test, but no such test exists. S2763's bound is not tested either.
- S2764 Description still cites refuted S2362.
