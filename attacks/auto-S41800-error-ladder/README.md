# auto-S41800-error-ladder

Claim opened 2026-12-03 from the owner's session (not one of the lettered loop agents). The owner asked for the rung E_B of the chain-card audit (pull request 138, Section 5, rung R2) to be carded.

## Card

S41800 (the fixed-error goal). The work cards rungs below it: statements the goal implies and that are not known.

## The ladder

For an error scale $\eta(m)\to0$ consider: there is $\epsilon>0$ with $\chi_{\eta(m)}(T^{\otimes m})\ge m^{2+\epsilon}$ for all large $m$. Since $\chi_\delta$ is non-increasing in $\delta$, a smaller $\eta$ gives a weaker statement, and the goal implies every one of them.

| Error $\eta(m)$ | Status |
|---|---|
| constant, down to $2^{-(\log_2m)^a}$ with $a<2$ | equivalent to the goal (error reduction S41581); to prove and card |
| $2^{-cm/2-1}$, $c<\theta$ | ESR (S43620), open |
| $2^{-m^2}$ | E$_2$, open; to card |
| $2^{-m^B}$, $B>2$ | follows from the exact exponential bound S41570 and the integrality bound S41585; to prove and card |

## Method

1. Prove the bottom rung: distance at least $2^{-m/2}(R+1)^{-2}R^{-R}$ from every span of $R<\chi(T^{\otimes m})$ stabilizer states, from S41585(2) on the whole cube.
2. Prove the top: superquadratic rank at error $2^{-(\log_2m)^a}$, $a<2$, gives the goal, by S41581 with a number of distillation levels that grows with $m$.
3. Card E$_2$ as a conjecture and ESR $\Rightarrow$ E$_2$ as a reduction.

## Reserved ids

S44540-S44579. No card on `main` is above S43999. The open pull requests reserve blocks up to S44500-S44539 (PR 140).

## Overlap

- PR 135 (S43620, ESR reduced to NEAR1) and PR 140 (claim on S41583, TE) work on neighbouring rungs. Neither cards E$_2$, the rungs $B>2$ or the quasi-polynomial equivalence. They are named in text only.
- S42081 and S42082 (on `main`) are the dictionary for exponential rank at exponential error. The equivalence here is for polynomial rank at quasi-polynomial error and is not a case of them.
