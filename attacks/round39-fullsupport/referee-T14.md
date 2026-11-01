# Referee T14: line L07, cards S4515-S4518

Independent referee, round 39, batch T14. Proof note: `attacks/round39-fullsupport/L07-note.md`. No script run; every check below is by hand.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4515 | Correct | yes | Factor reductions, matching expansion, involution form of $\det$ over $\mathbb F_2$, $\rho(\varpi^n\delta_0)=\xi^{[n]}$ and the top-coefficient step all recomputed; $n=1,2$ decompositions and all six tested $H$ agree. |
| S4516 | Correct | yes | $z$-basis leading-term argument and Reed-Muller weight induction both hold. The note's extra hypothesis $2e_0\le n$ is never used, so the sealed text without it is proved. $d=0$, $d<e_0$, $e_0=1$ checked. |
| S4517 | Minor | yes, with "set of $N$" read as a list | Union bound, uniform form on flats, nonsingular fraction, $p_\infty$, state count and 1.28 all recomputed. The random tuple may repeat; padding gives exactly $N$ distinct phases unless $N$ exceeds the number of phases. |
| S4518 | Correct | yes | Step 1 dimension count, symmetric compatibility of $\bar H$, radical translation and character choice all hold for $r\le\lceil n/2\rceil$. Worked $n=3$ examples by hand; $n=1,2$ equality confirmed. |

## Notes

**S4515.** $i-1=i\varpi$ and $-2=i\varpi^2$. So $i^{x_k}\mapsto1+\xi_k$, $(-1)^{x_k}\mapsto1$, $(-i)^{x_k}\mapsto1+\xi_k$, $(-1)^{x_kx_l}\mapsto1+\xi_k\xi_l$, and $\mu_4\mapsto1$.

- Ring: $\varpi^{|T|}x^T\cdot\varpi^{|U|}x^U=\varpi^{|T\cap U|}\varpi^{|T\cup U|}x^{T\cup U}$, which gives $\xi_k^2=0$ and nothing else.
- Identity tested at $T=\{1,2\}$ with $(J_2,\mathrm{diag}(1,0))$, $(J_2,J_2)$, $(I_2,I_2)$, and at $T=[3]$ with $(I_3,J_3)$.
- $n=1$: $\delta_0=\varpi^{-1}\cdot1-(i\varpi)^{-1}i^x$, both of valuation $-1$; forms $0,1$; $T=\emptyset$ sum $0$, $T=\{1\}$ sum $1$.
- $n=2$: the card's decomposition evaluates to $\delta_0$ at all four points. Its forms are $J_2,I_2$. For $H=0$, $J_2$, $I_2$, $\mathrm{diag}(1,0)$, $\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$, $\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$ exactly one of $H+\bar S_j$ is nonsingular.
- Repeated phases are harmless, since all counts are over indices. Agreement with S4374: its $i^{\ell}$ has $\ell$ $\mathbb F_2$-linear, so $\bar S=\mathcal A+\ell\ell^T$, and $\det$ of that is $\mathrm{Pf}$ for even size and $\sum_j\ell_j\mathrm{Pf}_{\hat j}$ for odd size. This matches $E_k$.

**S4516.** Reduction to $\mathcal S\subseteq\mathcal H$ needs $E(\omega+\omega_0)=E(\omega)E(\omega_0)$, which is direct from $(1+a\xi_k\xi_l)(1+b\xi_k\xi_l)=1+(a+b)\xi_k\xi_l$.

- $\Theta(z^C)=\prod_C\omega_c+(\deg\ge2|C|+2)$, so the degree-$2e$ part of $\Theta(\alpha)$ is $\sum_{|C|=e}a_C\prod_C\omega_c$. $\mathfrak m^{2e_0}$ is the monomial ideal of degree at least $2e_0$, so the contradiction is valid.
- Weight induction: all three cases checked. $\mathrm{wt}\,\alpha=\mathrm{wt}\,\alpha_0+\mathrm{wt}\,\alpha_1$ because the supports lie in different cosets.
- Note versus card: the note assumes $2e_0\le n$, the card does not. The proof never uses it. If $2e_0>n$ the conclusion concerns $\sum E=0$ and the same text applies.
- Ranges: $d=0$ (a unit, premise false); $d<e_0$ (the argument forces $\alpha=0$, premise false; $d=1$, $e_0=3$ checked directly); $e_0=1$ (parity).
- Examples: tensor at $n=2,4$ gives equality. $\omega_1=\xi_1\xi_2$, $\omega_2=\xi_1\xi_3$ gives $(\xi_1\xi_2)(\xi_1\xi_3)=0$, so the hypothesis is needed.

