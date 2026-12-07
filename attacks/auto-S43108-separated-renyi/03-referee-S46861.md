# Referee report on S46861

Card: `ledger/cards/S46861-separated-induction-...md`
Proof: `attacks/auto-S43108-separated-renyi/01-agent-renyi.md`, Section 1.3 (definitions in Section 0).
Uses: S46860 (statement taken as given, refereed separately). Referee: independent, 2026-12-07.

## Summary

The card is a short and correct combination of S46860(3) with the induction hypothesis. I re-derived every
inequality in the proof of Theorem T. They hold in the right direction, and the choice of $a^*(k)$ is exact.
The Consequence about minimal counterexamples follows directly: at the least failing rank the hypothesis of
Theorem T holds exactly. The statement matches what is proved. I found no gaps. Two optional wording fixes follow.

## Checks

1. *Superadditivity.* For $p=C/3\ge1$ and $s,t\ge0$, $s^p+t^p\le(s+t)^p$ (the function $t^p/t$ is nondecreasing). So
   $\psi_g^{-1/3}+\psi_h^{-1/3}\le A^{1/3}(k_1^p+k_2^p)=A^{1/3}k^p\phi(x)$, and cubing and inverting gives
   $(\psi_g^{-1/3}+\psi_h^{-1/3})^{-3}\ge A^{-1}k^{-C}\phi(x)^{-3}$. This uses $\psi_g\ge A^{-1}\chi(\hat g)^{-C}\ge A^{-1}k_1^{-C}$, which
   needs $1\le\chi(\hat g)\le k_1<k$. That holds because $g\ne0$ and both parts are nonempty (see check 4).
2. *Convexity.* $\phi(x)=(1-x)^p+x^p$ is convex on $[0,1]$ for $p\ge1$. On $[0,\frac12]$ it therefore lies below the chord from
   $\phi(0)=1$ to $\phi(\frac12)=2^{1-p}$, and that chord is $1-2(1-2^{1-p})x=1-c_Cx$. This is the correct direction:
   convex means below the chord. At $x=\frac12$ the bound is an equality. For example $c_5=2(1-2^{-2/3})=0.7401$, as stated.
   $\phi$ is symmetric under $x\mapsto1-x$, so the WLOG $k_2\le k_1$ is harmless.
3. *$\phi^3\le\phi$.* On $[0,\frac12]$, $2^{1-p}\le\phi\le1$ (by convexity and symmetry), so $0<\phi\le1$ and $\phi^3\le\phi$.
   The goal $E\ge\phi^3$, where $E=(1-2^{-\rho})W^4\Lambda_+^4$, therefore follows from $E\ge1-c_Cx$.
4. *Reduction to S46860.* Put $g=\sum_{i\in I}c_is_i$ and $h=\sum_{j\in J}c_js_j$. Each $s_i$ is fixed by every element
   of the common signed group of $\{s_i\}_I$, so $s_i\in\mathcal C_I$ and $g\in\mathcal C_I$. Likewise $h\in\mathcal C_J$. The common
   signed group is an intersection of subgroups that do not contain $-I$, so it is a stabilizer group and the hull is
   a code. S46860(3) applies with $a=\rho$ once $g,h\ne0$ and $\rho\ge1$.
   - $\rho\ge a^*(k)>2\log_2(13/2)>5$, since $c_C<2$.
   - A bipartition with an empty part has hull the whole space ($K=0$), so its pairing rank is $0<a^*$. Both parts
     are therefore nonempty.
   - If $g=0$, then $f=h$ and $\chi(f)\le|J|<k$, so the hypothesis gives $\Psi_2(f)\ge A^{-1}\chi(f)^{-C}\ge A^{-1}k^{-C}$.
     The case $h=0$ is the same.
   - $\chi(\hat g)\le|I|$ because $\hat g$ is a combination of $|I|$ stabilizer states.
   - Here $\psi_g=\Psi_2(\hat g)$. $\Psi_2$ is Clifford invariant and multiplicative under $\otimes$, and $\Psi_2(|0^a\rangle)=1$, so it does
     not matter whether $\psi_g$ is read before or after the Clifford of part 1.
