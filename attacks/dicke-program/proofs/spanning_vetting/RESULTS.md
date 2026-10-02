# Independent verification of the spanning certificates

Date: 2026-10-01. Verifier: `verify_independent.py` in this directory,
written from the term conventions of Notes 2b and 2c without reusing any
code from `../spanning_certificates/`. Python 3.14 with numpy 2.4.4 (the
`stabrank` virtual environment). Every decision is exact: integer arrays
for the expanded vectors, Python `Fraction` elimination over Q, and an
integer re-check of each spanning identity on all 2^m coordinates.

## What is checked

For each certificate only the fields `n`, `profile`, and `terms` are read.
Each term is expanded to an explicit vector in Z[i]^(2^m) (first block in
the low bits; the choice is immaterial to both tests). Then:

1. Stabilizer test. Support nonempty; all nonzero entries of equal squared
   modulus and with ratio to the first nonzero entry in {1, i, -1, -i};
   the support minus its first point is an F_2-linear subspace (reduced
   echelon basis, size 2^d, every element reconstructed from its pivot
   bits); the normalized phase L(t) in Z_4 on the affine coordinates t
   equals sum_i l_i t_i + 2 sum_{i<j} q_ij t_i t_j mod 4, which is the
   canonical form of Note 0. `negative_controls.py` confirms rejection of
   a cubic phase, an odd mixed Z_4 term, non-affine supports (including
   one of size 4), unequal magnitudes, a non-unit entry, and a Dicke
   state, and acceptance of GHZ, graph, and S-phased states up to a
   Gaussian-integer scalar.
2. Spanning test. The augmented integer matrix [A | D] (columns: the r
   expanded vectors, then delta_{m,0}, ..., delta_{m,m}) is reduced to its
   distinct rows and row-reduced over Q with pivots restricted to the A
   block; a layer is spanned iff no zero-A row has a nonzero entry in its
   column. For complex certificates the system is realified first
   ([A_R, -A_I; A_I, A_R][c_R; c_I] = [D; 0]) and the Q(i)-rank is half
   the Q-rank. The particular solution is then multiplied back on all 2^m
   coordinates in Python integer arithmetic after clearing denominators.
   `negative_controls.py` confirms that dropping any one of the 12
   seven-qubit vectors, duplicating one, or flipping one phase bit of the
   complex seven-qubit certificate breaks spanning.
3. Cross-check only (not part of the verdict): the coefficient matrix
   stored in the certificate also satisfies A C = D exactly.

## Results

Certificates named in Notes 2b and 2c (all real):

| m | r | profile | stabilizer checks | rank over Q | layers spanned | verdict | sha256 of certificate JSON | seconds |
|---|---|---|---|---|---|---|---|---|
| 7 | 12 | (5,2) | 12/12 | 12 | 8/8 | S(7) <= 12 | `275b570ed22dc790ba0b5359686630d5c8996e2c33d26414bc1f39a5e71d69c5` | 0.01 |
| 8 | 15 | (5,3) | 15/15 | 15 | 9/9 | S(8) <= 15 | `5f9e2c3dcf60468eaca5e152ef5e22a748f4e9453fa56723306c0c95215cb223` | 0.01 |
| 9 | 18 | (5,4) | 18/18 | 18 | 10/10 | S(9) <= 18 | `934ce7874efa2addd593fbd1aabbc791f101882c9b90d3a9487636358940f498` | 0.01 |
| 10 | 24 | (5,3,2) | 24/24 | 24 | 11/11 | S(10) <= 24 | `9a11bf98b34b545642395cd10a3451b25d20fd880881c24db48603a23d9281f2` | 0.03 |
| 11 | 36 | (5,5,1) | 36/36 | 36 | 12/12 | S(11) <= 36 | `692003e06c58eda03c1d029c1393f9d50f377eb75b6357f5939972f59681ad5e` | 0.09 |
| 12 | 45 | (5,5,2) | 45/45 | 45 | 13/13 | S(12) <= 45 | `0c0634df0b7a799af4a5d7bade4919d044c0298922e6fe536f1e93687cf05b53` | 0.23 |
| 13 | 54 | (5,5,3) | 54/54 | 54 | 14/14 | S(13) <= 54 | `6a97e35ca9b2eb8cc31a1b04f48a4f8188055f1c956af091714d0b3b1e8dece3` | 0.58 |
| 14 | 81 | (5,5,4) | 81/81 | 81 | 15/15 | S(14) <= 81 | `870596665442c1ca8ed76f3241f7ea2a0cdc703831d9a669c04b1c35be8d1e20` | 1.66 |

Files: `certificate_m{m}_r{r}_real.json` in `../spanning_certificates/`.
In every case rank = r, so no vector is redundant and the bound is the
size of the list. The stored coefficient matrices also pass the exact
identity check in all eight cases.

Other certificate files in the same directory (not needed for the
theorem; verified for completeness):

| file | m | r | field | stabilizer checks | rank | spanning | sha256 |
|---|---|---|---|---|---|---|---|
| `certificate_m7_r12.json` | 7 | 12 | Q(i) | 12/12 | 12 | yes | `7874df64e10895537821142081db7d4285a1cb5b335117d76ab35f594d5c295c` |
| `certificate_m8_r15.json` | 8 | 15 | Q(i) | 15/15 | 15 | yes | `ffa46f6cb54c9bab5eff51fdfa0c793513cc9dd0418189d6d5a326c6a07d5421` |
| `certificate_m13_r58_real.json` | 13 | 58 | Q | 58/58 | 58 | yes | `f292d44329ed26920e82fc1b071fa8392cbed4eacd18d4f03cb0c214ffc09f60` |
| `certificate_m14_r85_real.json` | 14 | 85 | Q | 85/85 | 85 | yes | `c0b71907b9654901de4e41361fd99885ed81ebe26f848ddb5df24561c5e7b003` |

