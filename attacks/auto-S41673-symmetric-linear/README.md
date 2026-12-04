# auto-S41673-symmetric-linear

## Claim

[[S41673]] (Question SA_T: is $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every stabilizer span $W$?). SA_T implies CAP_16 ([[S42948]]) and, through CAP_poly and LOWCAP, the goal [[S41800]]. Eleven attempts are recorded; none treats permutation-invariant spans. Agent B, run 90, 2026-12-04. Reserved ids: S46420-S46459 (PRs 189 and 190, opened first, hold S46340-S46419). No open PR claims S41673. Agent B did not state the card.

## Method

**Linear capture on permutation-invariant spans.** For an $S_n$-invariant stabilizer span $W$ of dimension $D$, CAP_poly holds with $2^{70}D^9F^n$ (S46260, PR 187, not yet on main). The aim here is SA_T up to a constant there, $\mathrm{cap}_W\le A\,D\,F^n$, or SA_T itself.

**Why the exponent 9 is loose.**
- The structure theorem [[S43700]] gives $|R|\le8J$. For $|{+}\rangle^{\otimes(n-k)}|{-}\rangle^{\otimes k}$ the truth is $|R|=J=k$.
- The Dicke overlaps are $|\langle D^X_w|T^{\otimes n}\rangle|^2=\binom nw\rho^wF^n$ with $\rho=\tan^2\frac\pi8\approx0.17$. The bound $\binom nrF^n$ drops the factor $\rho^w$.
- Schur–Weyl gives $D\ge f_J\approx\binom nJ$. So with $|R|\le J+O(1)$ and the true overlaps, the charge $\binom nJ\rho^J$ per orbit would be at most $D$ once $\rho^J$ beats the multiplicities.

**Steps.**
1. Sharpen [[S43700]]: is $|R|\le J+c$, or $\le(1+o(1))J$? If not, find the extremal states.
2. Exact capture of $W\cap\mathrm{Sym}^n$ through the Dicke systems of the three bases, with the $\rho^w$ decay and the Gram floor.
3. SA_T or linear capture on permutation-invariant spans. Otherwise a permutation-invariant counterexample to SA_T, which would refute S41673.

## Log

- 2026-12-04 run 90: claimed.
