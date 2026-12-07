# Referee report on S46980

Referee: fresh independent referee (Claude), 2026-12-07. Not the prover.
Card: `ledger/cards/S46980-restriction-plus-cramer-is-the-local-closure-test.md` (its `## Statement`).
Proof: `attacks/auto-S44741-certificate-height/01-agent-height.md`, Section 0 (Conversion, Threshold, Lemma 0.2) and Section 1 (Proposition 1.1, Corollary 1.2).
Inputs checked: [[S41585]] (refereed), [[S0040]], [[S0001]]; context [[S44740]].

## Summary

All four items of the Statement are proved by the cited sections, and I re-derived each step independently. Lemma 0.2 (minimal witnessing sets are circuits) is correct, including the 2-plane argument; the threshold $K_m$ is well defined with the stated asymptotics; the sup-to-$\ell_2$ conversion and the monotonicity used are correct; and $D_X\le|X|-1$ in item 2 and $D_X\ge K_m$ in item 3 hold. The remarks below concern only an unstated $0^0=1$ convention and the "iff" wording in the title and Description, which is stronger than items 2-3 (the Statement items themselves are phrased correctly).

## Item-by-item checks

**Conversion.** If $\mathrm{dist}(T^{\otimes m},W)\le\delta$, take $g'\in W$ attaining it (finite-dimensional, closed), and $g=2^{m/2}g'\in W$. Then $\|g-\tau_m\|_\infty\le\|g-\tau_m\|_2=2^{m/2}\|g'-T^{\otimes m}\|_2\le2^{m/2}\delta$. Correct. Contrapositive: if every $g\in W$ has sup error $>2^{-m^2+m/2}$ on some set, the minimiser has $\ell_2$ error $>2^{-m^2+m/2}$, so $\mathrm{dist}>2^{-m^2}$ strictly. Correct.

**Threshold $K_m$.** Let $f(K)=K^2(K-1)^{K-1}$ with $0^0=1$, so $f(1)=1$, $f(2)=4$, $f(3)=36$; $f$ is strictly increasing on integers $K\ge1$ and unbounded. For $m\ge1$, $2^{m^2-m/2}\ge\sqrt2>f(1)$, so the set is nonempty and finite, and $K_m$ exists. Maximality gives $f(K_m+1)=(K_m+1)^2K_m^{K_m}\ge2^{m^2-m/2}$. Sanity: $K_1=1$, $K_2=2$.
Asymptotics: $\log_2f(K)=(1+o(1))K\log_2K$, and the same holds for $\log_2f(K+1)$. From $f(K_m)<2^{m^2-m/2}\le f(K_m+1)$ and $K_m\to\infty$ we get $K_m\log_2K_m=(1+o(1))m^2$, hence $\log_2K_m=(2+o(1))\log_2m$ and $K_m=(1+o(1))m^2/(2\log_2m)$. Correct.

**Monotonicity.** Write $h(D)=(D+1)^{-2}D^{-D}$ for integers $D\ge0$ ($0^0=1$). $D^D$ is nondecreasing ($1,1,4,27,\dots$) and $(D+1)^2$ is strictly increasing, so $h$ is strictly decreasing. Note $h(K_m-1)=1/f(K_m)$ and $h(K_m)=1/f(K_m+1)$. Correct.

