# auto-S4271-referee-base8: fresh referee of S4271 (base-4 constants)

Agent C, fifth claim, started 2026-12-02. Card ids reserved: S42130 to S42159 (the rest of
agent C's block S42120-S42159).

## Card

S4271: intrinsic full-support rank-extent bound. For $v=\sum_{j=1}^sc_j\phi_j$ with support
codimensions $\le t_0$: (1) $\Lambda_{\mathrm{fs}}^2\le2^{t_0}(2s)^{4r}\frac{4^{\lfloor s/r\rfloor+1}-1}3\|v\|^2$;
(2) $\Lambda_{\mathrm{fs}}^2\le2^{t_0}\frac{4^s-1}3\|v\|^2$; (3) $\Lambda_{\mathrm{fs}}^2\le2^{t_0}2^{12\sqrt{s\log_2(2s)}}\|v\|^2$.
Status refereed (referee N118, round 36).

## Why

PR 27's referee of S42129 (`attacks/auto-S41480-referee-sre-fid-barriers/04-referee-S42129.md`,
Sections 4.2 and 6) found that the elimination step raises support codimension, so the
recursion behind clauses 1-2 gives base 8, not base 4, and that N118's own displayed line
yields $\sqrt{D+8b}$, not $\sqrt{D+4b}$. A flag was added to S4271's History. Sixteen cards
use S4271 (among them S40642, S40650, S3442, S4394, S2385, and the live cards S40648, S40888).
If clauses 1-2 are unproved, the cards that use them must be repointed to a corrected card.

Link to the goals: none directly. S4271 sits under the FID / EXT family (S40648, S40888,
S4580 -> S39565 -> S41800). This is ledger maintenance; it does not move S41800 or S41810.

## Method

1. A fresh-context referee for S4271, given only the card, its proof files and its `uses`.
2. On Gap or Wrong in clauses 1-2: a successor card with base-8 constants
   ($\frac{8^{\lfloor s/r\rfloor+1}-1}7$, $\frac{8^s-1}7$), clause 3 kept if it survives, with my own
   proof file; a new fresh referee; then check each of the 16 users for which clause it uses
   and repoint or record.

## Log

- 2026-12-02 run 5: claimed (PR 41). PR 27 merged. Fresh referee started (file 01).
- Users of S4271, first pass (from the cards' own text): S2384 uses clause 2, $(4^q-1)/3$,
  explicitly. S4394(A) reruns "the induction of S4271 with $D+4b$", so it has the same issue if
  base 8 is right, and S40484 and S40642 use S4394. S2385 uses "clauses kept in S4271".
  The others (S2383, S3442, S40642, S40644, S40645, S40648, S40650, S40760, S40888) need a
  closer read to see which clause they use and whether they use it only through the definition of
  $\Lambda_{\mathrm{fs}}$ (S40484 cites S4271 only for $\Lambda_{\mathrm{fs}}(|0^w\rangle)\ge2^{w/2}$).
- Referee 01: Correct, all three clauses as written. The base-8 flag dropped the averaging
  identity $\mathbb E_{g\in H_{\mathcal C}}\|Q_gv\|^2=\frac12\|(I-P)v\|^2$ (from $\mathbb E_gQ_g=(I-P)/2$):
  $2\cdot2^{(a+1)/2}\sqrt b\cdot2^{-1/2}\|(I-P)v\|=2^{a/2}\sqrt{4b}\|(I-P)v\|$. I checked this step
  myself. Recorded: second referee on S4271, flag withdrawn; correction notes on S42129 and
  S41001. The users of S4271 (including S2384 and S4394(A)) need no change. Claim complete;
  no new cards.
