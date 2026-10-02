# Stabilizer rank of $|T\rangle^{\otimes n}$: upper bounds, barriers, analogous rank problems (Sept 2026)

Notation: "$T$ = H-type (edge) orbit" unless stated; $|F\rangle$ = face state (PSV's $|R\rangle$, Labib–Russo's $|T\rangle$).

## 1. Upper bounds

### 1.1 Exact rank of $|T\rangle^{\otimes n}$ — asymptotics

| Bound on $\chi(T^{\otimes m})$ | Exponent $\alpha$ | Source |
|---|---|---|
| $\chi(T^{\otimes 2}) = 2 \to O(2^{m/2})$ | $0.5$ | Bravyi–Gosset arXiv:1601.07601 |
| $\chi(T^{\otimes 6}) \le 7 \to 7^{m/6}$ | $\approx 0.4677$ | Bravyi–Smith–Smolin arXiv:1506.01396 (numerical) |
| $\chi(T^{\otimes 12}) \le 47$ | $\approx 0.463$ | Kocia arXiv:2012.11739 (numerical) |
| $\chi(T^{\otimes 6}) \le 6$ | $\approx 0.4308$ | Qassim–Pashayan–Gosset arXiv:2106.07740 |
| $\chi(T^{\otimes 10}) \le 18$ | $\approx 0.417$ | QPG |
| **$\chi(T^{\otimes(4\ell+2)}) \le 2\cdot 3^\ell$** | **$\log_2 3/4 \approx 0.3963$** | QPG, Quantum 5, 606 (2021) — current record |

QPG mechanism: magic cat state $|\mathrm{cat}_m\rangle = 2^{-1/2}(|T\rangle^{\otimes m} + |T^\perp\rangle^{\otimes m})$; $\chi(T^{\otimes m})/2 \le \chi(\mathrm{cat}_m) \le \chi(T^{\otimes m})$; $\chi(\mathrm{cat}_2) = 1$, $\chi(\mathrm{cat}_6) = 3$ exactly; contracting $\ell$ copies of $|\mathrm{cat}_6\rangle$ with $\langle \mathrm{cat}_2|$ gives $|\mathrm{cat}_{4\ell+2}\rangle$ with $3^\ell$ terms. "The stabilizer rank of $|\mathrm{cat}_6\rangle$ is exactly 3, so an improvement using the above method requires the use of other cat states." Same exponent for $|F\rangle$. They propose "magic code states" as a route to better exponents (open). QPG Thm 2: $\chi(R_\theta^{\otimes m}) = O(2^{m/2})$ for every equatorial state; Thm 3: for every single-qubit $\psi$, $\chi(\psi^{\otimes m}) = O((m+1)2^{m/2})$; LS sharpen to $O(2^{m/2})$.

QPG footnote (Huang–Newman–Szegedy): $\chi(T^{\otimes m}) \le 2^{\alpha_0 m}$ with $\alpha_0 = 2.2451\cdot 10^{-8}$ would give a 3-SAT algorithm beating the state of the art.

### 1.2 Exact small-n values

H-type orbit (QPG Table 1, Labib–Russo Table 1):

| $m$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
|---|---|---|---|---|---|---|---|---|
| $\chi(H^{\otimes m})$ | $2$ | $2$ | $3$ | **$4$** | $\le 6$ | $\le 6$ | $\le 12$ | $\le 12$ |
| $\chi(\mathrm{cat}_m)$ | – | $1$ | $2$ | $2$ | $3$ | **$3$** | $\le 6$ | $\le 6$ |

- $m=3$: listed as exact in QPG and Labib–Russo; explicit written proof of $\chi(H^{\otimes 3}) \ge 3$ not located (flag).
- $m=4$: $\chi(H^{\otimes 4}) = 4$, lower bound certified by exhaustive search in the stabrank library (Labib–Russo Prop. 1).
- $m=5$: BBCCGH numerics report 6; only $\le 6$ rigorous.
- $m=6$: $\le 6$ (QPG), refuting BSS's conjecture $\chi(T^{\otimes 6}) = 7$; BBCCGH's reported "jump $7 \to 12$ at $m=7$" is an artifact.