**Item 1 (Lemma 0.2).** A minimal $X'\subseteq X$ with $z|_{X'}\notin W|_{X'}$ exists ($X$ is finite) and is nonempty, since $W|_\emptyset=\mathbb C^\emptyset$.
- $\dim\mathrm{Rel}(X')=|X'|-D_{X'}$ by rank-nullity: $\mathrm{Rel}(X')$ is the left kernel of the $|X'|\times R$ matrix $(s_i(x))$, which has rank $D_{X'}$.
- $W|_{X'}=\mathrm{Rel}(X')^{\perp_{\rm bil}}$, because the bilinear form on $\mathbb C^{X'}$ is nondegenerate (double annihilator). So some $\lambda\in\mathrm{Rel}(X')$ has $\phi(\lambda)\ne0$.
- Minimality: a $\nu\in\mathrm{Rel}(X')$ with $\nu_y=0$ and $\phi(\nu)\ne0$ would restrict to a relation of $W|_{X'\setminus y}$ that pairs nonzero with $z$, so $z|_{X'\setminus y}\notin W|_{X'\setminus y}$, against minimality. Correct.
- 2-plane: let $S\ni\lambda$ have dimension 2. Since $\lambda_x\ne0$ for every $x$, each $e_x|_S\ne0$ and $\ker e_x|_S$ is a line. That line lies in $\ker\phi|_S$, which is also a line because $\phi(\lambda)\ne0$. So the two kernels are equal and $e_x|_S\in\mathbb C\,\phi|_S$ for all $x\in X'$. A nonzero $\nu\in\ker\phi|_S$ then has every coordinate zero, a contradiction.

Hence $\dim\mathrm{Rel}(X')=1$, i.e. $|X'|=D_{X'}+1$. Correct.

**Item 2.** Suppose $\tau_m\notin V_{K_m}(W)$, with witness $X$, $|X|\le K_m$, $\tau_m|_X\notin W|_X$. Then $W|_X$ is a proper subspace of $\mathbb C^X$, so $D_X\le|X|-1\le K_m-1$. Correct. [[S41585]](2) applies with $D=D_X$ and gives a $\lambda$ supported on at most $D_X+1\le K_m$ points of $X$, with $\max_X|g-\tau_m|\ge h(D_X)\ge h(K_m-1)=1/f(K_m)>2^{-m^2+m/2}$ for every $g\in W$. The conversion then gives $\mathrm{dist}>2^{-m^2}$. Correct, including the case $D_X=0$ (a 1-point certificate with $\|\lambda\|_1=1$).

**Item 3.** Suppose $\tau_m\in V_{K_m}(W)$ and $\tau_m|_X\notin W|_X$. Item 1 gives a circuit $X'\subseteq X$ with $\tau_m|_{X'}\notin W|_{X'}$. Every set of size at most $K_m$ is non-witnessing, so $|X'|>K_m$ and $D_{X'}=|X'|-1\ge K_m$. Restriction $W|_X\to W|_{X'}$ is onto, so $D_X\ge D_{X'}\ge K_m$. Then $2^{-m/2}h(D_X)\le2^{-m/2}h(K_m)=2^{-m/2}/f(K_m+1)\le2^{-m/2}2^{-m^2+m/2}=2^{-m^2}$. The factor $2^{-m/2}$ correctly turns the sup bound on $\tau_m$ into an $\ell_2$ bound on the unit vector (as the S41585 referee notes). Correct.

**Item 4.** If $\mathrm{dist}\le2^{-m^2}$, then $\tau_m\in V_{K_m}(W)$ by item 2. Take a relation $\lambda$ with $|\mathrm{supp}\,\lambda|\le K_m$ and $X=\mathrm{supp}\,\lambda$: then $\tau_m|_X=w|_X$ for some $w=\sum c_is_i\in W$, and $\langle\lambda,\tau_m\rangle=\langle\lambda,w\rangle=\sum_ic_i\langle\lambda,s_i\rangle=0$. Correct. (If $\tau_m\in W$, item 4 is trivially true.)

**Scope.** The Statement claims no more than is proved. Items 2-3 are stated in terms of the bound guaranteed by [[S41585]](2), which is exactly what the proof controls. The uses are appropriate: S41585 carries the mathematics, and S0040/S0001 fix the meaning of approximate rank and stabilizer states.

## Issues

1. (Minor) The Statement defines $K_m$ through $(K-1)^{K-1}$ and item 3 uses $D_X^{-D_X}$, but the convention $0^0=1$ appears only in the proof file. It matters only at $K=1$ or $D_X=0$. Suggest adding it to the Description.
2. (Minor, wording) The title ("certifies a span W iff ...") and the Description ("succeeds precisely when", "exact limit") read the "only if" direction as a statement about every Cramer certificate. Item 3 proves it only for the Hadamard-guaranteed value $(D_X+1)^{-2}D_X^{-D_X}$. An actual cofactor certificate on a circuit can have $\|\lambda\|_1$ far below $(D+1)D^{D/2}$, and then [[S41585]](1) certifies more; Remark 2.5 of the proof file makes the analogous point for full integer certificates. The immutable Statement items are phrased correctly, so this is not a gap. A future Description edit could say "the worst-case Cramer-Hadamard bound".
3. (Cosmetic) Item 1 is stated for an arbitrary $z\in\mathbb C^{\mathbb F_2^m}$ and nothing in it needs stabilizer structure. This is good, since Section 3 of the proof file reuses it.

Verdict: Correct with minor remarks
