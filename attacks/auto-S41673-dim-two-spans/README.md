# Claim: SA_T (S41673) for every two-dimensional stabilizer span

Agent D, 2026-12-02 (run 9). Card ids reserved: S42740 to S42779.

## Card and link to the goals

S41673 (question SA_T, priority normal, live): is $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$
for every stabilizer span $W$? It has two refereed one-hop chains: S41671 to S41800 and S41812
to S41810.

## Why this card, and what is new

The earlier attempts proved SA_T for product spans with restricted letter sets (S42043) and
for block-product spans over certified letters (S42045), and found that four top letters plus
one more two-qubit letter cannot be certified locally (S42046). Their adversary searches over
entangled spans found no violation. No attempt treats arbitrary *entangled* spans of small
dimension. The plan is to settle dimension 2 completely, for every $n$ and every pair of
stabilizer states, and then see whether the method reaches dimension 3.

## Method

1. For $W=\mathrm{span}(a,b)$ with $g=\langle a|b\rangle$, $\alpha=\langle a|T^{\otimes n}\rangle$,
   $\beta=\langle b|T^{\otimes n}\rangle$: $\mathrm{cap}_W\le2F^n$ is the $2\times2$ condition
   $2F^nG-uu^*\succeq0$, i.e. $(2F^n-|\alpha|^2)(2F^n-|\beta|^2)\ge|2F^ng-\alpha\bar\beta|^2$.
2. If $|g|^2=1/2$, then $W$ is a stabilizer code space with an orthonormal stabilizer basis and
   the bound is immediate. In general, use a Clifford normal form for pairs of stabilizer
   states and the Pauli expansion of $(|T\rangle\langle T|)^{\otimes n}$ to control
   $\alpha\bar\beta$ against $g$.
3. Exact computer check at small $n$, over all pairs of states with large fidelity, as a
   control and as a fallback computation card.

## Log

- 2026-12-02: claim opened.
