# auto-S43822-product-in-span-bases

Agent B, claim on S43822 (Q IN-SPAN), restricted to product lists. Opened 2026-12-03 (run 47). Reserved ids S44900-S44939, above PR 152's block S44860-S44899.

## Card and why

IN-SPAN asks: does every span $V$ of $k$ stabilizer states contain a basis of stabilizer states with Gram $\lambda_{\min}\ge A^{-1}k^{-C}$, independent of $n$? It reaches the goal S41800 through S43823 → S42120 → S41811 and through S44542 (IN-SPAN ⇒ IN-FID, S44540) and S44541 (IN-FID ⇒ S42120).

What is known for product lists (one qubit per factor, all on main):
- Two rays per qubit (S44380), or linearly independent letters per block (S44460, S44820 in PR 151): the list itself is a polynomial basis. Word lists over pairs with overlap at most 1/2 have $\lambda_{\min}\ge1/k$ (S44660).
- With three or more rays on a qubit, the list can have $\lambda_{\min}\le1/(2^k-1)$ (S44580), but the span still has a good in-span product basis there (the $f_j$).
- PR 151 reports that the open case of HF for products is "a dominant letter together with a dependent third letter". S44100 gives quasi-polynomial superspace frames, which are not in-span.

So the open case is: product stabilizer lists with three or more rays on some qubits, where an in-span basis must be chosen.

## Target

**Product IN-SPAN.** Every span $V$ of $k$ product stabilizer states on $n$ qubits contains a basis of product stabilizer states with $\lambda_{\min}\ge k^{-C}$, with $C$ absolute.

Hypothesis for the goal: this is the product case of IN-SPAN. Through the chains above, a general proof would give polynomial rank-extent (S42120). The product case is the first one where sublists fail.

## Method

1. Exact search at small $n$: list every product stabilizer state in $V$ ($6^n$ candidates), choose an in-span basis greedily, and compare its $\lambda_{\min}$ with the list's. Look for spans whose in-span product states are all ill-conditioned. Such a span would refute product IN-SPAN.
2. Theory: per qubit, fix two letters and expand the third. Row-reduce qubit by qubit to show that $V$ is spanned by in-span two-letter words, or by words over a pair chosen per branch. Then apply S44660 or S44380.

## Log

- Run 47: claim opened (PR 153); overlap check clean.
  - `inspan_search.py` (annealing over lists, greedy in-span product basis).
  - Sanity run at $n=3$: for $k=3,4$ the worst spans found contain **no** product stabilizer state outside the list. So on these spans the in-span product basis is the list, with $\log_2(1/\lambda)=1.77, 2.47$.
  - Caveat: IN-SPAN allows entangled stabilizer states in the span too. The search sees only product ones, so it can only suggest a counterexample, and any candidate must be rechecked against all stabilizer states.
  - $n=4$, product states only. For $k=3..10$, the worst list $\log_2(1/\lambda)$ is $1.77, 2.63, 3.16, 4.19, 4.13, 4.67, 5.74, 7.15$, and the spans contain at most one extra product state.
  - **But** `check_closed.py` on the $k=10$ span finds **36** stabilizer states once entangled ones count. A greedy basis among them has $\log_2(1/\lambda)=2.94$. So entangled in-span states rescue it, and the product-only search misleads. The greedy score is now also floored by the list's own $\lambda$.
  - Reframe: the hard core is **closed** lists (S43820/S44220: every stabilizer state in the span is a list element). IN-SPAN implies that closed lists have $\lambda\ge A^{-1}k^{-C}$, and an ill-conditioned closed list would refute IN-SPAN. By S43821, closed lists have every pair at $D\ge3$, so overlaps are at most $2^{-3/2}$.
  - All stabilizer states at $n=3$. The greedy in-span best $\log_2(1/\lambda)$ for $k=3..7$ is $1.77, 2.69, 3.26, 3.58, 4.29$. None of the worst spans was closed (6, 7, 10, 9 and 17 in-span states), and $k=8$ is the whole space.
  - Closed lists, all stabilizer states, $n=4$. The best $\log_2(1/\lambda)$ for $k=3..15$ is $1.66, 2.13, 2.57, 3.32, 4.07, 4.52, 4.98, 5.22, 5.82, 7.75, 8.08, 8.90, 9.97$, already above $\log_2k$ from $k=6$ on. A longer run at $k=15$ found only $9.76$.
  - **Result: `README.md#01-exponent-barrier`, card S44900.** With tensor powers (S44220(2)), the $k=15$ closed witness (`witness-k15.txt`, `verify_witness.py`, `verify-k15.log`) forces the IN-SPAN exponent $C\ge2.55$ and the IN-FID exponent $C\ge3.46$, up from $C\ge1$. Neither in-span route can then give rank-extent of degree 3 (EXT_3, S43110). Referee launched.
  - Test: is $\log_2(1/\lambda)\le\log_2k+O(1)$ on closed lists (the stars of S44220(4) give $7/(8+d)$)? If so, conjecture CLOSED$_1$: closed lists have $\lambda_{\min}\ge c/k$.
  - Tensor powers of closed lists are closed with $\lambda$ multiplicative (S44220(2)). So any closed list $L$ forces the IN-SPAN exponent to satisfy $C\ge\log(1/\lambda(L))/\log|L|$, and a refutation needs a non-tensor family.

# 01-exponent-barrier

## 01 Exponent barrier: closed ill-conditioned lists force large IN-SPAN and IN-FID exponents

**Setting.** A list $L=(\phi_1,\dots,\phi_k)$ of unit stabilizer states is *closed* (S43820, S44220) if every stabilizer state in its span $W$ is a scalar multiple of some $\phi_i$. Let $\Phi$ be the matrix with columns $\phi_i$, $G=\Phi^*\Phi$ the Gram matrix, and for $u\in\mathbb C^k$ with $|u_i|=1$ put $R(u)=u^*G^{-1}u$.

