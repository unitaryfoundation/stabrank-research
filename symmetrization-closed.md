# The symmetrization lower bound caps at n+1 (route closed, 2026-08-09)

## The route

Proposition 4.1 of paper/frank3-note.tex says the permutation-invariant part
of the dictionary spans exactly the functions of |z| mod 4, so F_n =
omega_8^{|z|} (period 8) has no invariant decomposition for n >= 4. That
suggests a lower-bound mechanism: average a decomposition over Hamming-weight
slices and argue in the small invariant space.

Concretely, for t in D_n define the profile p_t in C^{n+1} by

    p_t(w) = mean of t(z) over { z : |z| = w }.

Averaging F_n = sum_i c_i t_i over each slice gives f_n = sum_i c_i p_{t_i},
where f_n(w) = omega_8^w. So frank_3(F_n) >= rho(n), the least N with f_n in
the span of N profiles with all coefficients nonzero.

## Why it cannot give more than a linear bound

Profiles live in C^{n+1}. Let V = span{ p_t : t in D_n } <= C^{n+1}. Since a
decomposition of F_n exists, f_n lies in V. Choose a basis of V consisting of
profiles; it has dim V <= n+1 elements, f_n is in its span, and discarding the
terms with zero coefficient leaves an all-nonzero representation. Hence

    rho(n) <= dim V <= n + 1

for every n. No symmetrization argument of this shape can prove a superlinear
lower bound on frank_3, let alone a quasi-polynomial one.

## It is not even tight at the values we know

machine/prof.py enumerates the dictionary and computes rho exactly:

    n = 3: |D| = 512,   distinct profiles = 96,  dim V = 4,  rho = 3   (frank_3 = 4)
    n = 4: |D| = 16384, distinct profiles = 645, dim V = 5,  rho = 3   (frank_3 = 6)

So rho is already strictly below the true value at both n where the true value
is known, and it does not even grow between them. The projection destroys
essentially all of the information that makes frank_3 large.

## Status

CLOSED. The invariant-subspace proposition remains valuable as structure (it
explains why frank_3 = n+1 stops at n = 3), but it is not the seed of a lower
bound. Any superlinear bound must use information that survives outside the
(n+1)-dimensional symmetric sector.
