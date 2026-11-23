# Round 48, wave 2: nine follow-up lines

Coordinator brief, 2026-11-07. Same rules as `00-brief.md`: pure reasoning, no Bash, no computation, no coefficient control. Read `00-brief.md` first, then the round-48 note your line builds on (named below), up to its Hand-back and the cards it cites.

Line $NN$ (11 to 19) writes `NN-<slug>.md` and owns ids S6500+20(NN-11) through S6519+20(NN-11).

**11 Complement covering $h(n,c)$** (from line 01, S6306–S6308).
- $h(n,c)$ is the least number of $c$-dimensional subspaces of $\mathbb F_2^n$ such that every codimension-$c$ subspace is complementary to one of them. Known: $\max(c,n-c)+1\le h(n,c)\lesssim2c(n-c)$.
- Decide whether $h(n,n/2)$ is $n^{1+o(1)}$ or $\Theta(n^2)$. Use field-structure constructions such as multiplicative shifts in $\mathbb F_{2^n}$, spreads, and Gabidulin/MRD codes; also the polynomial method and the dimension-counting lower bounds.
- $n^{1+o(1)}$ for all $c$ caps every flat-supported witness class at $n^{2+o(1)}$.

**12 LL3, algebraic half** (from line 02, S6323–S6327). Is the 2-divisibility gap $\gamma$ linear in partition rank, i.e. is $\mathrm{hp}\ge c\,\mathrm{PR}$? Here $\mathrm{hp}$ is the largest $k$ such that some $3k$-dimensional subspace has odd $\mathrm{pf}_3$. Either find 3-forms with $\mathrm{hp}=o(\mathrm{PR})$, or prove the linear bound. The diagonal form $\sum x_iy_iz_i$ and random forms are the test cases.

**13 LL3, analytic half** (from line 02, S6329, S6337, S6339). Attack the local-limit hypothesis LLH through its inverse Littlewood–Offord form: random quadratic sign patterns against weights that are odd multiples of one power of 2. Prove it, or find the structure that defeats it.

**14 The 16-letter rank $r^{(c)}(k)$** (from line 04, S6366–S6371). This survivor is $D_{4,k}$: witness space $\mathrm{Sym}^k(\mathbb C^{16})$, target $w_0^k$.
- Seek either a collapse construction (S6370: is $r^{(4)}(j)=3$ for some $j$?) or a superlinear lower bound (S6371).
- Compare it with line 10's generic-frame class S6487.

**15 Pairing half of rank-$\rho$ certificates** (from line 05, S6385–S6391). Annihilators exist in the worst case, so the question is S6390: does $T^{\otimes n}$ avoid every $\mathrm{cl}_{n^{\epsilon'}}(S)$ with $|S|\le n^{2+\epsilon}$? Use Clifford covariance and $\mathbb Q(i)$-rationality of $\mathrm{cl}_\rho$. Either find structure forcing the pairing, or find a structured adversary that meets the §3.5 constraints.

**16 CSS rank of the inner-product state** (from line 08, S6448, S6449, S6453). Is $\kappa(h)$, the CSS rank of $(-1)^{y\cdot z}$ on $2h$ qubits, exponential? Known: $\kappa(1)=2$, $\kappa(2)\ge3$, $\kappa(h)\le2^h$. Settle $\kappa(2)$ and $\kappa(3)$ by hand, then attack growth: bent-function Fourier flatness against affine-support terms, and the $\mathbb F_2$-linear structure of the free class.

**17 Generic-frame product families** (from line 10, S6485–S6490). Witnesses are $d$-dimensional linear families of product vectors in generic per-qubit frames.
- Prove or refute the claim that generic frames avoid every known collapse: transversal tensor powers, multiplicativity, Galois descent.
- Seek a lower bound on $\rho_d(n)$ for $d=3,4$ that uses genericity, for instance through degenerations or specializations.

**18 Fidelity versus rank** (from line 03, S6343, S6350). Question F: is the stabilizer fidelity of a cubic phase state at least $\chi^{-C}$? For $T^{\otimes n}$ the fidelity is exactly $\cos(\pi/8)^{2n}$, so F would give an exponential bound.
- Test F on Dicke states, cat states, hypergraph states and sums of few stabilizer states.
- Prove it for restricted classes, or find a family with rank $r$ and fidelity $r^{-\omega(1)}$.

**19 Prove that $r(n)$ is bounded** (S6145, S6226). Exact computation (verified over $\mathbb Q(i)$) gave $r(3)=r(4)=3$, $r(5)=4$, $r(6)=3$. Also $r(2m+1)\le2r(2m)$.
- At $n=4$: $\ell^4=E_2^2+iO_2^2+2\zeta E_2O_2$.
- At $n=6$, three independent forms spanning a space that contains $E_6,O_6$ come from one quotient bucket. Their weight-layer sums $E(w)$, $w=0..6$, as Gaussian integers, are:
  - $(1,\,-1-i,\,5i,\,0,\,-5,\,1+i,\,-i)$
  - $(1,\,-1-i,\,-i,\,-2+2i,\,1,\,1+i,\,-i)$
  - $(1,\,1+i,\,i,\,-8+8i,\,-1,\,-1-i,\,-i)$
  - $(1,\,-3-3i,\,-3i,\,4-4i,\,3,\,3+3i,\,-i)$
  - $(1,\,-3-3i,\,9i,\,8-8i,\,-9,\,3+3i,\,-i)$
- Steps: identify stabilizer states with these forms; find the pattern in the $\rho$-picture (`attacks/round47-certificates/11-S6145-brief.md`); generalize it to every even $n$. A proof that $r(2m)\le C$ kills every block-symmetric witness space with a constant number of blocks (S6191, line 04's S6367).
