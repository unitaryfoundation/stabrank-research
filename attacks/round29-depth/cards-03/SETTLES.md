# Route 03 (round 29): existing cards settled

All by the two-strand chains, Theorem 3.2 of `attacks/round29-depth/03-catch-up.md` (card S0663, proved, not yet refereed) and the exact computation S0668 (independent of the proof). Suggested status changes and History lines (Statements untouched):

| card | new status | History line |
|---|---|---|
| S0426 ($A(M)\le2\log_2M$) | refuted | 2026-10-10 refuted in round 29 route 03: $A(14)\ge8>2\log_214$ (exact, S0668; general $A(M)\ge M/2-1$, S0664). |
| S0132 ($a_{\max}\le C\log_2M$) | refuted | 2026-10-10 refuted in round 29 route 03: $A(M)\ge M/2-1$ (S0664). |
| S0157 (universal log exchange law) | refuted | 2026-10-10 refuted in round 29 route 03: integral $t$ with $\chi(t)=4L+2$, $e^{\min}(t)=2L+2$ (S0665 via S0381). |
| S0156 (universal law $C\chi^\theta$, $\theta<3/10$) | refuted | 2026-10-10 refuted in round 29 route 03: S0665. |
| S0388 ($K\le3$ lattice lemma) | refuted | 2026-10-10 refuted in round 29 route 03: multiplicity-$3$ spans with $a_{\max}=2L+2$ for every $L$ (S0666). |

History-only notes (no status change):

- S0562 (sign chains): 2026-10-10 the round-28 "catch-up" is explained (S0660: level-$0$ reset under an $\epsilon$-matching $q_0$, plus lack of room in $\mathbb F_2^5$); two-strand chains keep the full presented depth $2(L+1)$ (S0663); room-law conjecture S0669.
- S0106 (growth of $A(M)$): 2026-10-10 now $M/2-1\le A(M)\le M\log_2M$ (S0664).
- S0384 / S0382 (equivalences with $A(M)\le2\log_2M$ and the universal laws): the conjectural side of each equivalence is now false; the coordinator should check whether any card states the exchange-stable tower law as a conjecture and refute it through S0384.
- S0131 (rigid spans log-shallow): untouched; two-strand spans are not rigid ($6L>4L+2$ rays for $L\ge2$). Worth a targeted attack now.
- S0585 to S0588, S0386, S0587, S0112: untouched (targets here are not $0/1$ rank-attaining); new question S0670.
- The brief's dichotomy (round 29 route 01, item (c)): its second horn holds unconditionally (S0667), so the qubit-form route is closed.
