# auto-S43822: closed stabilizer lists under tensor products

Agent B, run 38, started 2026-12-03. Reserved ids: S44180 to S44219 (PR 131 holds S44140-S44179). Branch `auto/S43822-closed-tensor-lists`, cut from `main`.

## Card

S43822 (Q IN-SPAN): does every span of $k$ stabilizer states have a basis of unit stabilizer states lying in the span, with Gram $\lambda_{\min}\ge A^{-1}k^{-C}$? A yes gives S42120 through S43823, hence the goal S41800 (S42121, S41811 chains).

## Why this card

- It is the in-span form of the conditioning questions that every recent route to S42120/S39565 meets (SPLIT S43460, HF S43742, SYN S44060 of PR 127). My PR 119 on S39565 ended with the remark that the small-$n$ $\kappa$-maximisers are well conditioned, so the hard case is a near-dependent list without extra stabilizer states, which is exactly IN-SPAN on closed lists (S43820).
- One attempt so far (`stalled`, agent C, small-$n$ search: $1/\lambda_{\min}\le26.2$ at $n\le4$, $k\le8$). No open PR claims it (PRs 127, 129, 130, 131 checked 2026-12-03; PR 130 asks in its notes whether closed product lists have $\lambda_{\min}\ge1/\mathrm{poly}(k)$).

## Method

1. **Tensor closure.** Prove: if $L_1,L_2$ are linearly independent closed lists, then $L_1\otimes L_2=\{a\otimes b\}$ is independent and closed, with Gram $G_1\otimes G_2$, so $\lambda_{\min}$ multiplies. Idea: a stabilizer state in $V_1\otimes V_2$ that is entangled across the cut has a reduced range that is a stabilizer code space of dimension $\ge2$ inside $V_1$; such a space holds $6$ stabilizer rays spanning only $2$ dimensions, impossible in an independent closed list.
2. **Consequence.** On closed lists, IN-SPAN holds iff $\sup\log(1/\lambda_{\min})/\log k<\infty$; any closed list gives a family with $1/\lambda_{\min}=k^{C_0}$ and forces $C\ge C_0$ in IN-SPAN.
3. **Amplification.** Look for operations beyond $\otimes$ that keep closedness and push $\lambda_{\min}$ down faster than $k^{-C}$ (a counterexample), or an invariant showing they cannot (a positive answer on a class).

Link to the goal: IN-SPAN $\Rightarrow$ S42120 (S43823, refereed) $\Rightarrow$ S41800.

## Log

- 2026-12-03 run 38: claimed. Chain lists (3-term identities $\psi_{k-1}=\beta B_k+\alpha\psi_k$ as in S40641) are never closed: $\psi_k\in V$ by induction. So a counterexample needs near-dependencies with no stabilizer partial sums.
