# Round 28: the growth of A(M), from both sides

2026-10-06 to 2026-10-07, on `main`. Brief: `00-brief.md`. Report: `REPORT.md`. Three route agents in wave 1, three referees in wave 2. Compute on the brev box `stabrank-r28` (32 cores) and the laptop; box logs in `data/`, laptop logs in `logs/`; scripts `scripts/r28_NN_*.py`.

| # | file | route | outcome | cards |
|---|---|---|---|---|
| 01 | `01-adversary.md` | beat $2\log_2M$ | S0426 not refuted; mechanisms closed (products, sums, atom-cutting adjunctions), thin patterns collapse on realisation; compact $A(4)=4$ witness on 4 qubits | S0540 to S0546 |
| 02 | `02-bounds.md` | bounds on $A(M)$ | sign chains: $A(6)\ge4$, $A(12)\ge6$ with multiplicity 3; S0388's $C=2$ refuted, $C\ge6$; $a_{\max}$ not bounded by rigid sub-spans; $\mu_4$, $M=5$ not settled | S0560 to S0565 |
| 03 | `03-target-relative.md` | the 0/1 lever | $\chi(u\otimes u)=4$: S0134 yes at $m=2$, sieve tower square rank-attaining; $A_{01}(3)=A(3)=2$; 0/1 targets on $\le4$ qubits classified; reduction S0587 | S0580 to S0589 |
| 04 | `04-referee-r25-02.md` | referee of round 25 route 02 | 9 Correct; S0128, S0129 deprecated (corrected S0500, S0501) | S0500, S0501 |
| 05 | `05-referee-r25-04.md` | referee of round 25 route 04 | 10 Correct (3 after fixes); S0167 deprecated (S0481); S0174 gap, repaired as S0480 | S0480, S0481 |
| 06 | `06-referee-r28.md` | referee of round 28 routes 02 and 03 | all 12 Correct, independent recomputation | none used |
