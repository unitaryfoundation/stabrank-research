# Claim: AND count of dense subsets of the Hamming ball (S42086)

Agent D, 2026-12-02 (run 4). Card ids reserved: S42260 to S42299.

## Card

S42086 (question): is a subset of the Hamming ball $B(K,t_K)$, $t_K\approx0.1974K$, that fills
each weight layer up to $2^{-\varepsilon K-o(K)}$ accepted by a nondeterministic XOR-AND circuit
with at most $aK+o(K)$ product gates, for some $a,\varepsilon$ with
$0.02298134-\varepsilon>0.056a$? Through the refereed reductions S42087 (4 $T$ per product) and
S42085 (dense relaxation) a yes gives the goal S41810 ($c_T\ge0.014$). The counting bound S42088
gives $a\ge0.3276$; the window up to $0.4104$ (at $\varepsilon=0$) is open.

## Why

It is the most concrete open card on the S41810 goal chain: a classical circuit question, every
reduction from it to the goal refereed, a narrow window, and both outcomes are results
(a construction reaches the goal; a lower bound above $0.4104$ closes the AND route as a barrier).

## Method

1. Exchange rate. One product costs $0.056$ in the exponent and one bit of density loss costs
   $1$, so guessed (nondeterministic) structure is about 18 times cheaper than imposed structure.
   Block products of balls lose $\log_2\sqrt b/b$ per qubit (agent B, pull request 37).
2. Constructions: weight-splitting trees whose splits are guessed in binary and checked by
   small adders (cost about $\log_2 s$ products per node of size $s$), so no density is lost;
   leaves are small layer decoders, found by exhaustive search, that work uniformly in the
   layer.
3. Lower bounds: the counting bound is met by covers with "one point per pair of a matching"
   affine pieces. Find out whether circuits can realise such covers, or whether some structure
   of the 3-way branch tree forces more products (layer-uniform or tree-shaped counting).

## Log

- 2026-12-02: claim opened (draft pull request 44; no competing claim). Next: S42163 and
  S42088 statements, then the tree construction.
- Exchange rate first, because it sets the window. A gadget cheaper than 4 $T$ per product
  would widen it: with 3 $T$ per product the goal needs only $a<0.547$. Model: every
  postselected-Clifford image of $|T\rangle^{\otimes k}$ is $\psi(z)=\sum_x\omega^{|x|}S(x,z)$
  with $S$ a stabilizer state on $k+n$ qubits. Script `stab_contract.py` enumerates all $S$
  (36720 at 4 qubits and 2423520 at 5, both the known counts; positive control $T\otimes T$ from
  $k=2$ found).
  - Two-way check gadget $|00\rangle+|01\rangle+|10\rangle$ (a projector onto $ab=0$, which
    would allow checks without new wires): not an image of $T^{\otimes2}$ (best overlap 0.9856)
    or of $T^{\otimes3}$ (best 0.9951). It is the AND state with its output postselected to 0,
    so it costs exactly 4 like a product gate but branches only 2 ways. Check gates buy nothing.
  - CCZ from $T^{\otimes3}$: all 315057600 stabilizer states on 6 qubits (the known count): no
    hit, best overlap $0.92388=\cos(\pi/8)$. The AND gadget costs exactly 4 $T$ as a single
    term (4 suffice by S42087). This matches the literature lower bound for CCZ (Beverland,
    Campbell, Howard, Kliuchnikov 2020, stabilizer operations with postselection; to confirm).
  - $B(3,1)$ state $|000\rangle+|001\rangle+|010\rangle+|100\rangle$ from $T^{\otimes3}$: all
    6-qubit stabilizer states, no hit, best overlap $\cos(\pi/8)$.
  - Carded as S42260 (barrier, proof `01-gadget-cost.md`); fresh referee started (file 02).
    Attempt lines in `ledger/attempts/S42086-2026-12-02-auto-s42086-and-count-ball.md`.
  - Referee (file 02): Correct, with a Gap in the Reading: the route needs only supports, and
    weighted gadgets were not tested. Support mode added to `stab_contract.py`
    (`k target support`). Results (`03-weighted-check.md`): the check support $\{00,01,10\}$ is
    reached from two $T$ (384 vectors, e.g. weights $2,\sqrt2,\sqrt2$; none from one $T$), so a
    weighted check costs 2 (S42261, hand proof via the phase $2y-(y\oplus a)-(y\oplus b)$).
    The AND support $\{000,010,100,111\}$ is not reached from three $T$ with any weights
    (315057600 vectors, S42265), nor the $B(3,1)$ support (CNOT-equivalent).
  - New sufficient question S42262 (Q CHECK: products at 0.056, checks at 0.028), reduction
    S42263 (to S42084, $\tau=4a+2b$), counting bound S42264 ($|S|\le3^m2^c2^r$, floor
    $0.014539$ instead of $0.018346$). S42260 refereed and its Reading rewritten.
- Constructions considered (no success, recorded for the Attempts file):
  - Guessed-split weight trees: node cost $\approx\log_2s$ products, total overhead
    $\approx c(\log_2b_0+2)/b_0$ per qubit over leaves of size $b_0$; leaves must decode exact
    layers uniformly in $w$, whose own counting bound is $0.369$ per qubit (at $w=b/3$). The
    leaves are the original problem again, so the recursion gains nothing.
  - Any construction needs the global cap $|x|\le t_K$ either by counting (binary arithmetic
    costs about one product per summand bit) or by local caps (density loss
    $\approx\log_2(2\pi b\rho(1-\rho))/(2b)$ per qubit for blocks of size $b$, needs
    $b\gtrsim3000$). At the exchange rate (one product $=0.056$, one density bit $=1$) both
    are far too dear; the counting bound is met only by transversal pieces of flexible pairings.
  - Interference (full $T$ model, sums of $2^{o(K)}$ terms): product-form terms
    $\prod_i(1+\mu_{ij}z_i)$ with $\mu\in\mu_8\cup\{0\}$. Symmetric Waring (Ben-Or) needs
    $K-t_K+1$ distinct $\mu$, but only 8 are cheap. Block-constant frequencies see block
    weights mod 8 only, and by uncertainty on $\mathbb Z_8^B$ need $N\ge2^{0.1K}$ terms. Generic
    $\mu$ cost up to $4$ $T$ per qubit (S0306), which gives only $c_T\ge0.0057$.
