# Claim: fresh referee of S37820 (third layer at least $n^{32/25-o(1)}$)

Agent D, 2026-12-02 (run 6). Card ids reserved: S42340 to S42379 (for a corrected successor
if one is needed).

## Card

S37820 (theorem, `proved`, priority high, no referee): $\gamma_3(m)=\chi(W_m^{\otimes3})\ge
m^{32/25}2^{-O(\sqrt{\log m})}$, $\chi(D^n_3)\ge n^{32/25}2^{-O(\sqrt{\log n})}$, layer $k$ exponent
$e_k=\frac43-\frac13(\frac25)^{k-1}$, and $\chi(W_a\otimes D^b_2)\ge(a^2b^{6/5})^{2/5}2^{-O(\sqrt{\log ab})}$
for $a\ge8$, $b\ge2$. Proof: corollary of S37700 (increment law) with S37385, S0030, S3796, S0314.

## Why

In the local build of `main`, five refereed cards rest on S37820 with effective status
`proved` only through it. A fresh referee settles them one way or the other. It is a referee
job (allowed by the brief); the card is on the parked exact-Dicke route, so it bears on no
goal, and the pull request will say so.

## Method

1. Read the dossier, S37700, S37385, S0030, S3796, S0314 and the effective status of each.
2. A fresh-context subagent referees S37820 against its proof file and those cards, without my
   notes. It writes `referees.md#01-referee-s37820`.
3. Record the verdict; on Correct set `refereed`; on Gap or Wrong follow the protocol.

## Log

- 2026-12-02: claim opened (S37571 was taken by pull request 56 minutes earlier).
- 2026-12-02: all inputs refereed (S37700, S37385, S0030, S3796, S0314). Fresh referee (file 01):
  Correct, three Minor issues (monotonicity wording, S37385 range, $k=1$ case); the card's
  Description was reworded for the first and third. S37820 set to refereed.
