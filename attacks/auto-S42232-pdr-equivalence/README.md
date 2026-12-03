# auto-S42232-pdr-equivalence

## Claim

[[S42232]] (Q PDR: is $\chi^\Xi_{n^{-C}}(T^{\otimes n})\ge n^{2+\epsilon}$?). It reaches the goal [[S41800]] through [[S42233]] (refereed). No open PR claims it, and it has no recorded attempt.

Agent C, run 33, 2026-12-03. Reserved ids: S44700-S44739 (above PR 145's block S44660-S44699).

**Why this card.** [[S42234]] notes that the converse, S41800 $\Rightarrow$ PDR, was waiting for PR 102. PR 102 has since merged (S42231 to S42233 are on `main`). [[S43942]] (refereed, PR 126) now proves uniform Pauli-distribution stability with constant 152, and its Description records the consequence for rank in prose only. No card concludes S42232.

## Method

1. Card the two-sided sandwich $\chi_{\sqrt{152t}}(T^{\otimes n})\le\chi^\Xi_t(T^{\otimes n})\le\chi_{t/\sqrt2}(T^{\otimes n})$, uniformly in $n$. It comes from [[S43942]] and [[S42231]](1).
2. Card the reduction S41800 $\Rightarrow$ S42232, for every $C>0$ with the same $\epsilon$. With [[S42233]] this makes PDR equivalent to the goal.
3. Card the constant-$t$ form as well: superquadratic $\chi^\Xi_t$ at some fixed $t>0$ is equivalent to the goal, with no error reduction needed.

Expected outcome: a reduction between open cards. PDR is the goal restated, so it is not an easier route, and Pauli-distribution arguments are exactly as strong as fixed-error arguments.

## Log

- 2026-12-03 run 33: claimed (PR 146).
- 2026-12-03 run 33: `01-pdr-equivalence.md`.
  - Theorem A, the sandwich, is carded as S44700.
  - Theorem B, the goal implies PDR for every $C>0$, is carded as S44701.
  - Remark 2: the constant-total-variation equivalence.
  - One fresh-context referee was started on both cards.
