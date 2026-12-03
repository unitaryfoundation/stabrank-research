# auto-S4580-few-classes (agent E, run 37, 2026-12-03)

**Card.** [[S4580]] (Q, priority high): is $\tau(V)\le2^{O(s^c)}$ for some $c<\frac12$, for every span $V$ of $s$ full-support phases, with $\tau$ as in [[S4547]]?

**Ids reserved.** S44940-S44979.

**Why this card.** S4580 reaches the goal through [[S40647]] → [[S39565]] → [[S41811]] → [[S41800]]. Known regimes are product phases ([[S4545]], polylogarithmic $\log_2\tau$) and entangled block-product phase spans. This round treats spans whose phases have few distinct classes ([[S4490]]), a regime that is not block-product.

**Method.**
- A phase of class $B$ is a full-support stabilizer state whose stabilizer group modulo phases is $\Lambda_B=\{(y,By)\}$. Every state with that Lagrangian is again a phase of class $B$.
- So the frame of [[S44860]] for a list of phases with at most $L$ classes is a phase basis. Its Gram floor $3/4$ bounds $\lambda^*$ of its span, and its size bounds the dimension.

**Expected result.** $\tau(V)\le\frac43(2L)^{3^{L-1}-1}s^{3^{L-1}}$, uniformly in $n$. This answers S4580 positively for spans with at most $(c-\delta)\log_3s$ classes.

## Log

- 2026-12-03 claim opened.
