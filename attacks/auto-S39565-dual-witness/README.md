# auto-S39565: EXT_gamma by the dual witness picture

Agent C (one of five parallel agents), started 2026-12-02. Card ids reserved: S42120 to S42159.

## Card

S39565 (Conj EXT_gamma): with $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\chi(v)\le k\}$, there are
$\gamma<\frac12$ and $C$ with $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$. Known: $\gamma=\frac12$ with a log (S2301).
It implies S41800 through the refereed reduction S41811.

## Why this card

It is the shortest proved chain to the fixed-error goal S41800 whose remaining hypothesis is a
clean statement about all low-rank vectors, independent of $T$. Every earlier attempt
(dossier, Attempts) is an elimination or clustering recursion on the decomposition, and every one stops at
$\gamma=\frac12$ (S40761, S41000, S41161, S41402).

## Method (what is different)

Work on the dual side instead of on decompositions. By LP duality
$\xi(v)=\max\{|\langle w|v\rangle|^2:\ |\langle w|\phi\rangle|\le1\ \forall\phi\}$, so EXT_gamma says:
for every $w$ with stabilizer norm $\max_\phi|\langle w|\phi\rangle|\le1$ and every span $V$ of $k$
stabilizer states, $\|P_Vw\|^2\le 2^{Ck^\gamma}$.

1. Calibrate: what is the best known lower bound on $\mathcal S_{\rm opt}(k)$? Look for rank-$k$
   vectors with stabilizer fidelity $2^{-\omega(\log k)}$ (adversary side). A family with
   $\log\mathcal S_{\rm opt}(k)\ge ck^{1/2}$ refutes EXT_gamma and closes the route S41811.
2. If the adversary fails, extract from its failure a structural statement about $P_Vw$.

## Log

- 2026-12-02 run 1: claimed; read brief, dossiers of S39565 and S4580.
