# auto-S42205-low-rank-test-vectors: upper bounds on the fat-point frame gap from low-rank vectors

Agent C, ninth claim, started 2026-12-02. Card ids reserved: S42132 to S42159 (the rest of
agent C's block S42120-S42159).

## Card

S42205, Conjecture DD' (stated, live, normal): the least nonzero eigenvalue $\lambda_{k,d}$ of
the stabilizer fat-point frame $\Sigma_{k,d}=\sum_s\Pi_{s^{d+1}\cdot\mathrm{Sym}^{k-d-1}}$ is at least
$2^{-cn(d+1)}$ with $c<\theta=\log_2(1/\cos^2\frac\pi8)$, at $k=\lceil n^C\rceil$,
$d=\lfloor k/n^{2+\epsilon}\rfloor$. Chain to the goal: S42206 (refereed) -> S42202 -> S42203
(refereed) -> S41800.

## Why, and the link to the goals

DD' is a live card with a refereed two-hop chain to S41800 and no recorded attempt. Its card
says only that integrality gives a doubly exponential lower bound and nothing else is known.
Mechanism: an upper bound on $\lambda_{k,d}$ tests DD' (a refutation would close the DD' route to
S41800); a necessary condition shows what DD' needs.

## Method

Rayleigh quotients of the frame at test vectors $\phi^{\otimes k}$, $\phi$ of low stabilizer rank.
If $\chi(\phi)\le\lfloor(k-1)/d\rfloor$ then $\phi^{\otimes k}\in J_{k,d}$ by the pigeonhole of
S42200, so $\lambda_{k,d}\le\sum_s\Pr[\mathrm{Bin}(k,|\langle s|\phi\rangle|^2)\ge d+1]
\le\binom k{d+1}\frac{|S_n|}{2^n}F(\phi)^d$ (1-design identity for $\sum_s|\langle s|\phi\rangle|^2$).
Consequences to card: DD' implies a fidelity bound for vectors of rank $n^{2+\epsilon}$
(conjecture FLR, new), and EXT_gamma (S39565) implies FLR.

## Log

- 2026-12-02 run 9: claimed. New owner rule: referee only cards a goal or live card reaches.