**Lemma 1 (closed lists).** Let $L$ be linearly independent and closed. Then:
- (a) every basis of $W$ made of unit stabilizer states lying in $W$ is $(\omega_i\phi_{\pi(i)})$ for a permutation $\pi$ and unimodular $\omega_i$, so its Gram matrix has the same eigenvalues as $G$;
- (b) for every $u$ with $|u_i|=1$, the unit vector $v=\Phi G^{-1}u/\sqrt{R(u)}$ lies in $W$ and has $|\langle s|v\rangle|^2\le1/R(u)$ for every unit stabilizer state $s$ in $W$, with equality for $s=\phi_i$.

*Proof.*
- (a) A basis has $k=\dim W$ elements. Each is a scalar multiple of some $\phi_i$ by closedness, and two of them cannot be multiples of the same $\phi_i$. The Gram matrix of $(\omega_i\phi_{\pi(i)})$ is $D^*P^TGPD$ with $P$ a permutation matrix and $D$ a unitary diagonal, which is unitarily similar to $G$.
- (b) $\|\Phi G^{-1}u\|^2=u^*G^{-1}GG^{-1}u=R(u)$, so $v$ is a unit vector. Moreover $\langle\phi_i|v\rangle=(\Phi^*\Phi G^{-1}u)_i/\sqrt{R(u)}=u_i/\sqrt{R(u)}$, of modulus $R(u)^{-1/2}$. A unit stabilizer state in $W$ is $\omega\phi_i$ by closedness. $\square$

**Lemma 2 (tensor powers).** By S44220(2), $L^{\otimes m}$ is linearly independent and closed, with Gram matrix $G^{\otimes m}$. So $\lambda_{\min}(G^{\otimes m})=\lambda_{\min}(G)^m$ and, for $u^{\otimes m}$, $R(u^{\otimes m})=(u^*G^{-1}u)^m=R(u)^m$, since $(G^{\otimes m})^{-1}=(G^{-1})^{\otimes m}$.

**Theorem.** Let $L$ be a linearly independent closed list of $k\ge2$ unit stabilizer states with $\lambda=\lambda_{\min}(G)$, and let $|u_i|=1$.
1. If IN-SPAN (S43822) holds with constants $(A,C)$, then $C\ge\log(1/\lambda)/\log k$.
2. If IN-FID (S44540) holds with constants $(A,C)$, then $C\ge\log R(u)/\log k$. Hence also $C\ge\log(\|a\|_1^2/a^*Ga)/\log k$ for every nonzero $a\in\mathbb C^k$. To see this, take $u_i=a_i/|a_i|$ (and $u_i=1$ where $a_i=0$). Then $u^*a=\|a\|_1$, and Cauchy–Schwarz for the inner product $\langle x,y\rangle_G=x^*Gy$, applied to $G^{-1}u$ and $a$, gives $\|a\|_1^2=|u^*a|^2\le(u^*G^{-1}u)(a^*Ga)$.

*Proof.* Apply the hypothesis to $W_m=\mathrm{span}\,L^{\otimes m}$, a span of $k^m$ stabilizer states.
1. By Lemma 1(a) for $L^{\otimes m}$, every in-span stabilizer basis has least eigenvalue $\lambda^m$. So $\lambda^m\ge A^{-1}k^{-Cm}$, that is $C\ge\log(1/\lambda)/\log k-\log A/(m\log k)$. Let $m\to\infty$.
2. By Lemma 1(b) for $L^{\otimes m}$ and $u^{\otimes m}$, some unit $v\in W_m$ has in-span fidelity $R(u)^{-m}$. So $R(u)^{-m}\ge A^{-1}k^{-Cm}$. Let $m\to\infty$. $\square$

**The witness** (`witness-k15.txt`, checked by `verify_witness.py`; log below). It is a closed linearly independent list of $k=15$ stabilizer states on $n=4$ qubits.
- Closedness is exhaustive: all 36720 four-qubit stabilizer states are generated, and the only ones at distance $<10^{-8}$ from $W$ are the 15 list states (residual $6\times10^{-16}$). The next nearest is at distance $0.0062$.
- $\lambda_{\min}(G)=0.000995250$, so $\log_{15}(1/\lambda)=2.5526$.
- The vector $a$ printed in `verify-k15.log` (six decimals) has $\|a\|_1^2/a^*Ga=11773.57$, so $\log_{15}$ of it is $3.4614$. The search found it as $a=G^{-1}u$ by coordinate ascent of $u^*G^{-1}u$ over phases.

**Corollary.** IN-SPAN needs $C\ge2.55$, and IN-FID needs $C\ge3.46$. This improves the bound $C\ge1$ of S44220(5) for both.
- Through S43823, IN-SPAN with $C$ gives rank-extent of degree $C+1\ge3.55$.
- Through S44541(2), IN-FID with $C$ gives degree $C\ge3.46$.
- Neither route can therefore give rank-extent of degree 3 (EXT_3, S43110), which reaches S43105 through FID_3 (S43106, S43107). Polynomial rank-extent (S42120) and degree 16 (S42122) are untouched.
- The bound concerns in-span decompositions only. The global extent of $v$ may be smaller, using stabilizer states outside $W$.

**NORM-BASED.** The step from the hypotheses to $C$ is a Gram and fidelity argument.

**Numerics.** The floating-point margins are 12 orders of magnitude: in-span residuals $\le10^{-15}$ against the next distance $6\times10^{-3}$, and $\lambda$ is computed from a $15\times15$ Hermitian matrix with entries of size at most 1.
