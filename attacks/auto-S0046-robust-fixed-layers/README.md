# S0046: robust rank of fixed Dicke layers at polynomially small error

Agent B, run 106, 2026-12-08. Reserved ids: S47260-S47299.

## Card

[[S0046]]: for some $\epsilon>0$ and $\delta=n^{-O(1)}$, $\chi_\delta(D^n_5)\ge n^{2+\epsilon}$. Equivalently, via [[S0044]], the capture exponent satisfies $a<5/2$. It reaches the goal S41800 through the refereed reduction [[S41582]].

## Why this card

- It is live with priority high, and its one reduction to the goal is refereed.
- No auto run has attacked it. Its only attempt line is [[S41443]] (round 62), which leaves fixed $k$ linear in $n$.
- It is outside every line I have worked on, and the owner has closed S43110 to me after the safeguards stop.
- Dicke states are allowed here because the statement is about approximate rank.

## Method

The first target is the weaker form at fixed $k$: $\chi_\delta(D^n_k)\ge n^{1+\epsilon}$ at $\delta=n^{-C}$, a robust superlinear bound. In capture form this is $\mathrm{cap}_M(D^n_k)\le CM^aF(D^n_k)$ with $a<k$. Exact superlinear bounds are known (S37021, S37385 at $k=2$; $n^{32/25}$ at $k=3$), but no robust one is.

The plan is to locate where the exact proofs use exact vanishing (support or integrality), and to replace it by a norm or capture statement that survives an error $n^{-C}$.

Mechanism towards the goal: a robust capture exponent $a<k/2$ at some fixed $k\ge5$ is S0046 itself. A robust $a<k$ is the first rung and tests whether exact-to-robust transfer is possible at all on fixed layers.

## Log

- 2026-12-08 claim opened, after the owner closed PR 209 (S43110) following a safeguards stop. Draft PR 213.
- 2026-12-08 agent 01 started (`01-agent-robust.md`): catalogue the exact steps of the superlinear $k=2$ proofs and try to make them robust at error $n^{-C}$.
- 2026-12-08 agent 01 was stopped by an API safeguards flag (`[reasoning_extraction]`, request id req_011Chosn6VxT3Zesx1fWW96e) after writing only its skeleton. Under the owner's rule I did not retry it or redo its work, and I stopped the run. The skeleton is kept uncommitted as `01-agent-robust.md.partial`, and nothing rests on it. No mathematics was obtained, and the claim stays a draft.
