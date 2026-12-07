# Referee report: S46864 (rank-three Renyi floor outside a finite residue)

Referee: independent referee agent, 2026-12-07. Proof checked: `01-agent-renyi.md`, Sections 2.2-2.3.
S46860 and S46863 taken as given (refereed separately); S41400 and S44140 are refereed cards.

## Summary

The card claims: every unit $f$ with $\chi(f)\le3$ has $\Psi_2(f)\ge0.00444$ unless $f$ is Clifford
equivalent to $f'\otimes|0^{n-N}\rangle$ with $\chi(f')\le3$, $8\le N\le11$; hence
$\Psi_2^{\min}(3)\ge\min(0.00444,\Psi_2^{\min}(3,11))$. I re-derived the hull bound, re-checked the
case split, recomputed every row of the table (both columns), checked the per-pair assignment of
$\psi_{12}$ against S46863, and the residue bounds row by row. Everything checks. Only presentation
issues in the card's Description.

## Checks

**C1. $R_{12}$.** The hull $\mathcal H_{12}$ has signed group $\{\sigma P: P\in L_1\cap L_2,\ \sigma=\epsilon_1(P)=\epsilon_2(P)\}$.
The ratio $\epsilon_1\epsilon_2$ is a character of $L_1\cap L_2$ (both are lifts of the same group), trivial iff
$s_1\not\perp s_2$ by fact (O). So $\dim K_{12}=n-d_{12}$ ($R_{12}=d_{12}$) when $s_1\not\perp s_2$ and
$\dim K_{12}=n-d_{12}-1$ ($R_{12}=d_{12}+1$) when $s_1\perp s_2$. Correct.

