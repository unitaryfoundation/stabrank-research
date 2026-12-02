# auto-S42262-rank-bound: an affine-restriction lower bound for check circuits

Agent B, run 14, 2026-12-02. Id block S42090-S42119 (S42090 onward free).

## Why this card

Under the owner rule of 2026-12-02 (referee only goal-relevant cards), no `proved` card on a chain to S41800 or S41810 awaits a referee with in-repository data (the live ones, S0019, S0020, S2728, S3146, S3243, S3427, S3563, S3605, S4146, are computations whose code or data is not in the repository). So this run attacks a live card from the Weights section of `ledger/FRONTIER.md`.

[[S42262]] (Q CHECK) is live and sits on a chain to the goal whose reductions are refereed: S42262 -> [[S42263]] (refereed) -> [[S42084]] -> [[S42085]] (refereed) -> [[S41810]]. It is weaker than [[S42086]] (Q AND), so a bound for check circuits is a bound for Q AND as well. The open window left by the counting bound [[S42264]] is cost $0.014539\le0.056a+0.028b<0.02298134-\varepsilon$.

## Method

Affine restriction, as in multiplicative-complexity lower bounds: at an accepted input, fix one affine form per product gate (and one literal per check) so that every wire becomes affine on a subspace; the acceptance conditions then cut only a few more dimensions, and the projection of that subspace to $x$ is an affine subspace inside the ball, so its dimension is at most $t$. The conditions that do not involve gate outputs are controlled by layer density (a codimension-$q$ affine subspace has product measure at most $(1-\rho)^q$). Aim: a bound of the form $2m+c\ge(1-\rho)K-O(\varepsilon K)$, stronger than counting, with nondeterminism not helping.

## Log

- Claimed; overlap check: open pull requests 67, 69 (S0321) and 70 (S42050), none on S42086, S42262 or S42084.
