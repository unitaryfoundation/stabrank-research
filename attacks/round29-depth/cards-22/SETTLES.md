# Route 22 (round 29): settlements for the coordinator

New cards (ids S1040 to S1059 block; used: S1040 to S1045): S1040 (computation, proved), S1041 (theorem, proved), S1042 (computation, proved), S1043 (computation, proved), S1044 (lemma, proved), S1045 (computation, proved; secondary task, see route file §6). None is refereed; the computations are exact and complete by the slice lemma S0373 (refereed, Lean), but a second agent should re-run or independently check S1040/S1042 before `refereed`.

## S0588 (question): answered YES

- Proposed status: `proved` (answered), `proofs: [attacks/round29-depth/22-A01-four.md]`, Statement untouched.
- History line: `- 2026-10-10 answered yes by round 29 route 22 ([[S1040]]): for n0 = 7 the sieve tower square is the unique 4-term decomposition of t_2 tensor t_2 (complete slice-lemma lift chain from the 11208 decompositions of u' tensor u, [[S1042]]), so e_min = 4 for n0 = 7, and for n0 >= 8 by lossless restriction (S0586); hence A_01(4) >= 4 ([[S1041]]).`
- If the coordinator prefers that questions stay `stated` once answered by a new card, add `superseded_by:` nothing and only the History line; the answer lives in S1040/S1041.

## S0386 (question, two parts): stays `stated`

- History line: `- 2026-10-10 second question advanced by round 29 route 22: A_01(4) >= 4 ([[S1041]]), equal to the best known lower bound of A(4) (S0940); so A_01 = A holds on all known values for M <= 4 (A_01(4) = A(4) iff A(4) = 4). First question (polynomial law) untouched.`

## S0585 (definition): Description is stale

- Its Description says "A_01(4) in [0, A(4)] ... is the first open value (S0588)". Statements are immutable, Description is not: suggested History line `- 2026-10-10 A_01(4) >= 4 by [[S1041]] (round 29 route 22).`

## S0925 and S0627 (conjectures): evidence lines

- S0925: `- 2026-10-10 evidence (round 29 route 22): [[S1040]] the sieve square t_2 tensor t_2 has e_min = 4 = 2 log2 M over all rank-attaining spans (so C >= 2 is forced, not only for one span); [[S1045]] on all 1472 classes of 5-qubit targets [u' tensor u' | b] with chi = 4, every rank-attaining span has e_min(V,t) <= 4 = 2 log2 M (attained for 221 classes) and e_min(t) <= 2.`
- S0627: no change (a single value of M says nothing about the exponent).

## S0181/S0182: optional evidence line

- S0182: `- 2026-10-10 round 29 route 22 ([[S1043]]): for n = 7, 8, 9 the depth-2 decomposition is the unique optimal decomposition.`
