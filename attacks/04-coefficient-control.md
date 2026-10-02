# Route 4 — Coefficient control in minimal decompositions (Gram matrix / lattice route)

**WORK IN PROGRESS** (incremental log; sections are revised in place, superseded material goes to the appendix "Discarded attempts").

## (i) Route and target statement

Setting. $|T\rangle^{\otimes n} = \sum_{j\le k} c_j s_j$ with $s_1,\dots,s_k$ linearly independent stabilizer states (any minimal decomposition has this property), Gram matrix $G_{ij} = \langle s_i|s_j\rangle$, $b_j = \langle s_j|T^{\otimes n}\rangle$, $c = G^{-1}b$. Since $1 = \langle T^{\otimes n}|T^{\otimes n}\rangle = \sum_j \bar c_j b_j$ and $|b_j| \le \cos^n(\pi/8)$, every decomposition has $\|c\|_1 \ge \cos^{-n}(\pi/8) \ge 1.08^n$.

Target. Prove, for every family of $k$ linearly independent stabilizer states and every unit vector $\phi$ in their span with coefficient vector $c$,
$$\|c\|_1 \le \exp\big(O(k^{1/2-\varepsilon}\operatorname{polylog} k)\big), \qquad (\ast)$$
which would give $k^{1/2-\varepsilon}\operatorname{polylog} k \ge \Omega(n)$, i.e. $\chi(T^{\otimes n}) \ge n^{2+\varepsilon'}$. Or: show $(\ast)$ is false by exhibiting $k$ linearly independent stabilizer states and a unit vector in their span with $\|c\|_1 \ge 2^{\Omega(k)}$.

Notation used throughout. $V = \operatorname{span}(s_1,\dots,s_k)$; $\lambda_{\min}(G)$, $\lambda_{\max}(G)$ the extreme eigenvalues; $\operatorname{tr} G = k$. For a unit $\phi \in V$ write $c(\phi)$ for its coefficient vector and $b(\phi)_j = \langle s_j|\phi\rangle$, so $b = Gc$.

$$\Lambda(k) := \min\{\lambda_{\min}(G) : G \text{ Gram matrix of } k \text{ linearly independent stabilizer states, any number of qubits}\}.$$
$$\delta_k := \min\{F(\phi) : \chi(\phi) \le k\}, \qquad F(\phi) = \max_{s \text{ stabilizer}} |\langle s|\phi\rangle|^2 .$$

## (ii) Main results (status labels)

1. **Proved (Lemma 1).** For unit $\phi \in V$: $\|c\|_2 \le \lambda_{\min}(G)^{-1/2}$, with equality on the bottom eigenvector; $\lambda_{\min}(G) = \min_{\phi \in V, \|\phi\|=1} \sum_j |\langle s_j|\phi\rangle|^2$; $\max_j |\langle s_j|\phi\rangle|^2 \ge \lambda_{\min}(G)/k$; and $\max_{\phi} \|c(\phi)\|_1 \in [\lambda_{\min}^{-1/2}, \sqrt{k}\,\lambda_{\min}^{-1/2}]$. So the target $(\ast)$ is equivalent (up to the factor $\sqrt k$) to $\Lambda(k) \ge \exp(-O(k^{1-2\varepsilon}\operatorname{polylog}))$.
2. **Proved (Lemma 2, the dual/distance form).** $(G^{-1})_{jj} = \operatorname{dist}(s_j, \operatorname{span}_{i\ne j} s_i)^{-2}$, hence $\min_j \operatorname{dist}_j^2 / k \le \lambda_{\min}(G) \le \min_j \operatorname{dist}_j^2$. Small $\lambda_{\min}$ means: some stabilizer state is very close to the span of $k-1$ other stabilizer states without lying in it.
3. **Proved (Theorem 3, equivalence with the fidelity–rank function).** $\Lambda(k)/k \le \delta_k \le \Lambda(k)$... precisely $\Lambda(k) \le k\,\delta_k$ and $\delta_k \ge \Lambda(k)/k$. Hence Route 4 is *equivalent* to proving a fidelity–rank relation $\delta_k \ge \exp(-O(k^{1-2\varepsilon}))$, i.e. a weak form of Mehraban–Tahmasbi's Conjecture 1.13 (which asks $\delta_k \ge 1/\operatorname{poly}(k)$; that form would give $\chi(T^{\otimes n}) = 2^{\Omega(n)}$). Conversely a state with $\chi(\phi) \le k$ and $F(\phi) \le 2^{-\Omega(k)}$ would cap the route at linear.
4. **Proved (Proposition 4, Minkowski, sharpening Kalra–Sinha by a factor 2 in the exponent).** $|\det G| \ge (2k)^{-k}$, $\lambda_{\min}(G) \ge (2k)^{-k}/e$, $\|c\|_1 \le \sqrt{ek}\,(2k)^{k/2}$. (Kalra–Sinha: $\sqrt e (2k)^{(2k+1)/2}$.)
5. **Proved (Proposition 5, arithmetic bound).** With $|G_{ij}| = 2^{-m_{ij}/2}$ ($m_{ij} = \infty$ if $G_{ij} = 0$): $G_{ij} = u_{ij}(1+i)^{-m_{ij}}$ with $u_{ij} \in \{\pm 1, \pm i\}$, and
$$|\det G| \ge 2^{-M/2}, \qquad M := \max_{\sigma \in S_k,\ \prod_j G_{j\sigma(j)} \ne 0} \sum_j m_{j\sigma(j)} \le nk .$$
Equivalently $|\det G| \ge \min_\sigma \prod_j |G_{j\sigma(j)}|$ over transversals with nonzero product. This is the "explicit $M$" asked for in Task (1); it is weaker than Minkowski whenever $k \le 2^{n/2}$, in particular in the entire relevant range $k \le 2^{0.3963 n}$.
6. **Proved (Theorem 6, the determinant barrier).** The tensor family $\{|0\rangle, |+\rangle\}^{\otimes m}$ ($k = 2^m$) has $|\det G| = k^{-k/2}$ while $\lambda_{\min}(G) = (1-2^{-1/2})^m = k^{-1.7716\ldots}$. Hence *any* argument that lower-bounds $\lambda_{\min}$ (or $\|c\|_1^{-1}$) through $|\det G|$ alone — this includes Kalra–Sinha's proof and Propositions 4–5 — cannot give better than $\|c\|_1 \le k^{O(k)}$, i.e. cannot beat $k \log k \ge \Omega(n)$. Answers Kalra–Sinha Problem 55 in the negative direction: more eigenvalue information than the determinant is *necessary*.
7. **Proved (Theorem 7, explicit bad families; current record $\lambda_{\min} = \Theta(k^{-2})$).** (a) KMS chain $|+\rangle^{\otimes j}|0\rangle^{\otimes (n-j)}$: $\lambda_{\min} \ge 3 - 2\sqrt 2$, $\det G = 2^{-(k-1)}$. (b) Star $\{|0^n\rangle\} \cup \{|0\cdots 0 +_j 0 \cdots 0\rangle\}$: $\lambda_{\min} \sim 1/(k+2)$. (c) Path $s_j = (|j\rangle + |j+1\rangle)/\sqrt 2$ on $\lceil \log_2(k+1)\rceil$ qubits: $\lambda_{\min} = 1 - \cos\frac{\pi}{k+1} \sim \pi^2/(2k^2)$, so $\|c\|_1 \ge \sqrt 2 (k+1)/\pi$ for a unit vector in the span, and $\max_j |b_j|^2 \le \pi^2/(2k^2)$ for that vector. (d) Tensor family: $k^{-1.77}$. All polynomial. No family with $\lambda_{\min} = k^{-\omega(1)}$ found so far (see (iv)).
8. **Proved (Lemma 8, no triangles at overlap $2^{-1/2}$).** Three stabilizer states with pairwise $|\langle s_i|s_j\rangle| = 2^{-1/2}$ are linearly dependent. Hence in the Gram matrix of a linearly independent family, the graph of entries of modulus $2^{-1/2}$ is triangle-free.
9. **Sketch / Conjecture (Task 3).** For $\phi = T^{\otimes n}$, $b_j$ is a Gauss-type sum of a nonclassical cubic against a quadratic phase on an affine subspace; $|b_j|^2 \le \cos^{2n}(\pi/8)$ for all $j$ is the only general bound, and Theorem 3 shows that "small $k$ forces some $|b_j| \ge 2^{-o(n)}$" is *exactly* the statement $\Lambda(k) \ge 2^{-o(n)}$ for $k = k(n)$, i.e. is equivalent to the route itself. No independent handle found.

Verdict (preliminary, see (vi)): **unclear, leaning blocked as a self-contained route.** The route is equivalent to a super-polynomial-in-$k$ fidelity–rank relation ($\delta_k \ge \exp(-k^{1-2\varepsilon})$). Determinant/lattice-covolume arguments provably cannot reach it. The known bad examples only reach $\lambda_{\min} = \Theta(k^{-2})$, so the route is not yet refuted either; deciding whether $\Lambda(k)$ is polynomial or exponential is the open problem.

## (iii) Full proofs

### Lemma 1 (coefficients vs. the bottom eigenvalue) — Proved

Let $s_1,\dots,s_k$ be linearly independent unit vectors (any vectors; stabilizer structure not used), $G$ their Gram matrix, $\phi = \sum_j c_j s_j$ a unit vector, $b_j = \langle s_j|\phi\rangle$. Then $b = Gc$ and:

(a) $1 = \|\phi\|^2 = c^\dagger G c \ge \lambda_{\min}(G)\|c\|_2^2$, so $\|c\|_2 \le \lambda_{\min}^{-1/2}$, with equality iff $c$ is a bottom eigenvector.

(b) $\|b\|_2^2 = c^\dagger G^2 c$. Since $G^2 \succeq \lambda_{\min} G$ (both diagonalize together, $\lambda^2 \ge \lambda_{\min}\lambda$), $\|b\|_2^2 \ge \lambda_{\min}\, c^\dagger G c = \lambda_{\min}$, with equality on the bottom eigenvector (there $b = Gc = \lambda_{\min} c$, $\|b\|^2 = \lambda_{\min}^2\|c\|^2 = \lambda_{\min}$). Hence
$$\lambda_{\min}(G) = \min_{\phi \in V,\ \|\phi\| = 1}\ \sum_{j=1}^k |\langle s_j|\phi\rangle|^2 .$$

(c) From (b), $k \max_j |b_j|^2 \ge \|b\|^2 \ge \lambda_{\min}$.

(d) $1 = \langle\phi|\phi\rangle = \sum_j \bar c_j \langle s_j|\phi\rangle = \sum_j \bar c_j b_j \le \|c\|_1 \max_j |b_j|$. On the bottom eigenvector $\|c\|_1 \ge \|c\|_2 = \lambda_{\min}^{-1/2}$; for every unit $\phi$, $\|c\|_1 \le \sqrt k \|c\|_2 \le \sqrt{k}\lambda_{\min}^{-1/2}$. $\square$

Consequence for the route: $(\ast)$ holds for all configurations iff $\Lambda(k) \ge \exp(-O(k^{1-2\varepsilon}\operatorname{polylog} k))$ (the $\sqrt k$ is absorbed).

### Lemma 2 (distance form) — Proved

Let $w_j \in V$ be the dual basis, $\langle w_i|s_j\rangle = \delta_{ij}$; then $w_j = \sum_i (G^{-1})_{ij}\, s_i$ (check: $\langle w_j | s_l\rangle = \sum_i \overline{(G^{-1})_{ij}} G_{il} = (G^{-1} G)_{jl} = \delta_{jl}$ using $G^{-1}$ Hermitian), and $\|w_j\|^2 = (G^{-1})_{jj}$. Also $w_j$ is orthogonal to $s_i$ for $i \ne j$ and $\langle w_j|s_j\rangle = 1$, so $w_j/\|w_j\|$ is the unit normal of $V_{\hat j} := \operatorname{span}_{i \ne j} s_i$ inside $V$ and $\operatorname{dist}(s_j, V_{\hat j}) = |\langle w_j | s_j\rangle|/\|w_j\| = 1/\|w_j\|$. Therefore $(G^{-1})_{jj} = \operatorname{dist}_j^{-2}$. Since $\lambda_{\max}(G^{-1}) = \lambda_{\min}(G)^{-1}$ lies between $\max_j (G^{-1})_{jj}$ and $\operatorname{tr} G^{-1} \le k \max_j (G^{-1})_{jj}$:
$$\frac{\min_j \operatorname{dist}_j^2}{k} \le \lambda_{\min}(G) \le \min_j \operatorname{dist}_j^2 . \qquad \square$$

Lattice reading: for the $\mathbb{Z}[i]$-lattices $L = \sum_j \mathbb{Z}[i] s_j$ and $L_{\hat j}$, $\operatorname{dist}_j^2 = \operatorname{covol}(L)/\operatorname{covol}(L_{\hat j})$ (real covolumes of rank $2k$ and $2k-2$; adjoining a vector with orthogonal component of length $d$ multiplies the real covolume by $d^2$). So small $\lambda_{\min}$ means a rank-$k$ sublattice of $\mathrm{BW}_n$ that is exponentially denser than one of its rank-$(k-1)$ primitive-in-$V$ sublattices.

### Theorem 3 (equivalence with the fidelity–rank function $\delta_k$) — Proved

Claim: $\Lambda(k) \le k\,\delta_k$ and $\delta_k \ge \Lambda(k)/k$; also $\Lambda$ is non-increasing.

Monotonicity: given $k$ independent stabilizer states on $n$ qubits with Gram $G$, the $k+1$ states $s_j \otimes |0\rangle$, $|0^n\rangle \otimes |1\rangle$ are independent with Gram $G \oplus (1)$, so $\Lambda(k+1) \le \Lambda(k)$.

$\Lambda(k) \le k\delta_k$: let $\phi$ attain $\delta_k$, with a minimal decomposition on $k' \le k$ independent states, Gram $G'$. By Lemma 1(b),(c), $\Lambda(k') \le \lambda_{\min}(G') \le \|b(\phi)\|^2 \le k' \max_j |b_j|^2 \le k' F(\phi) = k'\delta_k$. Then $\Lambda(k) \le \Lambda(k') \le k\delta_k$.