Face orbit (Labib–Russo): $\chi(F^{\otimes m}) = 2, 2, 3, \mathbf{3}, \le 6, \le 6$ for $m=1,\dots,6$. $\chi(F^{\otimes 4}) = 3$ via an explicit 12th-roots-of-unity identity; "the two qubit orbits therefore have provably distinct stabilizer ranks at $m = 4$" (refutes BSS Conjecture 1 at $t=4$, but "a local algebraic phenomenon and not (yet) an asymptotic separation").

Generic single-qubit states (BBCCGH Thm 2): $\chi(\psi^{\otimes t}) \le t+1$ for $t \le 5$ (stabilizer states are a 3-design and "fail gracefully" at $t=4,5$; stops at $t=6$). Numerics saturate $t+1$; conjecture: equality iff no Clifford symmetry.

Qutrits (Labib–Russo): $\gamma_S \le \log_3 2/2 \approx 0.316$; $\gamma_{H_3}, \gamma_N \le \log_3 4/3 \approx 0.4206$; baseline $\gamma_{T_3} \le 1/2$.

### 1.3 Approximate rank / stabilizer extent
- Bravyi–Gosset: $\chi_\delta(H^{\otimes t}) = O(2^{\gamma t}\delta^{-1})$, $\gamma \approx 0.228$ (fidelity $\delta$). BBCCGH sparsification: $\chi_\delta(\psi) \le 1 + \xi(\psi)/\delta^2$; $\xi$ multiplicative for tensor products of $\le 3$-qubit states; for Clifford magic states $\xi = 1/F$; $\chi_\delta(\mathrm{CCZ}^{\otimes t}) \le \delta^{-2}(16/9)^t$. BBCCGH Prop 3: in the restricted model using only product stabilizer states $|\tilde{x}\rangle$, any $S$ with $|\langle H^{\otimes m}|\psi_S\rangle|^2 \ge c$ needs $|S| \ge c\cdot\cos(\pi/8)^{-2m}$ (tight exponential bound in a toy model).
- Heimendahl–Montealegre-Mora–Vallentin–Gross arXiv:2007.04363: extent is strictly submultiplicative for Haar-random $\psi\otimes\psi^*$ with any subexponential conjugation/tensor-closed dictionary; existential, does not touch $T^{\otimes n}$.
- Kalra–Sinha Thm 8 (fidelity amplification for $H^{\otimes n}$); Cor 9: the $2^{0.23n}$ decomposition "is effectively a Barnes Wall lattice approximation", asymptotically matching Thm 7.
- Tooling: de Silva–Yin–Strelchuk arXiv:2311.17384 (bases for optimising stabiliser decompositions; no new bound yet).
- Kocia's $2^{0.449t}$ is Gauss-sum rank under single-Pauli measurement, not $\chi$.

## 2. Barriers and hardness

### 2.1 Landscape
BSS $\Omega(\sqrt{n})$; PSV $\chi(H^{\otimes n}) \ge n/100$, $\chi_\delta = \Omega(\sqrt{n}/\log n)$; Labib $\Omega(n)$ for qudits; LS $\chi(T^{\otimes n}) \ge (n+1)/(4\log_2(n+1))$, $\chi_\delta \ge \sqrt{n}/(2\log_2 n)$; MT $\chi_\delta(T^{\otimes m}) = \Omega(m^2/\mathrm{polylog}\, m)$ for $0<\delta<1$ (hence exact too); KS $\Omega(n/\log n)$ even at $2^{-O(n)}$ fidelity.

### 2.2 Why exact-rank techniques stop at linear
- **PSV §1.5**: techniques "extend to any representation of $H_n$ as an arbitrary function of $r$ stabilizer functions" — $n$ linear functions already determine $H_n$, so any linearity-blind argument caps at $n$.
- **Labib §6**: capped by PSV's affine-subspace Claim 5.1; no obstruction for full-space decompositions; gap is $d$-rank $\le n$ vs $\operatorname{frank}_d \le p^n$; **Problem 6.1**: $\operatorname{frank}_d(e(P)) \ge \omega(\operatorname{rank}_d(P))$?
- **Lovitz–Steffan §1.4.1**: $T$-count-$n$ states have exponentially increasing sequences of length $O(n)$ (BBCCGH Prop 5.8). LS also show exact and approximate rank are wildly decoupled ($\chi = 2^n$ with $\chi_\delta = 1$).
- **Bounded coefficients are easy** (PSV §1.4): $|\langle\phi|H^{\otimes n}\rangle| \le 2^{-\Omega(n)}$ for every stabilizer $\phi$, so poly-bounded coefficients force $r = 2^{\Omega(n)}$; by Cramer's rule coefficients are $\le \exp(\mathrm{poly}(n,r))$. **The entire difficulty is cancellation among exponentially large coefficients**, i.e. ill-conditioned Gram matrices. KS Thm 1 ($\|c\|_1 \le \sqrt{e}\,(2k)^{(2k+1)/2}$ via Minkowski on the Barnes–Wall lattice) is the quantitative handle and gives only $\Omega(n/\log n)$.

