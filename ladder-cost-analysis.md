# Cost analysis: where the restriction ladder stops

2026-08-08. Measured, not estimated, after the F_4 rung closed.

## Measured costs of the current (F_5) rung

Stage 2 (compatibility sweep, 46,058 anchors x 16^6 lifts): ~48M
surviving supports projected, ~36 h wall on 14 workers. Stage 2b:
numeric residual prefilter costs 28 us/candidate = 0.4 core-hours for
all 48M (trivial); exact confirmation costs 73 ms/candidate, so only
the numeric survivors are exactly solved. The F_4 6-term census is
therefore REACHABLE: roughly two more days of box time.

## Why the NEXT rung is not reachable

frank_3(F_5) >= 7 by the same template needs, for each 6-term
decomposition of F_4 (census size C), the lifts to n = 5: each term
gains one d-bit and four q-edges, so 2^5 = 32 lifts per term and
32^6 ~ 1.07e9 lifts per anchor. Total C x 1.07e9. Even the optimistic
C ~ 1e4 gives ~1e13 filter operations, ~10^4 core-hours at the
measured vectorized rate, and C is more likely 1e5-1e6. The
compatibility filter also weakens as n grows (more coordinates to
restrict, but exponentially more lifts per anchor), so the survivor
count grows faster than the anchor count shrinks.

Scaling law: cost of rung n ~ C(n-1) x 2^{(n+ n(n-1)/2 - (n-1) -
(n-1)(n-2)/2)} = C(n-1) x 2^n, with C growing empirically by ~10^2 to
10^4 per rung. The template is a DECISION PROCEDURE for small n, not
an engine for a general growth theorem.

## Consequence for the program

The two rungs it closed (frank_3(F_4) >= 5, then = 6) are the
template's reach. A general lower bound must come from the structure
that the census REVEALS, not from iterating the census. Accordingly
the F_4 6-term census is being finished for its value as the complete
empirical object (all minimal decompositions of F_4), which is the
input to guessing and proving the general statement, not as a step
toward F_5.

## First structural signal from the partial data

Mining 683,770 compatibility survivors (necessary conditions, since
the true census is a subset): 83.9% have all d-vectors in
{0000, 1111}, and the d-multiset distribution is dominated by the
balanced patterns (0,0,0,15,15,15) at 43% and (0,0,0,0,15,15) at
32%. 619 distinct d-multisets occur, so d-rigidity is a strong
tendency but not a theorem at 6 terms. If the exact census turns out
d-rigid (the compatibility filter is only necessary; exactness may
kill the 16% exotic ones), that is the structural statement to try to
prove directly, and it would be the first candidate for an inductive
invariant that does not require enumeration.
