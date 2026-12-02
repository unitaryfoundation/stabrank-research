# auto-S42216: a linear-exponent extent bound at superquadratic rank

Agent E (one of five parallel agents), started 2026-12-02 (run 14). Card ids reserved: S42216 to S42239 (the rest
of agent E's block S42200 to S42239).

## Card

S42216 (new, `stated`), Conj EXT_lin: there are $\epsilon>0$ and $\theta'<\theta=\log_2(1/\cos^2\frac\pi8)$ such that for
all large $n$ every nonzero $n$-qubit vector $v$ with $\chi(v)\le n^{2+\epsilon}$ has $\xi(v)\le2^{\theta'n}\|v\|^2$.

## Why this card (exploratory, with a written link to a goal)

First choice this run was S42205 (DD'), but pull request 73 claimed it a minute before mine (74, closed). This line
came out of that attempt and does not depend on DD'.

Link to the goals, as a hypothesis before the work:
- EXT_lin implies S41800 directly, by the Sinha-Lovitz fidelity argument (S2305(2)) with the $n$-dependent extent
  bound in place of $\mathcal S(k)$. $T^{\otimes n}$ has fidelity $2^{-\theta n}$, so any constant below $\theta$ suffices.
- S39565 (EXT_gamma, live, priority high) implies EXT_lin: choose $\epsilon$ with $(2+\epsilon)\gamma<1$.
- So EXT_lin is a strictly weaker live target on a chain to S41800. It is $T$-free, and it asks only to beat the
  trivial bound $\xi\le2^n$ by a constant factor in the exponent, at rank $n^{2+\epsilon}$. At that rank S2301 gives
  nothing better than the trivial bound.

In the notation of the square-rank transfer it is $M(d^{2+\epsilon},d)\le2^{\theta'd}$, where MESO (S42125) is
$M(d^{2-\epsilon},d)\le2^{Cd^{1-\epsilon}}$.

## Method

Prove the two reductions (EXT_lin to S41800, S39565 to EXT_lin), get fresh referees, and card EXT_lin as
`stated`. Then look for a barrier or a partial result on EXT_lin, if time allows.

## Log

- 2026-12-02 run 14: claimed.