$\delta_k \ge \Lambda(k)/k$: let $\chi(\phi) = k' \le k$ with minimal decomposition Gram $G'$. By Lemma 1(c), $F(\phi) \ge \max_j |b_j|^2 \ge \lambda_{\min}(G')/k' \ge \Lambda(k')/k' \ge \Lambda(k)/k$. $\square$

Remarks. (1) With Proposition 4 below this gives the explicit fidelity–rank bound $\delta_k \ge (2k)^{-k}/(ek)$, i.e. $F(\phi) \ge (2k)^{-k}/(ek)$ whenever $\chi(\phi) \le k$; Kalra–Sinha Theorem 2 with $\psi = \phi$ gives $(2k)^{-2k-1}/e$. Neither is better than Mehraban–Tahmasbi's $4^{-r}$-type bound in general (which needs flat amplitudes). (2) The equivalence shows Route 4 has *no content beyond* the fidelity–rank question: proving $(\ast)$ is the same as proving $\delta_k \ge \exp(-k^{1-2\varepsilon})$, and refuting it is the same as constructing a rank-$k$ state with fidelity $2^{-\Omega(k)}$. The Bravyi–Gosset conjecture ($\chi_\delta(T^{\otimes n}) \ge \Omega(\cos^{-2n}(\pi/8))$, i.e. rank $\gtrsim 1/F$) is the special case "$\delta_k \gtrsim 1/k$ along the $T$-family".

### Proposition 4 (Minkowski; Kalra–Sinha sharpened) — Proved

Facts used (Kalra–Sinha §2.2, Corollary 28, Fact 29; Kliuchnikov–Schönnenbeck): with the normalisation in which $\mathrm{BW}_n$ is the $\mathbb{Z}[i]$-span of $|\tilde x\rangle = \bigotimes_i |\tilde x_i\rangle$, $|\tilde 0\rangle = |0\rangle$, $|\tilde 1\rangle = (|0\rangle+|1\rangle)/(1+i)$, every stabilizer state is, up to a phase, a vector of $\mathrm{BW}_n$, and every nonzero vector of $\mathrm{BW}_n$ has norm $\ge 1$. Phases of the individual $s_j$ change $G$ only by conjugation with a diagonal unitary, so we may assume $s_j \in \mathrm{BW}_n$.

Proof. $L = \sum_j \mathbb{Z}[i] s_j = \sum_j (\mathbb{Z} s_j + \mathbb{Z}\, i s_j)$ is a real lattice of rank $2k$ inside $\mathrm{BW}_n$, so its shortest nonzero vector has length $\ge 1$. Its real Gram matrix (of $s_1, \dots, s_k, is_1, \dots, is_k$) is $\begin{pmatrix} \operatorname{Re} G & -\operatorname{Im} G \\ \operatorname{Im} G & \operatorname{Re} G\end{pmatrix}$, which is similar to $G \oplus \bar G$; so $\operatorname{covol}(L) = |\det G|$. Hermite/Minkowski: $\lambda_1(L)^2 \le \gamma_{2k}\operatorname{covol}(L)^{1/k}$ with $\gamma_N \le N$, hence $1 \le 2k\,|\det G|^{1/k}$, i.e. $|\det G| \ge (2k)^{-k}$.

Eigenvalues: $\det G = \prod_i \lambda_i$, $\sum_i \lambda_i = \operatorname{tr} G = k$. By AM–GM on the $k-1$ largest, $\prod_{i \ne \min} \lambda_i \le \big(\frac{k - \lambda_{\min}}{k-1}\big)^{k-1} \le \big(1 + \frac{1}{k-1}\big)^{k-1} < e$. So $\lambda_{\min} \ge |\det G|/e \ge (2k)^{-k}/e$, and by Lemma 1(d), $\|c\|_1 \le \sqrt k\,\lambda_{\min}^{-1/2} \le \sqrt{ek}\,(2k)^{k/2}$. $\square$

(Kalra–Sinha apply Minkowski to the real Gram matrix of rank $2k$, getting $\det G_{\mathbb R} \ge (2k)^{-2k}$, and then the same AM–GM; since $\det G_{\mathbb R} = |\det G|^2$, the two statements are the same, but they then use $\lambda_{\min}(G_{\mathbb R}) \ge \det G_{\mathbb R}/e$ rather than $\lambda_{\min}(G) \ge |\det G|/e$, which costs the factor $2$ in the exponent. Using the true Hermite constant $\gamma_{2k} \le \frac{2k}{\pi e}(1+o(1))$ improves only the base.)

### Proposition 5 (arithmetic lower bound on $\det G$; explicit $M$) — Proved

Standard form: $s(x) = 2^{-d/2} i^{\ell(x)} (-1)^{q(x)} \mathbf 1_A(x)$, $\dim A = d$. For two such states, $\langle s|s'\rangle = 2^{-(d+d')/2} \sum_{x \in A \cap A'} i^{\ell'(x) - \ell(x)}(-1)^{q(x)+q'(x)} \in 2^{-(d+d')/2}\mathbb{Z}[i]$, and $|\langle s|s'\rangle| \in \{0\} \cup \{2^{-m/2} : m \in \mathbb{Z}_{\ge 0}\}$ (standard). Write $z = 2^{(d+d')/2}\langle s|s'\rangle \in \mathbb{Z}[i]$; if $z \ne 0$ then $z\bar z = 2^{d+d'-m}$ is a power of $2 = -i(1+i)^2$, so by unique factorisation in $\mathbb{Z}[i]$ (where $1+i$ is the only prime above $2$) $z = u\,(1+i)^{d+d'-m}$ with $u$ a unit, and $\langle s|s'\rangle = u' (1+i)^{-m}$ for a unit $u'$ (using $2^{-(d+d')/2} = (-i)^{(d+d')/2}\ldots$ — more carefully: $2^{-(d+d')/2}(1+i)^{d+d'} = ((1+i)/\sqrt 2)^{d+d'} = e^{i\pi(d+d')/4}$, a unit times possibly $e^{i\pi/4}$; absorbing $e^{i\pi/4}$-phases into the states as in Proposition 4, or simply working with $|G_{ij}|$, this is harmless: what is used below is only that $G_{ij} = \theta_{ij}\, 2^{-m_{ij}/2}$ with $\theta_{ij}$ a root of unity of order dividing $8$ and, after the phase normalisation putting all $s_j$ into $\mathrm{BW}_n$, $\theta_{ij} 2^{-m_{ij}/2} \in \mathbb{Z}[i]\,(1+i)^{-m_{ij}}$.)

So after normalisation $G_{ij} = u_{ij}(1+i)^{-m_{ij}}$, $u_{ij} \in \{0, \pm 1, \pm i\}$, $m_{jj} = 0$. Expand $\det G = \sum_\sigma \operatorname{sgn}(\sigma) \prod_j u_{j\sigma(j)} (1+i)^{-m_{j\sigma(j)}}$. With $M = \max_\sigma \sum_j m_{j\sigma(j)}$ over transversals with nonzero product, $(1+i)^M \det G \in \mathbb{Z}[i]$, and it is nonzero because the $s_j$ are linearly independent. A nonzero Gaussian integer has modulus $\ge 1$, so $|\det G| \ge |1+i|^{-M} = 2^{-M/2}$. Since $2^{-m_{ij}/2} = |G_{ij}|$, $2^{-M/2} = \min_\sigma \prod_j |G_{j\sigma(j)}|$. Finally $m_{ij} \le n$ always ($|\langle s|s'\rangle| \ge 2^{-n/2}$ when nonzero, as $|A \cap A'| \ge 1$ and $d + d' \le 2n$ — in fact $m_{ij} = n - \dim(S_i \cap S_j)$ in terms of stabilizer groups), so $M \le nk$ and $|\det G| \ge 2^{-nk/2}$. $\square$

Comparison. Minkowski gives $|\det G| \ge 2^{-k\log_2(2k)}$; the arithmetic bound gives $2^{-M/2}$ with $M \le nk$. For $k \le 2^{0.3963 n}$ (the only regime where a minimal decomposition of $T^{\otimes n}$ can live), $k \log_2 (2k) \le 0.4 nk + k < nk/2$, so Minkowski is *always* at least as good as the crude arithmetic bound. The arithmetic bound is only useful when $M$ is small, e.g. when the Gram matrix is banded with rapidly decaying entries — but then Gershgorin-type bounds are better still. The fact that all inner products are Gaussian-integral (after scaling) therefore adds nothing to Minkowski at the level of determinants; the integrality is already "used up" by the statement that $L \subset \mathrm{BW}_n$ has minimum $1$.

### Theorem 6 (the determinant barrier) — Proved

Take $m$ qubits and the $k = 2^m$ product states $\bigotimes_{i=1}^m |a_i\rangle$, $a_i \in \{0, +\}$. They are linearly independent ($|0\rangle, |+\rangle$ are). The Gram matrix is $G_1^{\otimes m}$ with $G_1 = \begin{pmatrix} 1 & 2^{-1/2} \\ 2^{-1/2} & 1\end{pmatrix}$, eigenvalues $1 \pm 2^{-1/2}$, $\det G_1 = 1/2$. Hence
$$\lambda_{\min}(G) = (1 - 2^{-1/2})^m = k^{-\log_2(1/(1-2^{-1/2}))} = k^{-1.7716\ldots}, \qquad \det G = (\det G_1)^{m 2^{m-1}} = 2^{-m 2^{m-1}} = k^{-k/2},$$
using $\det(A \otimes B) = (\det A)^{\dim B}(\det B)^{\dim A}$. (These are the first $2^m$ Barnes–Wall generators up to phases; indeed $\operatorname{covol}(\mathrm{BW}_m) = |\det B_1^{\otimes m}| = 2^{-m 2^{m-2}} = \sqrt{\det G}$, consistent.)

Consequence. Any inequality of the form $\lambda_{\min}(G) \ge f(|\det G|)$ valid for all stabilizer Gram matrices must have $f(k^{-k/2}) \le k^{-1.77}$, and any inequality $|\det G| \ge g(k)$ must have $g(k) \le k^{-k/2}$; so the chain "$\det$ lower bound $\Rightarrow$ $\lambda_{\min}$ lower bound $\Rightarrow$ $\|c\|_1$ upper bound" can never certify better than $\|c\|_1 \le \sqrt k\, (k^{-k/2}/e)^{-1/2} = k^{k/4 + 1/2}\sqrt e$, i.e. $k \log k \ge \Omega(n)$. Since this example has $\lambda_{\min}$ polynomially small, the loss is entirely in the step $\lambda_{\min} \ge \det/e$: the other $k-1$ eigenvalues of $G_1^{\otimes m}$ are spread over $[k^{-1.77}, k^{0.77}]$, not concentrated near $1$. Kalra–Sinha's Problem 55 (bound more eigenvalues) is thus not optional: *the determinant alone provably cannot do better than $\Omega(n/\log n)$.* $\square$

Note the general bound $|\det G| \ge (2k)^{-k}$ versus the example $k^{-k/2}$: the best possible determinant bound for stabilizer families lies in $[(2k)^{-k}, k^{-k/2}]$. I conjecture the truth is $k^{-k/2 + o(k)}$ ("sublattices of Barnes–Wall are not denser than Barnes–Wall in the exponent"), but this is irrelevant to the route by the above.

### Theorem 7 (explicit families, exact conditioning) — Proved

(a) KMS chain. $u_j = |+\rangle^{\otimes j}|0\rangle^{\otimes(n-j)}$, $j = 0,\dots,n$, $k = n+1$. $\langle u_j|u_l\rangle = 2^{-|j-l|/2}$ (each position where one factor is $|+\rangle$ and the other $|0\rangle$ contributes $2^{-1/2}$). So $G = (\rho^{|j-l|})$, $\rho = 2^{-1/2}$: the Kac–Murdock–Szegő matrix. It is the Toeplitz matrix of the symbol $f(\theta) = \frac{1-\rho^2}{1 - 2\rho\cos\theta + \rho^2}$, whose eigenvalues lie in $[\min f, \max f] = [\frac{1-\rho}{1+\rho}, \frac{1+\rho}{1-\rho}]$; hence $\lambda_{\min}(G) \ge \frac{\sqrt2 - 1}{\sqrt 2 + 1} = 3 - 2\sqrt 2 > 0.17$ for all $k$, while $\det G = (1-\rho^2)^{n} = 2^{-(k-1)}$ ($G^{-1}$ is tridiagonal, $\frac{1}{1-\rho^2}\operatorname{tridiag}(-\rho, 1+\rho^2, -\rho)$ with corner entries $\frac{1}{1-\rho^2}$). So overlaps decaying geometrically along a chain give bounded condition number: the "obvious" chain is harmless.

(b) Star. $s_0 = |0^n\rangle$, $s_j = |0\rangle^{\otimes(j-1)}|+\rangle|0\rangle^{\otimes(n-j)}$, $k = n+1$. $\langle s_0|s_j\rangle = 2^{-1/2}$, $\langle s_i|s_j\rangle = 1/2$ ($i \ne j \ge 1$). On the invariant subspace spanned by $e_0$ and $n^{-1/2}\sum_{j\ge1} e_j$, $G$ acts as $\begin{pmatrix} 1 & \sqrt{n/2} \\ \sqrt{n/2} & (n+1)/2 \end{pmatrix}$ (determinant $1/2$, trace $(n+3)/2$); on the orthogonal complement $G = 1/2$. Hence $\lambda_{\min}(G) = \frac{n+3}{4} - \sqrt{\frac{(n+3)^2}{16} - \frac12} = \frac{1}{n+3}(1 + o(1))$. The near-null vector is $\sqrt2\sum_{j\ge1} s_j - n s_0 = \sum_j |e_j\rangle$ (the $W$ state): coefficients of size $n$ producing a vector of norm $\sqrt n$.

(c) Path. Label $k+1$ distinct strings $x_1,\dots,x_{k+1} \in \mathbb{F}_2^{\lceil\log_2(k+1)\rceil}$ and put $s_j = (|x_j\rangle + |x_{j+1}\rangle)/\sqrt2$, $j = 1..k$ (each is a stabilizer state: uniform on a $1$-dimensional affine subspace). They are independent (edge vectors of a tree). $G = I + \frac12 A_{P_k}$ with $A_{P_k}$ the adjacency matrix of the path on $k$ vertices, eigenvalues $2\cos\frac{\pi l}{k+1}$; so
$$\lambda_{\min}(G) = 1 - \cos\frac{\pi}{k+1} = \frac{\pi^2}{2(k+1)^2}(1 + o(1)).$$
Bottom eigenvector $c_j \propto (-1)^j \sin\frac{\pi j}{k+1}$; the corresponding unit $\phi$ has $\|c\|_2 = \lambda_{\min}^{-1/2} \approx \sqrt2 (k+1)/\pi$, $\|c\|_1 \approx \frac{2\sqrt 2}{\pi^2}(k+1)^{3/2}$ (using $\sum_j \sin\frac{\pi j}{k+1} \approx \frac{2(k+1)}{\pi}$ and the normalisation $\|c\|_2 = \lambda_{\min}^{-1/2}$), and $\sum_j |\langle s_j|\phi\rangle|^2 = \lambda_{\min}$, so every $|b_j| \le \pi/(\sqrt2 (k+1))$. More generally, for $s_e = (|x\rangle + \theta_e |y\rangle)/\sqrt 2$ indexed by the edges $e = \{x,y\}$ of a graph $\Gamma$ with gains $\theta_e \in \{\pm1, \pm i\}$, $G = \frac12 B^\dagger B$ with $B$ the gain incidence matrix, so $\lambda_{\min}(G) = \frac12 \lambda_{\min}^{\ne 0}(BB^\dagger)$, the least (nonzero) eigenvalue of the gain Laplacian; for trees this is the algebraic connectivity, minimised by the path (Fiedler), and for unbalanced cycles it is $2 - 2\cos(\theta_0/N)$ with $\theta_0 \in \{\pi/2, \pi\}$ the cycle's total gain — again $\Theta(N^{-2})$. So one-dimensional supports cannot beat $\Theta(k^{-2})$.

(d) Tensor family (Theorem 6): $k^{-1.77}$. Tensoring any family with itself preserves the exponent: if $\lambda_{\min} = k^{-\alpha}$ then the $t$-fold tensor has $k^t$ states and $\lambda_{\min} = (k^t)^{-\alpha}$. So tensor products cannot improve the exponent, and additive-in-$k$ constructions (direct sums with shared factors) give block-structured Gram matrices whose $\lambda_{\min}$ is at least the minimum over blocks up to a factor polynomial in the number of blocks. $\square$

### Lemma 8 (no independent triangles at overlap $2^{-1/2}$; multiplicative triangle inequality) — Proved

Recall (standard): for stabilizer states with stabilizer groups $S, S'$, $|\langle s|s'\rangle|^2 = 2^{-(n - \dim(S \cap S'))}$ if no element $P$ has $P \in S$, $-P \in S'$, and $0$ otherwise. Here $\dim$ is the $\mathbb{F}_2$-dimension of the group modulo signs.

(a) Let $|\langle s_1|s_2\rangle| = 2^{-1/2}$, so $H := S_1 \cap S_2$ has dimension $n-1$, $S_1 = \langle H, P\rangle$, $S_2 = \langle H, Q\rangle$. $P$ and $Q$ anticommute: if they commuted, $\langle H, P, Q\rangle$ would be abelian and $\pm I$-free-or-not; abelian Pauli groups have dimension $\le n$, so $Q \in \pm H P$ i.e. $Q = \pm hP$; the sign $+$ gives $S_2 = S_1$, the sign $-$ gives a sign conflict, hence orthogonality — both excluded. Now let $s_3$ have $|\langle s_3|s_1\rangle| = |\langle s_3|s_2\rangle| = 2^{-1/2}$, $H' = S_3 \cap S_1$, $H'' = S_3 \cap S_2$, both of dimension $n-1$. If $H' = H$ then $H \subset S_3$ and $s_3$ lies in the joint $+1$ eigenspace of $H$, which is $2$-dimensional and spanned by $s_1, s_2$: dependent. Likewise if $H'' = H$. Otherwise $H' \not\subseteq H$ gives an element $hP \in S_3$ ($h \in H$), and $H'' \not\subseteq H$ gives $h'Q \in S_3$; but $hP \cdot h'Q = hh'PQ = -hh'QP = -h'Q \cdot hP$ since $h, h'$ commute with $P$ and $Q$ ($H \subset S_1 \cap S_2$). Two anticommuting elements cannot lie in the abelian group $S_3$. So the only possibility is dependence. $\square$

(b) If $G_{12}, G_{23}, G_{13}$ are all nonzero then $|G_{13}| \ge |G_{12}|\,|G_{23}|$, i.e. $m_{13} \le m_{12} + m_{23}$: $\dim(S_1 \cap S_3) \ge \dim(S_1 \cap S_2 \cap S_3) \ge \dim(S_1\cap S_2) + \dim(S_2 \cap S_3) - \dim S_2$. (With $G_{13} = 0$ allowed, e.g. $|0\rangle, |+\rangle, |1\rangle$.) So along any chain with all consecutive and end overlaps nonzero, overlaps decay at most geometrically — the KMS chain is extremal for decay, and it is well conditioned. $\square$

These two facts are the beginning of the "geometry of stabilizer states" that Mehraban–Tahmasbi say is needed; they constrain which Hermitian matrices with entries in $\{0\}\cup 2^{-m/2}\{\pm1,\pm i\}$ are realisable as stabilizer Gram matrices. Realisability, not the entry set, is the whole issue: e.g. $I + \rho A$ for a signed adjacency $A$ with $\lambda_{\min}(A)$ exponentially close to $-1/\rho$ from above is an allowed-entry matrix with exponentially small $\lambda_{\min}$ (algebraic-integer arguments only give $\lambda_{\min} \ge 2^{-O(k)}$ for such matrices), but there is no reason it is a stabilizer Gram matrix.

## (iv) Where it breaks / what would be needed

(To be filled.)

## (v) Open lemmas

(To be filled.)

## (vi) Verdict

(To be filled.)

## Appendix: Discarded attempts

(none yet)
