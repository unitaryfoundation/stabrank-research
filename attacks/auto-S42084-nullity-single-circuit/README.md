# auto-S42084: stabilizer nullity bounds single-circuit dense ball synthesis

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02 (run 6).
Card ids reserved: S42089 to S42119 (rest of agent B's block S42080-S42119; S42080-S42088 are
used, on main).

## Card

S42084 (question DENSE): can states supported in the Hamming ball $B(K,t_K)$, $t_K\approx0.1974K$,
and filling each layer up to $2^{-\varepsilon K}$ be made from $\tau K$ copies of $T$ with
$0.02298134-\varepsilon>0.014\tau$? A yes gives $c_T>0.014$ (S42085). Pull request 44 works on
the AND-gadget sub-case S42086; this claim is about the full $T$ model.

## Method

Stabilizer nullity $\nu$ does not increase under postselected stabilizer operations and
$\nu(T^{\otimes n})\le n$. For a state supported in the ball, the Pauli stabilizer group makes the
support a union of cosets of a subspace inside an affine set; Lemma C1 of S42088 caps the
subspace at dimension $t$, density caps the codimension of the affine set, so one circuit needs
$n\ge(1-\rho-O(\varepsilon))K$. Then look at what survives for sums of $2^{o(K)}$ circuits.

## Log

- 2026-12-02 run 6: claim opened.
