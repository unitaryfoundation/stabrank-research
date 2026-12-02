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

- 2026-12-02 run 5: claim opened (pull request 37); overlap check after opening: none.
- Cards S42084-S42088 (next free id S42089):
  - S42084 (question DENSE): ball-supported states, each layer filled up to $2^{-\varepsilon K}$,
    from $\tau K$ copies of $T$ with $0.02298134-\varepsilon>0.014\tau$.
  - S42085 (reduction S42084 -> S41810, proved, `01-dense-relaxation.md`): covering by
    coordinate permutations with generic coefficients, then S42163.
  - S42086 (question AND): a nondeterministic XOR-AND circuit (free XOR, free postselected
    conjunction, free existential inputs) with fewer than $0.410381K$ products accepting a dense
    subset of the ball.
  - S42087 (reduction S42086 -> S42084, proved, `02-positive-model.md`): AND state from four
    $T$ by the phase $\omega^{y+(y\oplus a\oplus b)-(y\oplus a)-(y\oplus b)}$, re-derived.
  - S42088 (proposition, proved, `02-positive-model.md`): affine sets in $B(K,r)$ have
    dimension at most $r$; $m$ products accept at most $3^m2^r$ points of the ball; hence
    $a\ge0.327614$. The window $[0.3276,0.4104)$ is open.
- Numbers: `constants.py` (run through `scripts/run_capped.py --gib 2`).
- Literature (web, 2026-12-02): nothing on nondeterministic multiplicative complexity or on
  ball-supported state preparation. Adjacent: exact W-state $T$-count $s-1$ (cited in
  arXiv:2608.00414), sparse-state $T$-count (2608.00414, 2607.28260), Gosset-Kothari-Wu
  2411.04790.
- Two fresh referees started on S42085, S42087, S42088 (files 03 and 04).
- Referees A and B: Correct on all three, independently; S42085, S42087, S42088 set to refereed.
  Shared remark: the $o(K)$ terms of S42084 are uniform in $w$, and $n_K$ can be taken
  independent of $w$ by padding (monotonicity of $\chi(T^{\otimes n})$). Not acted on further.
- Result: the classical question S42086 now reaches the goal S41810 through refereed reductions
  only (S42087, S42085). Open: the window $0.3276\le a<0.4104$ for AND counts, and S42084 in
  the full $T$ model (cancellation is not covered by the counting bound).
