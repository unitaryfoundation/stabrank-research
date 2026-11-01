# L06 report: transfer to the real rank

Line: work on $F_B(y)=\sum_{|x|=k}i^{x^TBx}(-1)^{x\cdot y}$, whose minimum fs over $B$ is $\chi(D^n_k)$ up to a factor 2. Proofs: `L06-note.md`. Cards: `cards-L06/`, S4500 to S4509.

## Verdict

No superquadratic and no cubic bound for $\min_B\mathrm{fs}(F_{B,k})$. No bound above linear for the true rank. What I have: sharp reductions (what must be proved, and for which $B$), a barrier that is independent of the uncertainty function, exact small cases, and a cubic bound at $k=3$ for rank-separated decompositions.

## What I proved

**Reductions.**
- S4500. The minimum over $\mathrm{Sym}_n$ in S4260 can be replaced by any universal family: for example the $2^n$ matrices $\mathrm{Tr}(\lambda\theta_j\theta_l)$, which are Hankel in a polynomial basis. Size $2^n$ is the right order.
- S4501. Same for $\mathrm{Alt}_n$ at factor $3$, with an explicit Kerdock family.
- S4502. A lower bound on fs for a fraction $\delta$ of $B$ gives $\chi>\frac\delta2\min$. The median of fs over $B$ lies in $[\chi,4\chi-1]$. So $B$ may be assumed generic, and only generic $B$ matters.
- S4503. One matrix $B_0$ works for every permutation-invariant target, at the price $1+T_n\approx n^3/6$: $\chi(D^n_k)\le\mathrm{fs}(F_{B_0,k})\le(1+T_n)\chi(D^n_k)$. A random $B_0$ works with probability $\frac12$ at twice the price. So "$\mathrm{fs}(F_{B_0,k})\ge n^{5+\epsilon}$ for one fixed sequence" implies S0622 at $k$.

