# Referee report: S41582

Card: `ledger/cards/S41582-reduction-robust-D5-implies-approximate-goal-at-constant-delta.md`

Reduction: a robust fixed-layer Dicke bound at $\delta=n^{-C}$ gives $\chi_\delta(T^{\otimes M})=\Omega((M/\log M)^\beta)$ at every constant $\delta\le\frac14$.

**Verdict: Correct.**

## What I read

- The card S41582 (Statement, Description, Evidence, History).
- `attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md`, whole file; Section 3.2 is the proof, Section 3.1 and Theorem 2.2 are what it calls.
- Statements of S0001, S0004, S0040, S4233, S41577, S41581 (`uses`), S0046 (`assumes`), S0023 and S41800 (`concludes`).
- `ledger/README.md`, sections "A card", "Statuses", "Reductions between open statements".

I took the Statements of S4233, S41577 and S41581 as given (all three are declared `refereed`).

## The proof, step by step

Notation. $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$ (S0040). So $\chi_\delta$ is nonincreasing in $\delta$: a smaller $\delta$ raises the threshold $1-\delta^2$. I call this monotonicity in $\delta$.

Hypothesis. $k\ge1$, $\beta,C>0$ fixed and $\chi_{n^{-C}}(D^n_k)\ge n^\beta$ for $n\ge n_0$.

**Step 1 (transfer, S4233).** S4233 says $\tau_\epsilon(D^n_k)=O(kn\log(kn/\epsilon))$, and for every $0<\delta'<1$ and every $m\ge\tau_{\delta'/2}(D^n_k)$: $\chi_{\delta'/2}(T^{\otimes m})\ge\chi_{\delta'}(D^n_k)$. Take $\delta'=n^{-C}$, which is in $(0,1)$ for $n\ge2$. Then $\tau_{\delta'/2}(D^n_k)\le A\,kn\log(2kn^{1+C})$ for a constant $A\ge1$, and I set $m(n)=\lceil A\,kn\log(2kn^{1+C})\rceil$. For fixed $k,C$ this is $O(n\log n)$, it is nondecreasing in $n$, and $m(n)\ge n$. Result:
$$\chi_{n^{-C}/2}(T^{\otimes m(n)})\ \ge\ \chi_{n^{-C}}(D^n_k)\ \ge\ n^\beta\qquad(n\ge n_0).$$
Check: the Dicke error in S4233 is exactly $\delta'=n^{-C}$, the error of the hypothesis. Nothing is lost on the Dicke side. The loss is the factor $\frac12$ in the error on the $T$ side and the factor $O(\log n)$ in the number of qubits. Correct.

**Step 2 (error reduction, S41581).** Fix an integer $\ell>C$ and put $M(n)=15^\ell m(n)$. S41581 with its $(m,\ell,n,\delta)$ equal to $(m(n),\ell,M(n),\delta)$ and $0<\delta\le\frac14$ gives
$$\chi_{\delta_\ell}(T^{\otimes m(n)})\le2\chi_\delta(T^{\otimes M(n)}),\qquad\delta_\ell=7\delta\,\frac{56^{\ell/2}15^{\ell(\ell-1)/2}}{M(n)^\ell}.$$
The hypothesis $\delta\le\frac14$ of S41581 is the range of the Statement. Recomputing $\delta_\ell$ with $M=15^\ell m$: $M^\ell=15^{\ell^2}m^\ell$, so
$$\delta_\ell=7\delta\,(\sqrt{56})^\ell\,15^{-\ell(\ell+1)/2}\,m^{-\ell}\le7\delta\Big(\frac{\sqrt{56}}{15}\Big)^\ell m^{-\ell}\le\frac74\cdot0.499\cdot m^{-\ell}<0.88\,m(n)^{-\ell}\le0.88\,n^{-\ell}.$$
So $\delta_\ell\le n^{-C}/2$ as soon as $n^{\ell-C}\ge1.76$. This holds for all large $n$ because $\ell>C$. The card takes $\ell>C+1$, which is more than is needed and makes it true for every $n\ge2$. The card's phrase "$\delta_\ell=O(M^{-\ell})\le n^{-C}/2$ for large $n$" is right; it uses $M\ge n$, which holds for my $m(n)$.

**Step 3 (monotonicity in $\delta$).** Since $\delta_\ell\le n^{-C}/2$, $\chi_{\delta_\ell}(T^{\otimes m})\ge\chi_{n^{-C}/2}(T^{\otimes m})$. The direction is right (smaller error, larger rank). Chain:
$$\chi_\delta(T^{\otimes M(n)})\ \ge\ \tfrac12\chi_{\delta_\ell}(T^{\otimes m(n)})\ \ge\ \tfrac12\chi_{n^{-C}/2}(T^{\otimes m(n)})\ \ge\ \tfrac12n^\beta\qquad(n\ge n_1).$$

