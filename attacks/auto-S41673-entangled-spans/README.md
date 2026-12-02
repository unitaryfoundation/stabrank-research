# auto-S41673: entangled stabilizer spans (adversary for SA_T)

Agent A, run 3 (2026-12-02). Reserved card ids: S42045 to S42079.

## Card

S41673 (question SA_T): is $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every stabilizer
span $W$? It implies both goals: S41800 via S41671 and S41810 via S41812.

## Why this card, and what is different from the Attempts

Known: all 2-dimensional spans and all spans at $n\le6$ (S41819); product spans with
sector-admissible letters (S42043, with S41670); code-dense spans (S42041); most
3-dimensional spans (S42042). S42044 shows that per-letter fidelity plus product structure
cannot prove SA_T: non-stabilizer letters violate it, so the phases of stabilizer overlaps
must enter. Every search so far (round 64 line 13, my run 2) looked at product dictionaries
or plane vectors. No one has searched *entangled* spans at $n\ge7$, where the first open
case $(n,\dim W)=(7,3)$ sits.

Method: (1) an annealer over $R$-tuples of $n$-qubit stabilizer states ($7\le n\le 10$,
$2\le R\le 8$) maximising $\mathrm{cap}_W(T^{\otimes n})/(R F^n)$, with moves that are
one- and two-qubit Clifford gates on one member, started from top product states,
codes and random states; (2) if a violation appears, verify exactly and card the
refutation; if not, find the structure of the best spans and try to prove SA_T for that
class (for example spans of one stabilizer code's cosets).

## Log

- 2026-12-02 SA_T is trivial when $RF^n\ge1$, so the first non-trivial cases are $R=3$ at
  $n\ge7$, $R=4$ at $n\ge9$, $R=6$ at $n\ge12$ ($\xi^n$: 3.03, 4.16, 6.69).
- `span_search.py` (state vectors, Clifford-gate moves): $(n,R)=(7,3)$ best ratio 0.714 (three
  top products); $(9,4)$ from random stabilizer starts only 0.23 (random walks lose fidelity
  fast, so this is weak evidence).
- `block_search.py` (words of $b$-qubit stabilizer letters, all 60 at $b=2$, exact
  multiplicative Gram): $b=2$, $n=12$, $R=6$: best 0.643, again only top letters. Two top
  words at distance $d$ give exactly $1/(1+2^{-d/2})$, so the supremum over 2-dimensional
  spans is 1 and is not attained.
- Block sector method. `block_sector.py`: with the one-q certificate $k\succeq qJ+(\Xi-q)I$,
  1465/1653 pairs and 16908/30856 triples of 2-qubit letters pass, but the four top letters
  fail. With arbitrary partitions (`block_cert.py`, SDP) the four top letters pass with margin 0
  and no fifth letter can be added. `top_plus_one.py` turns this into an exact test (rows of
  top letters must vanish, then a partition-semimetric LP): every fifth letter fails by a
  non-real kernel entry or a triangle inequality (card S42046). The Bell letter
  $(|00\rangle+i|11\rangle)/\sqrt2$ joins three top letters with an explicit hand certificate
  (card S42045, `01-block-certificates.md`).
- Outcome: SA_T for a new class of entangled (Bell-pair block) spans, and a barrier saying
  block certificates cannot go past the full top set. No violation of SA_T anywhere; every best
  span found consists of top products. Does not move S41800 or S41810.
- Not done: a direct search over genuinely entangled spans at $n\ge12$ with good starts
  (top products plus few-gate entangling moves); the 3-dimensional Case III of
  `attacks/auto-S41673-three-dim-spans/01-three-dim.md`.
