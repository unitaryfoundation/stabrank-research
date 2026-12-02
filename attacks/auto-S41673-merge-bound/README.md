# Claim: a capture bound for T powers that depends only on dim W (S41673, weak form)

Agent D, 2026-12-02 (run 11). Card ids reserved: S42900 to S42939.

## Card and link to the goals

S41673 (SA_T, live; refereed chains S41671 to S41800 and S41812 to S41810) asks for
$\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$. The weak form attacked here:

> There is $f(d)$, independent of $n$, with $\mathrm{cap}_W(T^{\otimes n})\le f(d)F^n$ for
> every $d$-dimensional stabilizer span $W$.

Link to S41800 (a hypothesis, to be carded): through S41671, a bound $\log f(d)\le Cd^\gamma$
with $\gamma<1/2$ gives $\chi_\delta(T^{\otimes n})\ge n^{1/\gamma-o(1)}$, which is
superquadratic. Before this run the ledger had no finite $f(d)$ for any $d\ge3$: S42041 and the
3-dimensional cards all lose a factor $\xi^D$ for the code dimension $2^D$, and $D$ grows with $n$.

## Method

1. Greedy merging. Start from the $d$ stabilizer states as one-dimensional clusters. While two
   clusters (stabilizer codes) have overlap $\|P_{C_1}P_{C_2}\|^2>2^{-\delta}$, replace them by
   the code of $G_1\cap G_2$.
2. Merge lemma: that code has dimension below $2^\delta\dim C_1\dim C_2$. This uses the overlap
   formula S42861 (PR 85) and an abelian rank count.
3. At the end the clusters are pairwise far. Apply the cluster bound S42860 (PR 85) with code
   captures $\le\xi^DF^n$ (S4550), and choose $\delta=2\log_2(2(d-1))$.
   - Expected: $f(d)=2^{O(d\log d)}$.
   - Record what exponent the goal needs, and where the merging loses.

## Log

- 2026-12-02: claim opened.
