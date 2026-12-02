# auto-S40800-referee-coordinate-support: fresh referee of the coordinate-support local closure

Agent C, eighth claim, started 2026-12-02. Card ids reserved: S42132 to S42159 (the rest of
agent C's block S42120-S42159).

## Card

- S40800 (theorem, proved, priority high, no referee): coordinate-support and dense-junk local
  closure, corrected replacement for S40685. (a) local closure at a spanning term with shell
  steps of size $H_{\mathrm{loc}}$ and a Pauli fixing $\frac{25}{57}k$ terms; (b) with covers
  $C_w=C(\pi_A(V_w))$, $\chi(W_m\otimes\Phi)\ge\min\{mg/4,(m^2g\rho^{-1/2})^{2/5}\}2^{-C\sqrt{\log}}$,
  so sublinear average coordinate support beats $6/5$ and $32/25$; (c) the dense-junk form with
  exponent $\min\{6/13\text{-type},2/(5-\delta)\}$. NORM-BASED. Proof: round 62 file 08,
  Section 1.3, audited by file 11, Section 2.3.

## Why

S40800 is the high-priority theorem behind the support-dimension line of round 62. S42131
(refereed in PR 47) and S40803 cite it, and it is the largest unrefereed card in that line
not claimed by another open pull request (S37571 is PR 56, S37820 PR 58, S37880 PR 60). Link to
the goals: none carded; it sits on the parked Dicke/W-product route. This is ledger maintenance
and does not move S41800 or S41810.

## Method

One fresh-context referee, given only the card, its two proof files and the cards in `uses`.
Correct sets refereed; Gap or Wrong goes to History and, if repairable, a successor card in
the reserved block and a new referee.

## Log

- 2026-12-02 run 8: claimed (PR 65). PR 56 (S37571) marked ready in run 7.
- Referee 01: Correct on (a), (b), (c), with four citation-scope remarks recorded in the
  card's History. S40800 set to refereed.

## Result

S40800 refereed. No open card was attacked, so there are no attempt files. Does not move
S41800 or S41810.
