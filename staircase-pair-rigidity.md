# Pair rigidity at odd n: certificate extraction and reduction

2026-08-05. Machine certificate extraction (kill4p cert mode) shows
that for the two-pair diagonal patterns (0, 0, d, d) at n = 5 and
n = 7, for EVERY T3-consistent difference U, the inconsistency
certificate is a single row: the substituted top constraint alone
reduces to 0 = 1. No other constraint participates. This holds for
sparse d and for d = all-ones alike.

## Consequence: the conjecture is one identity

With M2 = M1 + U, M4 = M3 + U and the pair-sum expansion, the top
constraint reads

    C_[n] = sum over nonempty sub-matchings S of U of
            [ det((M1)_{[n]\V(S)}) + det((D_d + M3)_{[n]\V(S)}) ] = 1.

At odd n the first bracket vanishes identically (odd alternating
minors), and the certificate says the second summand is identically
zero as a polynomial in M3. Expanding by matchings and reading off the
coefficient of each monomial m^mu (d is a constant 0/1 vector, so the
unmatched products are coefficients, not monomials), the claim becomes:

**Counting lemma (to prove).** Let n be odd, d != 0, and let U satisfy
the T3 layer: for every triple T, sum over edges e of U inside T of
d_(third vertex of T) = 0. Then for every partial matching mu of [n]:

    N(mu) := #{ S : S a nonempty matching contained in U,
                V(S) disjoint from V(mu),
                [n] \ V(S) \ V(mu) contained in supp(d) }  is even.

(The mu = empty case includes the constant term; targets 0 = 1 then
give the contradiction.)

Checked instances: U = full star at a vertex with d = all-ones at
n = 5: N(empty) = 4, N(one disjoint edge) = 2, N(mu covering the star
center) = 0, all even, matching the machine certificate.

## T3 classification of U (derived earlier, to re-verify in writeup)

Writing Z = supp(d): the triple conditions force (i) no U-edges
outside Z with both endpoints outside... precisely: for p,q outside Z,
u_pq = 0; (ii) each vertex p outside Z is joined to all of Z or none
of it; (iii) U restricted to Z is a cut (complete bipartite) graph.
So U = delta_Z(A) + W1 x Z for some A subset of Z and W1 subset of
the complement. The counting lemma should be provable directly on
this structure by even-multiplicity arguments (sub-matchings of cut
graphs pair up).

## Status

- Certificates: machine-extracted, single-row, at n = 5 (orbits 2, 6)
  and n = 7 (orbit 8), first four T3-consistent U each.
- Remaining for a theorem: (a) hand proof of the T3 classification;
  (b) proof of the counting lemma for the classified U. Both finite
  combinatorics, no computer needed.
- Once proved, the (0,0,d,d) case of "no 4-family at odd n" is a
  theorem for ALL odd n, replacing the per-n computations, and one of
  the three case families of the general no-4-family program closes.

## THEOREM AND PROOF (2026-08-05, same day): pair rigidity holds for all odd n

**Theorem.** Let n be odd and let M1..M4 be symmetric over F2 with
diagonals (0, 0, d, d). Then (M1..M4) is not a 4-family.

**Proof.** d = 0 is immediate: all four matrices are alternating of
odd order, so every det vanishes and C_[n] = 0 != 1. Assume d != 0,
Z = supp(d).

Step 1 (pair substitution). The pair constraints force M2 = M1 + U,
M4 = M3 + U for a common difference graph U (P_e = 0 for this
diagonal pattern). The |T| = 3 constraints become conditions on U
alone: for every triple T = {p,q,r},
u_pq d_r + u_pr d_q + u_qr d_p = 0. (*)

Step 2 (classification of U). (*) forces: (i) triples with one vertex
in Z give u_pq = 0 for p,q outside Z: no U-edges outside Z;
(ii) triples with two vertices in Z give u_pq = u_pr for p outside Z,
q,r in Z: each outside vertex is joined to all of Z or none; write W
for the all-joined ones; (iii) triples inside Z give the triangle
parity condition, so U|_Z is a cut graph delta(A) for some A subset Z
(fix v0 in Z, set f(q) = u_{v0 q}; triangles through v0 give
u_qr = f(q) + f(r), and this is delta({f=1})).

Step 3 (the top constraint is identically zero). By the pair-sum
identity, C_[n] = sum over nonempty sub-matchings S of U of
[det((M1)_{[n]\V(S)}) + det((D_d + M3)_{[n]\V(S)})]. The M1 terms
vanish identically (odd-order alternating). Expanding the M3 terms by
the matchings formula and using that d is a 0/1 constant vector, the
coefficient of the monomial m^mu (mu any partial matching of K_n) is

N(mu) = #{S nonempty matching in U : V(S) disjoint from V(mu),
          [n] \ V(S) \ V(mu) subset of Z}  (mod 2).

Step 4 (counting lemma). Let R = [n] \ V(mu), which has odd size, and
X = R \ Z. If X contains an isolated-in-U vertex (outside Z, not in
W), no qualifying S exists and N(mu) = 0. Otherwise X = W' := W cap R,
and with A' = A cap R, B' = (Z\A) cap R, a = |A'|, b = |B'|,
w = |W'|, a + b + w odd, the count of matchings of
delta(A',B') + W' x (A' u B') covering W' is:

  sum over i of C(a,i) C(b,w-i) w! m(a-i, b-w+i),

where m(a,b) = sum_k C(a,k)C(b,k)k! counts all partial matchings of
K_{a,b}. Three cases:
- w >= 2: every term carries w!, which is even. Count even.
- w = 1 (so a + b even): count = a m(a-1,b) + b m(a,b-1) mod 2.
  Parity fact: m(a,b) is even iff a and b are both odd (induction on
  the recurrence m(a,b) = m(a-1,b) + b m(a-1,b-1): rows with a even
  are all odd, rows with a odd alternate with b). If a,b both even,
  both terms have an even factor. If a,b both odd, both terms are
  1 * odd = 1 and cancel. Count even.
- w = 0 (so a + b odd): X is empty, the empty matching is excluded by
  S != 0, and the count of ALL matchings is m(a,b) with a + b odd,
  hence odd by the parity fact; minus the empty one gives an even
  N(mu).

So every coefficient N(mu) is even, C_[n] is identically 0 as a
polynomial, and the constraint C_[n] = 1 is unsatisfiable. QED.

All three parity facts were verified by brute force (a,b <= 8, and
the full covering count for a,b <= 3, w <= 2). The machine
certificates (single-row: the substituted top constraint alone) are
exactly this proof observed empirically.

**Consequences.** The (0,0,d,d) diagonal case of "no 4-family" is now
a theorem for every odd n: the seven n = 7 orbits killed by kill4p
and the corresponding case of Theorem R5 at n = 5 are subsumed. The
remaining families for a general odd-n no-4-family theorem are the
2-flat diagonal patterns (R5's ten orbits at n = 5; the 23 generic
orbits at n = 7, currently finishing exhaustively on the box).
