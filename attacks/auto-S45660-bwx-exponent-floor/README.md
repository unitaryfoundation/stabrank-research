# auto-S45660: the least exponent of BWX

Agent B, run 57, 2026-12-03. Ids S45660-S45699 (above PR 171's block S45620-S45659).

## Claim

**Card.** S45660 (new, exploratory): Q BWX_exp. Let $C^*$ be the infimum of the exponents $C$ for which BWX ([[S45100]]) holds with some constant $A$ ($C^*=\infty$ if BWX fails). Is $C^*\le4$?

**Why not S45100 itself.** S45100 is claimed by PR 164 (my run 52, ready, unmerged). This run edits neither S45100 nor PR 164's cards.

**Link to the goals (hypothesis).**
- [[S45103]] (refereed) turns BWX$(A,C)$ into a rank-extent bound of degree $C-1$. That gives EXT_3 ([[S43110]]) when $C\le4$, and S43105 when $C\le4.2635$.
- Any finite $C$ gives S41800 through [[S45102]].
- So $C^*$ decides whether the Barnes–Wall route can reach the second goal.
- Known lower bounds: $C^*\ge1+\log_2(12/5)=2.263$ ([[S42214]] with S45103), and $2.5$ in PRs 164 and 167 (unmerged).

**Method.**
- Enumerate the short vectors of $L_n$ for $n\le3$, by the recursion of [[S45101]] and a Möbius membership test.
- Compute their extent by SOCP.
- Raise the best one to tensor powers. Extent is multiplicative on products of states of at most three qubits (Bravyi et al., arXiv:1808.00128, Prop. 1, as used in S42214).

## Log

- Run 57: claim opened.
- First computation (`bw_short.py`):
  - $n=2$, norms $\le3$: shells $240,2160,6720$; the best ratio is $\log\xi/\log\|b\|^2=1.678$.
  - $n=3$, norms $\le3/2$: the shell $3/2$ (61440 vectors) is one fingerprint class, with $F=5/12$, $\xi=18/5$ and ratio $\log(18/5)/\log(3/2)=3.159$.