## Agreement with the certificate author's scripts

`verify.py` (with the supplied coefficients and with `--recompute`) was
run on all twelve files, and `audit.py` on its built-in targets (m = 7
and 8), in a scratch copy of the directory so that nothing under
`../spanning_certificates/` was written. Every run reports
`all_vectors_stabilizer: true`, `all_dicke_layers_spanned: true`, and
`column_rank` equal to the vector count; the counts of distinct amplitude
rows (14, 18, 22, 34, 48, 64, 80, 144) coincide with the distinct-row
counts of the independent verifier. No discrepancy with the claims of
Notes 2b and 2c was found.

## Consequences (checked in `exponent_constants.py`, mpmath, 50 digits)

Ratios log2(S(m))/m, exact for m <= 6 (Note 2) and from the certified
upper bounds for 7 <= m <= 14:

| m | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| ratio | 0.5000 | 0.5121 | 0.4884 | 0.4633 | 0.4585 | 0.4700 | 0.4577 | 0.4427 | 0.4528 |

The minimum is at m = 13: beta = log2(54)/13 = 0.44268365401257450...,
so c_sym <= beta. Layer constants: with s = 13q, S(s) <= 54^q = 2^{beta s}
and binom(s,k) >= 2^{s H(k/s)}/(s+1), the exponent per unit of k is
g(sigma) = sigma H(1/sigma) - beta sigma with sigma = s/k. Its derivative
log2(sigma/(sigma - 1)) - beta vanishes only at
sigma_0 = 2^beta/(2^beta - 1) = 3.78450555414..., g is concave there
(g''(sigma_0) = -0.1369), and g(sigma_0) = -log2(2^beta - 1) =
-log2(54^{1/13} - 1) = 1.4774211703249318..., in agreement with the value
quoted in Note 2c (derived, not taken from that note). A scan of g on
(1, 200] in steps of 10^-3 found no larger value, and the exact minimum
over multiples of 13 of 54^{s/13}/binom(s,k) has
-log2(min)/k = 1.198, 1.313, 1.398, 1.433, 1.453, 1.464 at k = 10, 20,
50, 100, 200, 400, with residual log2(min) + gamma k between 2.8 and 5.5
(of order log2 k), consistent with 2^{-gamma k + O(log k)}. For
comparison, S(6) = 8 gives 1.2716 (Note 6d) and S(8) <= 15 gives 1.3117.

Uniform constant: for n = 13q + t with 0 <= t <= 12, S(n) <= 54^q S(t)
and max_t S(t) 54^{-t/13} = 3 x 54^{-2/13} = 1.6240... (attained at
t = 2), so every symmetric n-qubit vector has stabilizer rank at most
1.625 x 54^{n/13}.

## Best bound b(k) on the layer constants (`best_bound_bk.py`)

Exact rational recomputation of the bound b(k) of Note 6g. Spanning
atoms use Sbar(s), the least of S_0(s) for s <= 14 (S(1..6) exact,
S(7..14) the certified bounds above), the lifts 3^a Sbar(s - 4a) of
Note 2e (S(5a+q) <= 3^a S(a+q)), and the products Sbar(t) Sbar(s - t);
tile atoms 1/2, 3/16, 1/12; complete-layer atoms with s <= 8; spanning
atoms over k <= s <= 1301 (sufficient for k <= 300, see the docstring).
Output: `best_bound_bk.json`.

* Sbar(s) >= c 3^(s/4) with c = 2 x 3^(-1/4) = 1.5197 for every s, with
  equality exactly when s = 1 mod 4, where Sbar(s) = 6 x 3^((s-5)/4);
  the lift also gives Sbar(14) = 3 Sbar(10) = 72 < 81.
* b(k) equals the tile product ((3/16)^(k/2) for even k,
  (1/12)(3/16)^((k-3)/2) for odd k >= 3) exactly for 1 <= k <= 6.
* From k = 7 to k = 300, b(k) is a single spanning atom with s = 1 mod 4:
  s = 4k + 1 for 7 <= k <= 21, then 93, 97, 101 (k = 22, 23, 24),
  209 (k = 50), 417 (100), 625 (150), 833 (200), 1041 (250), 1249 (300).
  No product involving a spanning atom is ever minimal.
* Crossover: at k = 6 the tile product 6.592e-3 beats the best spanning
  atom 8.233e-3 (s = 25); at k = 7 the spanning atom 2.802e-3 (s = 29)
  beats the tile product 2.930e-3. Previously the crossover was at
  k = 63 (S(6) = 8 only) and at k = 11 (Note 2d values).
* Rates -log2 b(k)/k: 1.2075 at k = 2, 4, 6; 1.2113 (k = 7), 1.3213 (10),
  1.4663 (20), 1.5705 (50), 1.6111 (100), 1.6339 (200), 1.6422 (300),
  tending to gamma = -log2(3^(1/4) - 1) = 1.6617.

## Reproduce

    VENV=/Users/vincent.russo/Projects/genesis/stabrank/.venv/bin/python
    cd proofs/spanning_vetting
    $VENV verify_independent.py ../spanning_certificates/certificate_m*_real.json
    $VENV negative_controls.py
    $VENV exponent_constants.py
    $VENV best_bound_bk.py
