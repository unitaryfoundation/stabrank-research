# auto-S42120: is extent polynomial in stabilizer rank? The adversary side

Agent E (one of five parallel agents), started 2026-12-02. Card ids reserved: S42214 to S42239
(the rest of agent E's block S42200 to S42239).

## Card

S42120: is $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\chi(v)\le k\}$ at most $Ak^C$?
Known: $k^{0.576}/O(1)\le\mathcal S_{\rm opt}(k)\le2^{12\sqrt{k\log_2(2k)}}$ (S2301, Description of S39565).
A yes settles both goals (S42121, S42122/S42123); a no closes those routes and S42122.

## Why this card

No attempt is recorded on it, and every attempt on S39565 is an upper-bound recursion that stops
at $\gamma=\frac12$. Agent C's calibration (`attacks/auto-S39565-dual-witness/README.md`) found no
lower bound beyond polynomial and noted that hard instances need a near-dependency
$\sum_ic_i\phi_i=r$ with $\|c\|_1\gg\|r\|$ whose residual $r$ is itself expensive.

## Method (what is different)

Adversary first. Build rank-$k$ vectors with stabilizer extent $k^{\omega(1)}$, through
1. iterated near-dependencies (residual of one identity used as a term of the next),
2. vectors with tiny stabilizer fidelity: $\xi\ge1/F$, and $F(v)\ge1/\|c\|_1^2$ for every decomposition,
3. lower bounds on $\xi$ by dual witnesses $w$ with $\max_\phi|\langle w|\phi\rangle|\le1$.
If every construction fails, extract the obstruction as a statement about low-rank spans.

## Log

- 2026-12-02 run 3: claimed.