### 2.3 Why the probabilistic (MT) technique stops at quadratic
- Bottleneck: $\tilde{\Omega}(2^{n/2})$ $T$ states are needed to synthesize Haar states (LKS18 tight).
- $t$-designs cannot replace Haar (Prop 4.1: $\varepsilon$-approximate $t$-designs whose outputs all have $\chi_\delta \le 2^{C \log^2 t\,(t^4 + t\log 1/\varepsilon)}$).
- "$|T\rangle^{\otimes n}$ appears as one of the rare states whose circuit complexity may be compressed and the probabilistic method may not work anymore"; "one needs to probe the structure of the stabilizer states more closely".
- Lemma A.5: approximate $\tilde{\Omega}(n^2)$ cannot lift to super-quadratic exact.
- Exits: **Conj 1.13** (rank-$r$ states have some stabilizer overlap $\ge 1/\mathrm{poly}(r)$; provable: $1/4^r$); **super-multiplicativity** $\chi_\delta(\psi\otimes\phi) > (\chi_\delta(\psi)\chi_\delta(\phi))^{1/2+c}$ for Haar halves at $\delta = 2^{-\mathrm{poly}(n)}$ (known only for $\delta = 2^{-2^{\Omega(n)}}$).
- Caution on Conj 1.13: MT's follow-up arXiv:2410.24202 proves only existence of $\delta_k$ with $\chi \le k \Rightarrow F \ge \delta_k$ and conjectures the *lower bound* $\delta_k \ge 2^{-k}/C$ (improving the provable $4^{-k}$; not a tightness claim). If in truth $\delta_k = 2^{-\Theta(k)}$, the fidelity/monotone route is permanently capped at linear; if $\delta_k \ge 1/\mathrm{poly}(k)$ (MT Conj 1.13) the route gives exponential bounds. Open.

### 2.4 Generic stabilizer rank (LS §5)
$\chi_n := \max_\psi \chi(\psi^{\otimes n})$; all but finitely many $\psi$ attain it (Veronese curve argument); $n+1 \le \chi_n \le O(2^{n/2})$. Generic non-symmetric product states have $\chi = 2^n$ (LS Prop 3.7, KS Thm 10). KS: "any lower bound on the approximate stabilizer ranks of arbitrary product states implies the same lower bound (upto log factors) on $|H\rangle^{\otimes n}$" (product states are approximable with $O(n\,\mathrm{polylog}\, n)$ $T$ gates); Problem 58: a product state with $\chi_{2^{-O(n)}} = 2^{\Omega(n)}$ would make $\chi(H^{\otimes n})$ superpolynomial. Hardness is entirely in the specific, highly symmetric state (contrast border rank, where explicit high-rank tensors are unknown).

### 2.5 Complexity-theoretic consequences
- BSS: $\chi_n \le 2^{o(n)} \Rightarrow$ subexponential simulation of constant-depth Clifford+T.
- BBCCGH/PSV: poly $\chi$ or $\chi_\delta$ $\Rightarrow$ $\mathsf{BQP}=\mathsf{BPP}$ or $\mathsf{P}=\mathsf{NP}$ (via postselection); $\mathsf{ETH} \Rightarrow \chi(H^{\otimes n}) = 2^{\Omega(n)}$ (Morimae–Tamaki; Huang–Newman–Szegedy arXiv:1902.04764).
- HNS arXiv:1804.10368: unconditional $(n-2)(2^{n-3}-1)$ bound for *monotone* simulators (does not cover stabilizer-rank methods).
- MT: $\chi(T^{\otimes m})$ superpolynomial unless permanent $\in \mathsf{P}/\mathrm{poly}$; same for $\chi_\delta$, $\delta = 2^{-\Omega(n)}$; constant-$\delta$ under average-case $\#\mathsf{P}$-hardness + $\mathsf{PH}$ non-collapse; multiplicative-error version from $\mathsf{P}^{\#\mathsf{P}} \not\subset \mathsf{P}/\mathrm{poly}$.
- No natural-proofs-type barrier is stated anywhere for stabilizer rank.