**C2. $N\le R_{12}+a+1$.** $a=\rho(\mathcal H_{12},s_3)=\dim K_{12}-\dim(K_{12}\cap L_3^\perp)$ and $L_3^\perp=L_3$, so
$\dim(K_{12}\cap L_3)=n-R_{12}-a$. The two sign assignments on $K_{12}\cap L_3$ differ by a character, so they agree
on a subgroup of codimension $\le1$; the code of that signed group contains $\mathcal H_{12}$ and $s_3$ (a code
defined by a subgroup of a state's group contains the state), hence $f$. Its dimension is $2^N$ with
$N\le n-(n-R_{12}-a-1)=R_{12}+a+1$. Correct. A code of dimension $2^N$ is Clifford equivalent to
$\mathbb C^{2^N}\otimes|0^{n-N}\rangle$, and a stabilizer state inside it has $+Z_j$ ($j>N$) in its group, so it is
$t\otimes|0^{n-N}\rangle$ with $t$ a stabilizer state; hence $\chi(f')\le3$. Correct.

**C3. $a\ge d_{13}-R_{12}$.** $K_{12}\subseteq L_1$ gives $n-R_{12}-a=\dim(K_{12}\cap L_3)\le\dim(L_1\cap L_3)=n-d_{13}$.
Correct (and the same with $d_{23}$). It is not needed for the residue bound or for the card statement.

**C4. Splitting.** S46860(1) with $\mathcal C_A=\mathcal H_{12}$, $\mathcal C_B=\mathbb C s_3$ gives $U$ with
$Us_i=s_i'\otimes|0^a\rangle$ ($i=1,2$; same product argument as in C2) and $Us_3=s_3'\otimes|{+}^a\rangle$. Inner
products are preserved and $L(s_i'\otimes|0^a\rangle)=L(s_i')\oplus\langle Z_j\rangle$, so $s_1',s_2'$ have the same
distance and orthogonality type as $s_1,s_2$. Correct.

**C5. Case 1 (all $d_{ij}\ge5$).** $|G_{ij}|^2\le2^{-d_{ij}}\le2^{-5}$ (fact (O)), so Gershgorin gives
$\lambda_{\min}(G)\ge1-2\cdot2^{-5/2}=0.646447>0$ (terms independent). With $f=\sum c_is_i$, $c^*Gc=1$:
$\sum_ip_i=c^*G^2c\ge\lambda_{\min}c^*Gc=\lambda_{\min}$. $S\le3+6\cdot2^{-5}=3.1875$. S44140(1) at $k=3$:
$0.646447^4/(3\cdot3.1875^2)=0.174635/30.48047=0.0057294$. Correct (card's $0.00573$, proof's $0.005730$ round up in
the 4th digit, harmless).

**C6. Case 2, the function.** With $W\ge(1+\epsilon)^{-1}$, $\psi_h=1$, S46860(2) gives
$B(a,\psi):=(1-2^{-a})(1+2^{-a/2})^{-4}\big(1-2^{-a/2}(\psi^{-1/4}+1)\big)_+^4(\psi^{-1/3}+1)^{-3}$ with $\psi=\psi_g$.
Monotone: every factor is nondecreasing in $a$ (as $2^{-a/2}$ decreases) and in $\psi$ (as $\psi^{-1/4},\psi^{-1/3}$
decrease). So $\psi_g\ge\psi_{12}$, $a\ge a_0$ give $\Psi_2(f)\ge B(a_0,\psi_{12})$. Correct. Degenerate cases ($g=0$:
$f$ stabilizer; $c_3=0$: rank 2) are covered by S46863 or trivially.

**C7. Table, recomputed (all five rows, both columns).**

| $\psi_{12}$ | $a_0$ | $B(a_0)$ mine | card | $B(a_0-1)$ mine | card |
|---|---|---|---|---|---|
| $1/2$ | 5 | $0.0061801$ | $0.006180$ | $0.0013973$ | $0.001397$ |
| $1/4$ | 6 | $0.0084321$ | $0.008432$ | $0.0031488$ | $0.003149$ |
| $1/8$ | 6 | $0.0044452$ | $0.004445$ | $0.0014314$ | $0.001431$ |
| $1/16$ | 7 | $0.0047277$ | $0.004728$ | $0.0021503$ | $0.002150$ |
| $0.053982$ | 8 | $0.006868$ | $0.006870$ | $0.004103$ | $0.004105$ |

E.g. row 3: $0.984375\cdot1.125^{-4}=0.614540$, $(1-0.125(8^{1/4}+1))^4=0.664776^4=0.195300$, $(2+1)^{-3}=1/27$,
product $0.0044452$. Row 5 differs from the proof in the 4th significant digit (I used
$\log_2(1/0.053982)=4.21137$); it is unused for $d_{12}\le4$ and the discrepancy is immaterial. The minimum over
rows 1-4 is $0.0044452>0.00444>3^{-5}=0.0041152$. Correct.

**C8. Assignment of $\psi_{12}$ (S46863).** Orthogonal pair: $\max(\frac18,2^{-d-1})$ = $\frac12,\frac14,\frac18,\frac18,\frac18$ for
$d=0,1,2,3,4$. Non-orthogonal pair ($d\ge1$): $\max(2^{-d},\cdot)$ with the second term $0.0172$ at $d=3$ and
$0.0350$ at $d=4$ (below $2^{-d}$), so $\frac12,\frac14,\frac18,\frac1{16}$ for $d=1..4$. This matches every row,
including the orthogonal ones ($d=0$ in row 1, $d=1$ in row 2, $d=2,3,4$ in row 3). Non-orthogonal $d=0$ means
$s_1=s_2$ up to phase, so $\chi(f)\le2$. All pair types with $d_{12}\le4$ are covered. Correct.

**C9. Case 3.** $f$ in the hull of dimension $2^N\le2^7$; S41400(3) gives $\ge2^{-7}=0.0078$. Correct.

**C10. Residue, row by row.** Residue: $d_{12}\le4$, $a\le a_0-1$, $N\ge8$; then $N\le R_{12}+a_0$.
- Row 1 ($\not\perp$ $d=1$, $\perp$ $d=0$): $R_{12}=1$, $N\le6$: empty.
- Row 2 ($\not\perp$ $d=2$, $\perp$ $d=1$): $R_{12}=2$, $N\le8$.
- Row 3: $\not\perp$ $d=3$ and $\perp$ $d=2$: $R_{12}=3$, $N\le9$; $\perp$ $d=3$: $N\le10$; $\perp$ $d=4$: $R_{12}=5$, $N\le11$.
- Row 4 ($\not\perp$ $d=4$): $R_{12}=4$, $a_0=7$, $N\le11$.
So $8\le N\le11$. Correct.

**C11. Coverage.** $\chi(f)\le2$: S46863 ($\ge0.05398$). $\chi(f)=3$: fix one length-3 decomposition, label so
$d_{12}$ is least. Either all $d_{ij}\ge5$ (case 1), or $d_{12}\le4$ and then $a\ge a_0$ (case 2), or $a<a_0$ and
$N\le7$ (case 3), or $a<a_0$ and $N\ge8$ (residue, C10). This is exhaustive; if $n\le7$ then $N\le n\le7$, so the
residue needs $n\ge8$, consistent with the statement. Correct.

**C12. Final inequality.** In the residue, $\Psi_2(f)=\Psi_2(f'\otimes|0^{n-N}\rangle)=\Psi_2(f')\Psi_2(|0\rangle)^{n-N}=\Psi_2(f')$
by Clifford invariance and multiplicativity (S41400(1)), and $f'$ is a unit vector on $N\le11$ qubits with
$\chi(f')\le3$ (C2), so $\Psi_2(f')\ge\Psi_2^{\min}(3,11)$. The card defines $\Psi_2^{\min}(3,N)$ over "at most $N$"
qubits, which matches (and is padding invariant anyway). The minimum is attained: the rank-$\le3$ unit vectors on
$\le11$ qubits form a finite union of compact sets. Correct.

**C13. Statement versus proof.** The statement is exactly what C1-C12 prove. Note that the exception clause is
mild: for $n\ge8$, any $f$ whose rank-3 hull has dimension $\le2^{11}$ can be written in the excepted form
(pad $f'$ with $|0\rangle$'s), so the clause reads "f lives on at most 11 qubits"; the lower end $8$ is
informative only through the proof. This is a true statement, not an error.

## Problems

No mathematical problem. Presentation issues in the card's Description only:
- P1. "By [[S46860]](1) the hull of all three is a code of dimension $2^N$ with $N\le R_{12}+a+1$": the
  dimension bound is the direct count of 2.2 (C2), not S46860(1); S46860(1) supplies the Clifford splitting
  used in case 2.
- P2. $R_{12}$ and $a$ are used in the Description without definition ($R_{12}=d_{12}$ or $d_{12}+1$ by
  orthogonality; $a$ is the pairing rank of $K_{12}$ with $L_3$).
- P3. The title's "unless the vector lives on 8 to 11 qubits" reads as if those vectors were shown to be
  low; the statement itself is correctly phrased as an exception (C13).

## Required fixes

None.

## Optional fixes

- O1. Fix P1 and P2 in the Description (one clause each).
- O2. Row 5 of the table: recomputed $0.006868$ / $0.004103$ against $0.006870$ / $0.004105$; rounding only,
  and the row is not used for $d_{12}\le4$. Either correct or drop it.
- O3. A successor statement could keep the residue's distance constraints ($d_{12}\le4$, $a<a_0$, the per-row
  bounds on $N$), which shrink the finite computation left open; this would need a new card.

## Novelty

Lemma 1.1 (S46860(1)) is the standard symplectic normal form for a pair of isotropic subspaces, and the code
floor, frame inequality and Gershgorin are routine. The contribution is the bookkeeping: the hull bound
$N\le R_{12}+a+1$ and the threshold table that confine rank-3 vectors with $\Psi_2<0.00444$ to at most 11
qubits with no loss factor. I know of no published explicit rank-3 floor for the second stabilizer Renyi
moment; not checked against the literature (no web access in this run).

## Verdict

The statement of S46864 as written is proved by Sections 2.2-2.3 together with S41400(1),(3), S44140(1),
S46860(1),(2) and S46863. All numbers recomputed; the case analysis is exhaustive.

Verdict: Correct
