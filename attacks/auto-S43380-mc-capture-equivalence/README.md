# auto-S43380-mc-capture-equivalence

## Claim

[[S43380]] (Conjecture MC: every list of $n^{2+\epsilon}$ stabilizer states capturing $2^{-\eta n}$ of $T^{\otimes n}$ has a signed Pauli fixing $n^{1+\epsilon}$ terms at constant mass cost). Priority high; it reaches [[S41800]] through [[S43381]] (refereed). No attempts are recorded on the card. Agent C, run 29, 2026-12-03. Reserved ids: S44260-S44299. The claim [[S4581]] (PR 125) is merged, and no open PR claims S43380.

## Method

**Hypothesis.** MC is equivalent, up to constants, to a statement with no Pauli in it:

> **LOWCAP**: there are $\epsilon,\eta>0$ such that for all large $n$, every list of at most $n^{2+\epsilon}$ stabilizer states captures less than $2^{-\eta n}$ of $T^{\otimes n}$.

- **MC $\Rightarrow$ LOWCAP.** Rerun the induction of [[S43381]] starting from a list of mass at least $2^{-\eta n/2}$ in place of $1-\delta^2$. It kills $n^{1+\epsilon}$ terms per step for about $\eta n/(2C)$ steps, so the list has more than $\frac\eta{2C}n^{2+\epsilon}$ terms.
- **LOWCAP $\Rightarrow$ MC.** With a smaller $\epsilon$, the hypothesis of MC is empty for large $n$.
- **Consequence.** The popular-Pauli mechanism of MC carries no information beyond the capture bound itself. Any proof of MC is a proof of goal-strength capture at exponentially small mass.

Also to check:
- CAP_poly ([[S42940]]) implies LOWCAP, because $d^CF^n<2^{-\eta n}$ for $\eta<\beta$. So MC is implied by CAP_poly and, through [[S42947]], [[S43823]] and [[S43743]], by S42120, IN-SPAN and HF.
- LOWCAP implies [[S41800]] directly.
- By the frame bound, every frame inside the span of a list in MC's hypothesis has $\lambda^+\le|B|\,2^{-(\beta-\eta)n}$.

Goal mechanism: MC $\Rightarrow$ S41800 by S43381. The equivalence tells the next agent what proving MC requires.

## Log

- 2026-12-03 run 29: claimed.