## 3. Analogous rank problems

**(a) Coherent-state rank** — Cottier–Chabaud arXiv:2604.00766 (Apr 2026). Hankel-matrix rank $\le k$ for $k$-coherent superpositions (single mode); $\kappa(|n\rangle) = n+1$; **$\kappa(|1\rangle^{\otimes n}) = n^{\Omega(\log n)}$**: a size-$r$ coherent decomposition gives a multilinear formula of size $rn^2$ approximating $\mathrm{Per}$ on the unitary group, then Raz's $n^{\Omega(\log n)}$ lower bound extended to border complexity. Conjecture $\kappa(|1\rangle^{\otimes n}) = 2^n$. Open: "can we compile Boson Sampling using qubits to leverage the algebraic complexity of the permanent to lower bound the stabilizer rank?" Template: a linear map (state $\to$ formula) sending each dictionary element to a size-$O(n^2)$ object, plus an existing superpolynomial lower bound in that model. For stabilizers the analogous model is "sums of $r$ quadratic exponential sums over $\mathbb{F}_2$", where the best explicit lower bound *is* MT's $\tilde{\Omega}(n^2)$ — the stabilizer problem is the missing algebraic lower bound.

**(b) Tensor/Waring rank barriers** — Efremenko–Garg–Oliveira–Wigderson arXiv:1710.09502: rank methods (linear flattenings) cannot prove better than $\Omega_d(n^{\lfloor d/2\rfloor})$ for tensor or Waring rank; open direction: non-linear low-degree flattenings. Razborov: no submodular progress measure on Boolean formulae proves super-linear bounds. For stabilizer rank, linear flattenings are hopeless for a product state (Schmidt rank $1$ across every cut). PSV's derivative and Labib's Gowers-rank arguments are non-linear rank measures sitting at the linear ceiling; an EGOW-style theorem for sub-additive measures on states does not exist yet.

**(c) Sums of quadratic phases / quadratic uncertainty principle.** Conjecture (FHHMOSWW 2014 open-problem list): $\mathrm{AND} = \sum_{j\le r} c_j(-1)^{q_j}$ forces $r = 2^{\Omega(n)}$; best known $r \ge n/2$ (Williams CCC 2018; Labib Thm 6.2 generalizes to $\operatorname{frank}^0_d(e(\mathrm{NOR})) \ge n/(d-1)$). Williams: $f_k \in \mathsf{NP}$ needing $\Omega(n^k)$ terms; MT Thm 1.4: mod-8 weight function needs $\tilde{\Omega}(n^2)$ even $L_2$-approximately (Chen–Williams CCC 2019 extended some exact results to approximate). PSV: stabilizer functions strictly generalize quadratic phases ($\mathrm{AND}$ has $\chi = 1$). The $T^{\otimes n}$ phase $|x|/8 \bmod 1$ is a nonclassical cubic (bits $e_1, e_2, e_4 \bmod 2$ by Lucas). MT Table 1 links $\|\cdot\|_{U^3} \to$ stabilizer fidelity (Samorodnitsky inverse theorem); 2410.24202 Thm 1.1: $\|\phi\|_{U^3}^8 \ge \gamma \Rightarrow F \ge \mathrm{poly}(\gamma)$. Gowers norms are norms, so $\|\sum_i c_i s_i\|_{U^3} \le \sum_i |c_i|$ — again only useful with bounded coefficients.

**(d) Communication-complexity rank measures** (from memory; flag): Forster's sign-rank bound; Lee–Shraibman approximate rank; Green–Sanders / Sanders spectral-norm structure theorems; Tsang–Wong–Xie–Zhang arXiv:1304.1245 for XOR-functions; Sanyal "Fourier sparsity and dimension". The stabilizer analogue would be an inverse theorem "low stabilizer rank $\Rightarrow$ large correlation with a single stabilizer state" — precisely 2410.24202 / KS with unknown quantitative form.

**(e) Waring rank of elementary symmetric polynomials.** Lee arXiv:1508.05235 (over $\mathbb{C}$; catalecticant lower bounds). No finite-field literature addressing phases rather than polynomials found.

