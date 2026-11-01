# L07 report: higher-order Fourier analysis and flattenings

Line L07, ids S4510-S4518 used. Proofs: `L07-note.md`. Cards: `cards-L07/`.

## Verdict

No flattening of Cayley type beats $n^2$. On every pair of sets the rank version proves at most $\mathrm{fs}\ge2$, and the Smith-length version, used with the global depth, at most $O(n)$. The only way out is a low effective depth on a small set, and that needs a dependence among the phases on that set which nothing forces.

No bound beyond $n^2/\log n$ was obtained for $Q(n)$ or $\mathrm{fs}(D^n_k)$.

## What I tried

1. Cayley rank: $M_f(a,b)=f(a+b)$ on low-weight sets, Johnson-scheme targets.
2. Smith length over $R$: $\ell_m$ subadditive, Reed-Muller filtration of $(-1)^{a^TSb}$. This is the Croot-Lev-Pach method over $R$.
3. Third multiplicative derivative: quartic binomials on phases.
4. Slice and partition rank of $f(a+b+c)$.
5. Effective depth on sets with few cubes (6-independent sets), and the independent case.
6. Reduction modulo $\pi$: the symbol of a phase, top-level equations, group-algebra form.
7. Dual witnesses: one phase orthogonal to all terms.

## What I proved

- **S4510.** The $R$-span of all phases is $L_n=\{f:v(f_T)\ge|T|\}$. So the least depth at lattice level is exact. Lemma 1.1.
- **S4511, barrier.** On a down-set (balls, subcubes, subspaces, the cube) and affine images, $\phi^*=i^{|x|}$ has Smith exponents $\{2|T|\}$ and dominates every element of $L_n$ in Smith length. So the Smith test is satisfied with $s=1$. Theorem 1.4, Corollary 1.5.
- **S4512, barrier.** For all $A,B$ some phase has rank at least $|A||B|/(|A|+|B|-1)$. Rank subadditivity never gives more than $\mathrm{fs}\ge2$. Random symmetric form, second moment. Theorem 2.1.
- **S4514, barrier.** For all $A,B$ the Smith test at depth $D$ gives at most $2(D+1)/(D+1-\log_2\rho)$, so at most $2(n+1)$ for $D\ge n$. Hadamard on a minor, then Markov. Theorem 2.2.
- **S4513, trade-off.** Effective depth $\mathcal D_E$: if phases are independent on $E$ it is the global depth; cubes in $E$ force a lower bound; and
  $\mathrm{rank}_{\mathbb F_2}M_t^{A,B}\le s(d+1)\binom n{\le\lfloor d/2\rfloor}$ for $d=\mathcal D_{A+B}$. Proposition 3.1. For a 6-independent $A$, cubes through 0 in $A+A$ have dimension at most 2 (Lemma 3.2). So effective depth at most 3 on $A+A$ with $|A|=n^{3+\epsilon}$ would give $s\ge n^{2+\epsilon}/8$. This is a conditional statement with a precise hypothesis, not a bound.
- **S4515.** The reduction mod $\pi$ of a phase is the vector of principal minors, $\rho(\phi)=\sum_T\det(\bar S_T)\xi^T$, multiplicative. A depth-$n$ decomposition of $\delta_0$ has $\sum_{j\in J}\det(\bar S_j)_T=\mathbf 1[T=[n]]$, and every symmetric $H$ has an odd number of $j$ with $H+\bar S_j$ nonsingular. This is the determinant form of the symbol in S4374. Propositions 4.1, 4.2.
- **S4516.** If the forms generate a group whose products are independent up to degree $e_0$, a word reaching $\mathfrak m^{2e_0}$ has at least $2^{e_0}$ terms. Tight on the tensor decomposition. Theorem 4.3.
- **S4517, barrier.** Some set of $0.64n^2+O(n)$ phases has no common orthogonal stabilizer state. So any proof by a single stabilizer witness stops at that size, for every target. In general a witness family reaching $s$ has $\log_2|\mathcal T|\gtrsim s$. Theorem 5.1.
- **S4518.** Any $\lceil n/2\rceil$ phases have a common orthogonal phase, so $\mathrm{fs}(|0^n\rangle)\ge\lceil n/2\rceil+1$ for complex phases, against $\lceil n/3\rceil+1$ in S3444. Small $n$ only. Theorem 6.1.

## What failed and why

