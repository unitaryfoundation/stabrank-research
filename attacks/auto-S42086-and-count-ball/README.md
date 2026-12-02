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

- 2026-12-02: claim opened. Next: S42163 and S42088 statements, then the tree construction.