**(f) Counting via quadratic exponential-sum decompositions.** Williams SOSA 2018; Lokshtanov–Paturi–Tamaki–Williams–Yu SODA 2017; Björklund–Kaski–Williams ICALP 2019. Upper bounds showing that "few exponential sums of quadratics" is algorithmically powerful.

## 4. Monotones, Clifford hierarchy, and why they cap at linear
- **Stabilizer nullity** (Beverland–Campbell–Howard–Kliuchnikov arXiv:1904.01124): additive, $\nu(T^{\otimes n}) = n$; does not bound $\chi$ ($|0^n\rangle+|{+}^n\rangle$ has $\chi = 2$, $\nu = n$).
- **Dyadic monotone**: additive; $O(n)$ on $n$-fold products.
- **Extent/fidelity**: $\log \xi(T^{\otimes n}) = 0.228n$; KS Thm 1 $\Rightarrow k \ge \Omega(n/\log n)$; MT $F \ge 4^{-r} \Rightarrow r \ge \Omega(n)$.
- **Barnes–Wall norm** (KS; Kliuchnikov–Schönnenbeck arXiv:2404.17677): multiplicative, $N(\phi^{\otimes n}) = 2^{\Omega(n)}$; Thm 7: $N_{\delta+\delta_0}(\phi) \le 2\chi_\delta(\phi)/\delta_0^2$. **The first monotone whose relation to rank runs the right direction for exponential bounds**; missing piece: a lower bound on $N_\delta(H^{\otimes n})$ in the approximate setting.
- **Clifford hierarchy / semi-Clifford**: no paper derives rank lower bounds from hierarchy level.

**Structural statement.** Every $\otimes$-additive monotone $M$ with $M(T) = O(1)$ has $M(T^{\otimes n}) = \Theta(n)$; to get $\chi \ge g(M)$ one needs $M(\psi) \le f(\chi(\psi))$ for all $\psi$, and every known $f$ is at least linear in $\chi$ (coefficients/cancellations of size $2^{\Theta(\chi)}$). Exponential bounds need $f = O(\log \chi)$, i.e. MT Conj 1.13 (open; 2410.24202 only conjectures the weaker lower bound $\delta_k \ge 2^{-k}/C$). If instead $\delta_k = 2^{-\Theta(k)}$, *no* single $\otimes$-additive monotone argument beats $\Omega(n)$ — an informal Razborov-submodularity-type barrier.

## 5. What this suggests about the route to super-quadratic bounds
1. **Every exact technique is T-count-transferable or linearity-blind; both cap at $n$.** A super-linear exact bound must exploit that the decomposition is a *linear* combination with *complex coefficients* of quadratic phases on *affine subspaces*. Labib's Problem 6.1 is the sharpest open technical question.
2. **The $\tilde{\Omega}(n^2)$ is a counting artefact.** "Rank of a Haar state ($2^n/n^2$) divided by T-gates to make one ($2^{n/2}$)"; both ends tight. Exit (ii), super-multiplicativity of $\chi_\delta$ on Haar$\otimes$Haar at $\delta = 2^{-\mathrm{poly}(n)}$, has no known obstruction and dodges the "rare compressible state" problem.
3. **Approximation error matters only down to $\mathrm{poly}(n)$** (KS amplification). The cleanest target may be *robust* ($2^{-O(n)}$-$\delta$) rank lower bounds for generic/explicit product states (KS Problem 58).
4. **Coherent-rank template with missing ingredient**: a non-linear "flattening" (EGOW open direction 1), e.g. a rank measure on the third derivative tensor / analytic rank of the cubic phase, sub-additive under linear combinations of quadratic phases on subspaces.
5. **Barnes–Wall route**: $N_\delta(H^{\otimes n}) = 2^{\Omega(n)}$ would be an exponential rank bound. Settling whether $\delta_k$ is $2^{-\Theta(k)}$ or $1/\mathrm{poly}(k)$ decides every fidelity/extent approach at once.
6. **Small-n data don't show an exponential onset**; no data support for conjectures about the true exponent between $\tilde{\Omega}(n^2)$ and $0.3963$.

### Flags
- $\chi(H^{\otimes 3}) = 3$ lower-bound source not located. Lee's Waring formula not extracted. §3(d) references from memory. Chen–Williams 2019 theorem not verified. §4 structural statement is a synthesis, not a published theorem.