**Cayley rank.** Target and phase ranks live on the same scale. $M_\phi=D(-1)^{a^TSb}D$ with $S$ free has full rank up to a factor 2 on any set. The large Johnson rank is matched at once. Tight configuration: $\phi^*$ on any down-set.

**Smith length.** On $\Lambda_{\le u}$, $\delta_0$ needs depth $2u$ exactly from the cube in $\Lambda_{\le2u}$, and $\phi^*$ has exponents up to $2u$. The inequality is satisfied with one term, and almost with equality: the excess is $\sum_{i<u}\binom ni(2u-2i)$, independent of $m$.

**Effective depth.** The question of the line. If phases stay independent on $E$, the coefficients on $E$ are the global ones, so effective depth is global depth, at least $n$ for $\delta_0$, and S4514 applies. Since a useful bound needs $|A|>s$, we have $|E|>s$, and independence on $E$ cannot be excluded. So an upper bound on $\mathcal D_E$ is in that case a global depth law, which by itself with $D\ge n$ gives at least what the flattening gives. Precisely: a law $D\le f(s)$ gives $f(s)\ge n$ directly, whereas the flattening gives only $f(s)\ge cn/\log n$. Effective depth is a parameter of the decomposition, not of the set.

**Tensors.** On the whole group, slice and partition rank equal $|\mathrm{supp}\hat f|$, so phases of full bilinear rank are maximal and the test is void. On proper subsets (tricoloured sum-free sets) I have no analogue of S4512. This case is **not decided**. The analytic rank of one phase is just its bilinear rank (S3741). The tensor with content is $(\bar S_j)_{j\le s}$ in $\mathbb F_2^n\otimes\mathbb F_2^n\otimes\mathbb F_2^s$; Step 1 of S4518 is a statement about it, but I did not pursue its partition rank.

**Third derivative.** The binomial quartics cut out exactly the finite set of phases (note, end of Section 3). I found no linear flattening of low rank on all phases built from them. Their $\pi$-adic shadow is $M_\phi\in L_{2n}$, already used in S4511. I do not claim that no such flattening exists: for general linear maps $\mathcal M$ I have no barrier.

**Level one.** $r(n)$, the least number of symbols summing to $\xi_1\cdots\xi_n$, satisfies $\lceil n/2\rceil+1\le r(n)\le2^{\lceil n/2\rceil}$, with $r(1)=r(2)=2$, $r(3)=r(4)=4$. For real symbols $r(6)\in\{6,8\}$ (Lemma 4.2a); for all symbols only $r(6)\in\{4,6,8\}$. I could not settle it, and could not prove $r(n)$ super-quadratic. Even if I could, it covers only depth exactly $n$: for $D>n$ the top level is a relation, and symbols cancel in pairs ($\phi$ and $\phi\chi$ share a symbol), which is how flats arise.

**Scope of the barriers.** S4512 and S4514 cover subadditivity with $\max_\phi$ over all phases. They do not cover an argument that exploits which phases occur. S4517 covers witnesses of low description length only.

## An observation, heuristic

The same exponent appears a third way. In S4516 general position can hold up to degree about $n^2/(4d)$, and with $d\approx s$ this reads $s\log_2s\gtrsim n^2$, the uncertainty bound. S4517 caps single witnesses at $n^2$ too, because there are $2^{n^2/2}$ phases. In both, $n^2$ is the log-size of the phase group. That suggests that beating $n^2$ needs an argument that does not treat the phases as a generic set of size $2^{n^2/2}$.

## Most promising next step

Decide $r(n)$: the coset minimum weight of $\ker\Theta$ in the group algebra of $\mathrm{Alt}_n(\mathbb F_2)$, starting with $r(6)$ by exhaustive computation. It is a clean finite problem. If $r(n)=2^{\lceil n/2\rceil}$ holds, the proof must handle words whose leading form dies in the relations $z_{kl}z_{km}$, $z_{kl}z_{mp}+z_{km}z_{lp}$, which is exactly where general position fails and where the $n^2$ exponent could break. If instead a polynomial-size solution exists, it would be a new structured near-decomposition of $\delta_0$ at the top level, and it would explain why the depth route is hard. Either answer is informative, and neither needs anything about the complex numbers.

The second candidate is S4513 with the dependent case: find a natural class of decompositions forced to be dependent on some 6-independent $A+A$.
