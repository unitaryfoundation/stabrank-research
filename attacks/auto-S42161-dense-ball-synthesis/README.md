# auto-S42161: dense-subset relaxation of the ball-cover synthesis question

Agent B (parallel run of five, supervisor session local_f9df6260). Claim opened 2026-12-02 (run 5).
Card ids reserved: S42084 to S42119 (rest of agent B's block S42080-S42119; S42080-S42083 are on
main from pull request 18).

## Card

S42161 (question, input of the refereed reduction S42164 into the goal S41810): is there
$\tau<1.6415$ such that a Hamming-ball cover state on $K$ qubits (nonzero on the ball of radius
$t_K\approx0.1974K$, support at most $2^{\beta K}$) is a sum of $2^{o(K)}$ postselected-Clifford
images of $|T\rangle^{\otimes n_K}$, $n_K\le\tau K+o(K)$? Known: about $4K$ (AND-gadget counting).

## Method

(1) Relaxation: a single state supported inside the ball that is nonzero on an exponentially
dense part of each weight layer suffices, since $2^{o(K)}$ coordinate permutations (Cliffords)
with generic coefficients cover the whole ball without cancellation. (2) Bound the $T$-cost of
such dense-support states: block products, coherent sums over weight profiles, and support
shaping by phase interference, and record what each construction costs per qubit.

## Log

- 2026-12-02 run 5: claim opened.
