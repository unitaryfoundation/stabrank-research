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