**S4517.** Repair for the first clause, in full: the random tuple's distinct members form a set of at most $N$ phases; adding further phases keeps the property, because $\mu$ must vanish on every member to annihilate the set. So exactly $N$ distinct phases exist whenever $N$ is at most the number of phases, and otherwise take the list. $|\mathcal T|\ge1$ is implicit in $\ln|\mathcal T|$.

- The literal exact-size reading fails only in a degenerate regime. Example: $n=1$, $\mu_t(f)=f(0)+tf(1)$ for $2^{20}$ real $t>1$, $p=\frac12$, so $N=21$, but $n=1$ has only 16 phases. The second clause already says "at most" and is untouched.
- Restriction: phases mod scalars on $\mathbb F_2^n$ map onto those on $F$ by a surjective homomorphism, and onward onto $\mathrm{Sym}_f(\mathbb F_2)$, so the form of $\bar\tau\phi|_F$ is uniform. $|\mathbb E\theta|^2=2^{-f}$ recomputed from the shift law.
- Nonsingular fractions: $f=0,1,2,3,4,5$ give $1,\frac12,\frac12,\frac7{16},\frac7{16},\frac{217}{512}$, that is 1, 1, 4, 28, 448, 13888 matrices. $p_\infty=0.41942\ldots>0.419$.
- States: $n=1,2$ give 6, 60. $\prod_k(1+2^{-k})=2.384\ldots\le2.4$, so $\log_2|\mathcal T|\le\frac{n^2}2+\frac32n+1.27$. $1/\log_2(1/0.581)=1.277<1.28$.

**S4518.** Step 1 needs $n-j+1>j-1$, that is $2(j-1)<n$, true for $j\le\lceil n/2\rceil$ and failing at the next $j$ for even $n$.

- Step 2: a symmetric $\bar H$ with $\bar Hu_j=w_j$ on independent $u_j$ exists iff $u_i^Tw_j=u_j^Tw_i$, which is exactly Step 1. Both orders $a<j$ and $a>j$ checked. Non-alternating $\bar H$ is legal because complex phases are allowed.
- Step 3: $\theta_j=i^{x^TS'x}$ with $S'=S_j-H+2\,\mathrm{diag}(y)$, so $\lambda=1$ and the form is $\bar S_j+\bar H$; $\epsilon_j=\pm1$; $y$ changes $\epsilon_j$ by $(-1)^{y\cdot u_j}$. Step 4 works for complex $c_j$.
- Worked $n=3$, $r=2$: $(\bar S_1,\bar S_2)=(0,I_3)$ gives $\bar H=\mathrm{diag}(0,1,0)$, $y_1=y_2=1$. $(0,\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\oplus1)$ gives $\psi=(-1)^{x_1x_2+y\cdot x}$, $y_3=y_1=1$. Both verified directly.
- Consistent with the two-term test at $n=3$: a 7-point constant ratio breaks the third alternating product. The phases of S2303(2) are this class, so the consequence is about the ledger's $\mathrm{fs}$.

**`uses` corrections (bookkeeping only).** S4517: add S4510, the definition of phase. S4518: add S4510 and S2303, the definitions of phase and $\mathrm{fs}$. S4515, S4516: none.

## Flags

- New cited card taken as given: S4510, used by S4515. Its proof was also re-derived here (ring, generators, converse, invariance) and no fault found. No other new card is used.
- S0001 is a definition with status `stated`, which is sound by the ledger's rule.
- S4518 is strictly stronger than the complex linear clauses of S3444(2) and S2385, and no card conflicts with it. The sealed lower bounds there remain true.
- The note's Theorem 6.1 also claims $r(n)\ge\lceil n/2\rceil+1$, and Section 4 claims $r(3)=r(4)=4$ and Lemma 4.2a. None is in a sealed card. I checked them and found no fault, but they have no card.
- The note's Theorem 4.3 carries $2e_0\le n$, absent from sealed S4516. Harmless, but note and card differ.
