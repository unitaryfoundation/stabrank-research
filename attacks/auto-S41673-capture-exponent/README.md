# Claim: the capture exponent of T powers, and polynomial capture (S41673, weak form)

Agent D, 2026-12-02 (run 12). Card ids reserved: S42940 to S42979.

## Card and link to the goals

S41673 (SA_T, live; refereed chains S41671 to S41800 and S41812 to S41810) asks for
$\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every stabilizer span $W$. Write
$f^*(d)=\sup_n\sup_{\dim W=d}\mathrm{cap}_W(T^{\otimes n})/F^n$ (as in S42900, PR 87). SA_T is
$f^*(d)\le d$.

The weak form attacked here is polynomial capture, CAP_poly: $f^*(d)\le Ad^C$.

Hypothesis, to be proved and carded:
- CAP_poly implies TE (S41583), hence S41800 through the refereed S41584.
- CAP_poly with $C\le16$ implies S41810, since $\beta/16=0.01428>0.014$ with
  $\beta=\log_2(1/F)$.
- S42122 (rank-extent of degree 16) implies CAP_poly with $C=16$, and S42120 implies CAP_poly.

So CAP_16 would be a $T$-specific hypothesis, weaker than both SA_T and S42122, that reaches
both goals.

## Method

1. Tensor-power trick, which is $T$-specific. Capture of $T^{\otimes n}$ is exactly multiplicative
   on tensor products of spans, so $f^*$ is supermultiplicative and nondecreasing. Hence a bound
   $f^*(d)\le Ad^C$ improves to $f^*(d)\le d^C$, and the capture exponent
   $a^*=\sup_{d\ge2}\log f^*(d)/\log d$ is the least admissible $C$. (Extent is not known to be
   multiplicative, so this step has no analogue for $\mathcal S_{\rm opt}$.)
2. Derive $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)^{1/a^*}2^{\beta m/a^*}$ for every $\delta<1$.
   From this get TE, S41800, and, for $a^*\le16$, S41810.
3. Card the conjecture CAP_poly and CAP_16, the structure theorem, and the reductions. Then a fresh
   referee.

## Log

- 2026-12-02: claim opened.