**Barriers.**
- S4504. For generic $B$, $\mathrm{pk}(F_{B,k})\le O_k(n^{k-1})$, and $O(n)$ at $k=2$. For every decomposition, a set of $B$ of density at least $\frac14$ has both fs $<4M$ and this small peak. Every valid uncertainty function has $\Phi(s)>s^2/4$. So a peak argument proves at most $O_k(n^{(k-1)/2})$. For $k\le5$ no uncertainty principle, even with $Q(n)=2^{n/2}$, reaches $n^{2+\epsilon}$ this way. The obstacle is the peak, not $\mathcal B$.
- S4506. For any family of Lagrangian frames of average cost $\kappa$ on all stabilizer groups, the average peak is at most $\kappa\binom nk$. This is Fact 7 for all frames.
- Note Section 9. Level sets extract $n$ bits on the Walsh side (Warning's theorem), but they are capped at linear: $\sum_ju_j$ has a level set of density $2^{1-n}$ with fs at most $\lceil2n/3\rceil$.
- Note Remark 9.2. Depth, top-degree valuation and Cayley rank are vacuous on the Walsh side, and I say why.

**Trade-off.** S4505. Lagrangians of type $t$ interpolate S2322 ($t=0$) and S4394(A) (all $d_l\ge t$): $\mathcal B_{\mathrm{DP}}(\lfloor\sum_l(2+2^{t-d_l})\rfloor)\ge2^t/\binom nk$. So low-dimensional terms are allowed at the price $2^{t-d_l}$, and that price is exact on $|0^n\rangle$.

**Subclass.** S4509. If all pairwise rank distances are at least $2\log_2(2s)$, then $s>1/(2F(D^n_k))$. For $k=3$, $n\ge10$: $s>\frac4{225}\binom n3$ for every $B$. So a decomposition of $F_{B,3}$ below that size has two phases at rank distance below $2\log_2(2s)$. This is S1710 and S0063 in Walsh form, and it keeps the full $\binom nk$ at generic $B$, where the peak is small.

**Exact cases.**
- S4507, $k=1$. $F_{B,1}$ sees only the diagonal, with $p$ entries $1$ and $q$ entries $i$. $\lceil n/2\rceil\le\mathrm{fs}\le\min(p,q)+\lceil\frac23|p-q|\rceil$, and $\mathbf W_1(n)=\lceil n/2\rceil$. $\mathrm{fs}(\sum u_j)=1,2,2,3$ for $n\le4$, so alternating $B$ is strictly worse at $n=4$. Key identity: $u_1+u_2+u_3=2\mathrm{Maj}+u_1u_2u_3$.
- S4508, $k=2$. $\mathbf W_2(n)=\chi(D^n_2)=1,2,2,2,3$ for $n=2,\dots,6$, so the factor 2 of S4260 is not lost there. The witness at $n=5$ is the 5-cycle: it acts on $E_5\cong\mathbb F_{16}$ by $\alpha+\alpha^{-1}$.
- Note Lemma 8.2. $\mathrm{fs}(fg)\le\mathrm{fs}(f)\mathrm{fs}(g)$. At balanced diagonal $B$, $F_{B,2}=\frac12F_{B,1}^2$ is $\sim\frac14\binom n2$ orthonormal phases, the low-weight characters of $\mathbb Z_4^{n/2}$ under the Gray map.

## What fs statement implies a superquadratic $\chi(D^n_k)$

Each of these implies S0622 at $k$, hence S0023 by S0623: $\mathbf W_k(n)\ge n^{2+\epsilon}$; $\mathrm{fs}(F_{B,k})\ge n^{2+\epsilon}$ on density $n^{-\epsilon/2}$ of the Hankel family; $\mathrm{fs}(F_{B_0,k})\ge n^{5+\epsilon}$ for one fixed $B_0$ of S4503; rank-attaining decompositions having Gram $\lambda_{\min}\ge s^{-\theta}$ with $\theta<\frac k2-1$.

**Simplest open case.** The random bilinear form $G(u,v)=\sum_{j,l}a_jA_{jl}b_lu_jv_l$ with $A$ a uniform $m\times m$ sign matrix and $a,b\in\{1,i\}^m$. If $\mathrm{fs}(G)\ge m^{1+\epsilon}$ with probability $m^{-\epsilon/2}$, then S1125 follows. More than half of these forms have fs at most $4\lceil m/2\rceil^2-1$. The linear lower bound is all that is known. The question is whether a random bilinear form in $\pm1$ variables is a sum of $O(m)$ quadratic phases. Smallest instance: the $3\times b$ form.

## Why $k=2$ resists

1. $F_{B,1}$ has two parameters up to $S_n$; $F_{B,2}$ carries a generic graph, and S4502 says the generic graph is the object.
2. The $k=1$ proof kills one term per two qubits, which is exact there. Descent certifies only $\frac Lqn$. Quadratic needs a Pauli shared by $\Omega(n)$ terms (S0336), and nothing forces one.
3. The peak of generic $F_{B,2}$ is $O(n)$ times the average, the same as for $n$ orthonormal phases. So value-distribution tools cannot separate it from fs $O(n)$.
4. $\Lambda_1$ is affinely independent and orthogonal pairs are optimal at every $n$. $\Lambda_2$ has 2-flats, and at small $n$ the optimum uses two high-rank, non-orthogonal sieve phases, with Walsh support on weights $\equiv2\pmod4$. Junk is empty or one point up to $n=6$. At $n=7$ it is a full layer, and the rank jumps from $3$ to at least $5$ (S0328). The remaining issue is truncation to low degree.

## What failed

- Any bound through $\|F_B\|_\infty$: S4504, S4506.
- Partial Walsh frames with a large peak: they cost $2^t$ on low-dimensional terms, and gaps in the dimension profile would be needed. A gap of length about $2\log_2M$ suffices in the dispersed regime, but pigeonhole forces one only for $M<n/(2\log_2n)$, below the known linear bound.
- Random restriction to subcubes: terms with flats through low-weight points, or with many low-weight points, survive. $W_n$ on the odd flat shows this.
- Counting: the family $\{F_{B,k}\}$ has $2^{O(n^2)}$ members, about the number of phases. Random signs on the monomials would give $\binom nk/O(n^2)$, but they are not of the form $F_{B,k}$.
- $\mathrm{pk}=O_k(n)$ for generic $B$ at all $k$: expected, not proved. The bounded-differences proof gives $n^{k-1}$.
- A sharper loss in S4503 than $n^3$: it needs a bound on how much of an $S_n$-type class one Lagrangian can contain.
- Exact $\mathrm{fs}(\sum_{j\le n}u_j)$ for $n\ge5$: open between $\lceil n/2\rceil$ and $\lceil2n/3\rceil$.
- An attempt at $\chi(D^n_2)\ge(\frac23-o(1))n$ via two terms sharing a Pauli: it breaks on pairs sharing only pure-$Z$ stabilizers, that is, clusters on one small flat. Not claimed.

## Most promising next step

Attack the random bilinear form directly. By S4502 one may take $A$ random, and the proof need only hold with small probability. Concretely: fix $v$, read $G(\cdot,v)$ as a weighted $W$ with weights $Av$, and study how the $s$ phases can serve all $2^m$ weight vectors. Each phase is $\alpha_l(u)\rho_l(v)(-1)^{u^TC_lv}$. Double counting (note Proposition 10.1, no card) gives $\sum_l(\dim\pi_L(A_l)+1)\ge m\lceil m/2\rceil$, which is quadratic when the flats project to small dimension on one side, and linear otherwise. At the other extreme, terms maximally entangled across the cut are covered by the operator bound of S3421, which gives $m^2/\log m$. The missing piece is the middle. A dichotomy "low cross rank or high cross rank, with no gap needed", at $m\times m$ or even $3\times b$, would be the first superlinear or slope-beating result at $k=2$.
