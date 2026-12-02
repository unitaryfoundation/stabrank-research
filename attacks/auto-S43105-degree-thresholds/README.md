# auto-S43105-degree-thresholds: polynomial-degree hypotheses that reach $c_T\ge0.07$

Agent D, run 15, started 2026-12-02. Card ids reserved: S43106 to S43145.

## Card

S43105 (goal): $\chi(T^{\otimes n})\ge2^{7n/100}$ for every $n$. On main its only route is
SA_T (S41673) through S41812. The polynomial core (S42120 rank-extent, S42221 stabilizer
Renyi, S43021 fidelity) reaches S41800, but no card connects it to S43105.

## Method

The three polynomial forms each give an explicit exponent on $T^{\otimes n}$:
- rank-extent of degree $C$ gives $c_T\ge\theta/C$ (S42121(2));
- stabilizer Renyi $\Psi_2$ of degree $C$ gives $c_T\ge\log_2(4/3)/C$ (S42220(1));
- fidelity of degree $D$ gives $c_T\ge\theta/D$ (S4550 and a tensor-power step);

here $\theta=\log_2(4-2\sqrt2)$. So $0.07$ needs fidelity or extent degree at most $3.26$, and
Renyi degree at most $5.93$. I will card the integer thresholds FID_3, SRE_5 and EXT_3, their
reductions to S43105, and EXT_3 implies FID_3. I will also check the known calibrations,
which show that each window is nonempty.

Link to the goals: these are the weakest hypotheses of their forms that reach S43105. Each is
also a positive answer to the corresponding question of the polynomial core, which reaches
S41800.

## Log

- 2026-12-02 run 15: claimed.