5. *Monotonicity in $\psi$.* The bound of S46860(2) increases in $\psi_g$ and $\psi_h$ in both factors. The proof uses lower
   bounds on $\psi$ in the parallel sum and upper bounds on $\psi^{-1/4}$ in $\Lambda$, so both substitutions are legitimate.
6. *Error estimate.* Put $B=A^{1/4}k^{C/4}\ge1$. Since $\psi\ge A^{-1}k_i^{-C}\ge A^{-1}k^{-C}$, we have $\psi^{-1/4}\le B$ and
   $\Lambda\ge1-2\epsilon B$. Under $\rho\ge a^*$ (check 7), $2\epsilon B<1$, so $\Lambda_+^4\ge(1-2\epsilon B)^4\ge1-8\epsilon B$ by Bernoulli.
   - $W^4\ge(1+\epsilon)^{-4}\ge1-4\epsilon$: the left side is convex in $\epsilon$ and its tangent line at $0$ is $1-4\epsilon$.
   - $1-2^{-\rho}=1-\epsilon^2$.
   - All three factors lie in $[0,1]$, so their product is at least $1-\epsilon^2-4\epsilon-8\epsilon B$.
   - $\epsilon^2+4\epsilon+8\epsilon B\le13\epsilon B$, using $\epsilon\le1\le B$.

   So $E\ge1-13\epsilon B$. The proof's own intermediate factors $1-4\epsilon$ and $1-8\epsilon B$ are also positive, so
   multiplying lower bounds is valid.
7. *Choice of $a^*$.* $2^{-a^*/2}=k^{-(2+C/2)/2}A^{-1/4}(13/c_C)^{-1}=k^{-1-C/4}A^{-1/4}c_C/13$. Hence
   $13\epsilon B\le13\cdot k^{-1-C/4}A^{-1/4}(c_C/13)\cdot A^{1/4}k^{C/4}=c_C/k$. Since $k_2\ge1$, $x\ge1/k$ and $c_C/k\le c_Cx$.
   So $E\ge1-c_Cx\ge\phi\ge\phi^3$, and $\Psi_2(f)\ge A^{-1}k^{-C}$. The constant $A$ is unchanged. (As a side effect $13\epsilon B<1$,
   which check 6 uses.)
8. *Consequence.* Let $k$ be least such that some unit $f$ has $\Psi_2(f)<A^{-1}\chi(f)^{-C}$ with $\chi(f)=k$. By minimality,
   every unit $u$ with $\chi(u)<k$ satisfies the bound. This is exactly the hypothesis of Theorem T, and it holds for
   all qubit numbers. If a length-$k$ decomposition of $f$ had a bipartition with pairing rank $\ge a^*(k)$, Theorem T would
   give $\Psi_2(f)\ge A^{-1}k^{-C}=A^{-1}\chi(f)^{-C}$, a contradiction. Bipartitions with an empty part are trivially tight.
   This proves the Consequence as stated.
9. *Statement against proof.* The hypotheses, the constant $c_C$, the formula $a^*(k)$, the conclusion and the Consequence
   in the card all match Section 1.3. If $\chi(f)<k$, the conclusion is weaker than the hypothesis and still true.

## Problems

None that affect correctness.

## Required fixes

None.

## Optional fixes

- The proof should state explicitly that the bipartition has both parts nonempty, or note that an empty part gives
  pairing rank $0$. Check 4 shows this is automatic.
- The proof should say that $13\epsilon B<1$ makes every factor positive before the lower bounds are multiplied.
- The card's proof sketch cites S46860(1) and (2). The step actually used is S46860(3).

## Novelty

The result is an elementary but clean consequence of S46860: superadditivity plus the chord slack of $t^{C/3}$ absorbs
the far-sum error. I made no literature check. I know of no published lossless induction of this kind for stabilizer
Renyi moments. The underlying mechanism, that the Pauli spectra of far summands are nearly disjoint, is standard.

## Verdict

Verdict: Correct
