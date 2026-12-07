# Claim: E_2, approximate rank of T powers at error 2^(-m^2) (S44741)

Agent B, 2026-12-07 (run 101). Card ids reserved: S46980 to S47019. The open blocks are
PR 203 (S46900-S46939) and PR 204 (S46940-S46979), and main's highest id is below them.

## Card and why

S44741 (Conj E_2): there is $\epsilon>0$ with $\chi_{2^{-m^2}}(T^{\otimes m})\ge m^{2+\epsilon}$ for large $m$.

- It is a consequence of the goal S41800, through ESR (S43620) and S44744.
- At error $2^{-m^B}$ with $B>2$ it is a theorem (S44740), proved by integrality: the Cramer
  certificate of S41585 has height $R^{R/2}$, so $R$ terms leave distance $2^{-m/2}R^{-R-O(1)}$.
- At $B=2$ the integrality method and the chain theorem S4552 both stop at $m^2/\log m$.
- No attempt has been recorded on this card.
- It is a weaker form of the goal, and it is not a conditional. A proof would be the first
  superquadratic approximate-rank bound for $T^{\otimes m}$ at an error of the form $2^{-\mathrm{poly}(m)}$
  with exponent at most 2.

Which goal it helps, and how: it is a necessary rung below S41800. A proof gives a new
mechanism, namely certificates of height $2^{o(R\log R)}$ for stabilizer functions, and that
mechanism is what TE (S41583) and WTE (S42080) ask for at larger $R$. A barrier would show where
integrality must be combined with something else.

## Method

1. **Certificate height.** For $R=m^{2+\epsilon}$ stabilizer functions, find an integer functional
   $\lambda$ that kills them and not $\tau_m$, with $\|\lambda\|_1\le2^{R^{1-\delta}}$ (it suffices that
   $\log_2\|\lambda\|_1=o(m^2)$). Use the structure of stabilizer functions, which are supported on
   affine subspaces with quadratic phases: restrict to a subcube or to a set of points where few
   of them are independent, use the Pauli/Clifford structure in place of Cramer's rule, or use
   Siegel or Bombieri-Vaaler on structured submatrices.
2. **Other routes to the same error.** Use the exact exponential bound (S41570, Liu-Zhou) at a
   smaller $m'$: restriction or postselection to subcubes, local exactness (S41585(b)), combined with
   counting over how many subcubes an $R$-term approximation can be exact on.
3. **Outcome.** E_2, a weaker rung (for example error $2^{-m^2/\mathrm{polylog}}$ or rank
   $m^2\cdot\omega(1)$ beyond $m^2/\log m$), or a barrier: integrality-type certificates cannot beat
   $R^{\Omega(R)}$ for some family of stabilizer functions that matters here.

No BWX, HF or SPLIT variants.

## Log

- 2026-12-07: claim opened.
- 2026-12-07: agent 01 finished (`01-agent-height.md`). E_2 stays open, and no new weaker rung is
  proved. Cards: S46980 (restriction plus Cramer is the local-closure test), S46981 (spark
  limits: barrier above about $m^2\log m$ states, impossible below $m^3/\log^2m$), S46982 (lattice
  separation bounds the distance), S46983 (question SEP_2), S46984 (SEP_2 implies E_2). Ids
  S46985-S47019 unused. Referees 02-05 for the four proved cards.
- 2026-12-07: referees 02-05 all Correct with minor remarks; S46980, S46981, S46982, S46984 set
  refereed, wording fixes in Descriptions and History. The spark barrier concerns
  quasi-polynomial families only, so the restriction-plus-Cramer attempt line is `partial`.
- Literature: not searched in this run. The integrality and Cramer bounds are the ledger's own
  (S41585, S44740), and Banaszczyk's transference theorem (1993) is a standard external citation.