**Step 4 (all $M$, S41577).** $M(n)$ is nondecreasing, tends to infinity, and $M(n+1)\le B\,n\log n$ for a constant $B=B(k,C,\ell)$. Given a large $M'$, let $n$ be the largest index with $M(n)\le M'$. Then $M'<M(n+1)\le Bn\log n$ and $n\le M'$, so $n\ge M'/(B\log M')$. S41577 says $\chi_\delta(T^{\otimes m})$ is nondecreasing in $m$, so
$$\chi_\delta(T^{\otimes M'})\ge\chi_\delta(T^{\otimes M(n)})\ge\tfrac12n^\beta\ge\tfrac12B^{-\beta}\Big(\frac{M'}{\log M'}\Big)^\beta .$$
The direction of the monotonicity in the number of qubits is the one needed (more qubits, larger rank). The implied constant depends on $k,C,\beta$ and not on $\delta\in(0,\frac14]$, because $\delta$ entered only through $7\delta\le\frac74$.

This proves the first sentence of the Statement as written, with the quantifiers as written: fixed $k,\beta,C$; hypothesis for all large $n$; conclusion for every $0<\delta\le\frac14$.

**Step 5 (the "in particular").** With $k=5$, $\beta=2+\epsilon$: $\chi_\delta(T^{\otimes M})\ge c(M/\log M)^{2+\epsilon}\ge M^{2+\epsilon'}$ for every fixed $\epsilon'<\epsilon$ and large $M$, since $M^{\epsilon-\epsilon'}\ge(\log M)^{2+\epsilon}/c$ eventually. Correct. The Statement does not say how $\epsilon'$ is quantified; the proof gives every $\epsilon'<\epsilon$.

## Hypothesis card S0046 and conclusion cards S0023, S41800

**S0046 as stated.** "For some $\epsilon>0$ and $\delta=n^{-O(1)}$: $\chi_\delta(D^n_5)\ge n^{2+\epsilon}$." Layer $k=5$, exponent $\beta=2+\epsilon$, error polynomially small. I see two readings of "$\delta=n^{-O(1)}$": (i) $\delta=n^{-C}$ for some fixed $C$; (ii) some $\delta(n)\ge n^{-C}$. Under (ii), monotonicity in $\delta$ gives $\chi_{n^{-C}}(D^n_5)\ge\chi_{\delta(n)}(D^n_5)\ge n^{2+\epsilon}$. Either way S0046 supplies exactly the hypothesis of S41582 at $k=5$, $\beta=2+\epsilon$, with "for all large $n$" understood (S0046 has no explicit range of $n$; a reading "for all $n$" is stronger). The second form in S0046 (capture exponent $a<\frac52$) gives, by the Statement of S0044, $\chi_\delta(D^n_5)=\Omega((1-\delta^2)^{1/a}n^{5/a})$ at every $\delta$, which also supplies the hypothesis. So the hypothesis card is used as it is stated. No mismatch of $\delta$, layer or exponent.

**S41800.** "There are constants $0<\delta<1$ and $\epsilon>0$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for all sufficiently large $n$." Follows from Step 5 with $\delta=\frac14$. Correct.

**S0023.** Its first clause is the exact bound $\chi(T^{\otimes n})\ge n^{2+\epsilon}$. It follows because $\chi\ge\chi_\delta$. Its second clause ("the approximate version asks the same at some fixed $\delta>0$") is the content of S41800. So listing S0023 in `concludes` is logically right. S0023 is now declared `proved` by another route (S41570, S41571), so it is no longer an open conclusion; the entry is harmless but stale.

## Frontmatter

- `uses: [S0001, S0004, S0040, S4233, S41577, S41581]`: these are exactly the cards the proof invokes (three definitions, the transfer, monotonicity in the number of qubits, error reduction). Nothing is missing and nothing is superfluous.
- Declared status of each: S0001 `stated` (definition), S0004 `stated` (definition), S0040 `stated` (definition), S4233 `refereed` (referee `attacks/round36-referee/referee-N114.md`), S41577 `refereed` (referee `attacks/auto-S41584-referee/01-referee-S41577.md`), S41581 `refereed` (referee `attacks/round64-spectral-point/30-referee-error-reduction.md`).
- No card in `uses` is `proved` with an empty `referees` list, so there is no extra card to referee for S41582.
- `assumes: [S0046]`: right. `concludes: [S0023, S41800]`: right, with the remark on S0023 above.
- `proofs` and `## Evidence` point at Section 3.2 of the round-64 file, which exists and contains the argument. The Description is more complete than Section 3.2 (it names $\ell$, $M$ and the interpolation).

## Remarks

1. Any integer $\ell>C$ works; $\ell>C+1$ is not needed.
2. The proof needs $M(n)\ge n$ (or at least $M(n)^\ell\gg n^C$). The card does not say so. It holds once $m(n)$ is taken to be the explicit upper bound for the T-count, which is at least $n$; S4233 allows every $m\ge\tau_{\delta'/2}(D^n_k)$.
3. The inequality of Step 1 is also S41577 with $\psi=D^n_k$, $\delta_1=\epsilon=n^{-C}/2$. From S4233 the proof needs only the T-count bound $\tau_\epsilon(D^n_k)=O(kn\log(kn/\epsilon))$. The first proof pointer of S4233 (`writeup/dicke/main.tex`) is outside the repository.
4. By the referee note on S41581 the range $\delta\le\frac14$ can be widened to every fixed $\delta<1/\sqrt2$. The Statement does not claim this.
5. The conclusion "S0046 implies both forms of S0023" in Section 3.2 is correct.

## Not done

- I did not re-referee S4233 (in particular the T-count of $D^n_k$ from Bartschi-Eidenbenz and Ross-Selinger), S41577 or S41581; their Statements were taken as given.
- I did not check the Description's side remark that the bounds of S41443 are far below quadratic at fixed $k$.
- I did not run `ledger/build.py` or any computation.
