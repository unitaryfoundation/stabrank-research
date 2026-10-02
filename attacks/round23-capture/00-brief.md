# Round 23 brief: superquadratic robust lower bounds for $D^n_3$ / $D^n_5$

**Goal.** Prove $\chi_\delta(D^n_k)=\Omega(n^{\beta})$ with $\beta>2$, at polynomially small error $\delta=n^{-O(1)}$, for $k=3$ or $k=5$.
- Constant $\delta$ is even better, but it is not needed.
- A result with $\beta>2$ on a *natural restricted class* of approximants is also valuable, if the class is strictly larger than the known ones.
- Why it matters (`writeup/dicke/main.tex`, section "transfer", around line 150 and the abstract): $D^n_k$ has $T$-count $\tilde O(kn)$, so such a bound gives $\chi(\ket T^{\otimes m})=\tilde\Omega(m^\beta)$ for the exact rank. Any $\beta>2$ beats the Mehraban–Tahmasbi record $\tilde\Omega(m^2)$ (arXiv:2305.10277).

## Notation
- $\Lambda_k=\{x\in\F_2^n:\lvert x\rvert=k\}$ and $D^n_k=\binom nk^{-1/2}\mathbf 1_{\Lambda_k}$ (normalised).
- A stabilizer state is $s=2^{-d/2}i^{\ell(x)}(-1)^{q(x)}\mathbf 1_A(x)$, with $A$ affine of dimension $d$, $\ell$ linear over $\Z_4$ and $q$ quadratic over $\F_2$.
- **Capture:** $\mathrm{cap}_M(\psi)=\max_{\lvert S\rvert=M}\lVert P_S\psi\rVert^2$, where $P_S$ projects onto the span of $M$ stabilizer states. Then $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M\ge1-\delta^2\}$ exactly (paper, capture section, `thm:capture`).
- **Fidelity:** $F(D^n_k)=\rho(\Lambda_k)\binom nk^{-1}=\Theta_k(n^{-k})$, where $\rho(L)=\max_A\lvert A\cap L\rvert^22^{-\dim A}$ (`lem:flatF`, `thm:fidelity`). Parity subcubes are the extremisers for $k=1,2$, and for $k\ge3$ with $n\le8$.
- **Program:** a bound $\mathrm{cap}_M(D^n_k)\le CM^aF$ gives $\chi_\delta\ge\Omega(n^{k/a})$. We need $a<3/2$ at $k=3$, or $a<5/2$ at $k=5$.
  - Weaker forms also suffice. For example, $\mathrm{cap}_M\le C M^{a} n^{-b}$ with $b/a>2$.
  - So does any argument showing $M\ge n^{2+\epsilon}$ states are needed to capture a constant fraction.

## Known facts (do not re-derive; cite)
1. **Not orthonormal.** $\mathrm{cap}_M\le MF$ holds iff the states are orthonormal. At even $k$ it fails by $32/31$, through disjoint 6-sets meeting at the origin. At odd $k$ that construction is impossible, because the extremal support avoids the origin.
   - Surviving tools: the Gershgorin bound $\mathrm{cap}_M\le MF/(1-\theta)$ and $\mathrm{cap}_M\le F\,\Xi(M)$.
2. **Robust dimension–coverage** (`sec:dimrobust`, `thm:dimcoverage`): $\sum_l2^{d_l/2}\ge(1-\delta^2)\binom nk/\sqrt{\rho_k}$. So terms of affine dimension $O(1)$ force $\Omega_k(n^k)$. Only terms of dimension $\gtrsim\log n$ matter.
3. **Disjoint supports:** $\chi_\delta\ge(1-\delta^2)/F$. **Components of the overlap graph of size $\le2$:** $\chi_\delta\ge\lambda_{\min}(G)((1-\delta)/(1+\delta))^2/F$ with $\lambda_{\min}\ge1-2^{-1/2}$.
4. **Straightening / $\Lambda^+(r)$** (`sec:straighten`, around lines 1020–1045): it provably cannot beat the record for $k\le4$, because $\beta^\ast\ge1.0458$. At $k=5,6$ it would give $n^{2.444}$ and $n^{2.933}$ if $\Lambda^+(r)\ge r^{-\beta^\ast}$. It is open.
5. **Round 21** (`attacks/round21-D2/`, exact $\chi(D^n_2)$; start with `REPORT.md` top, `41-synthesis.md`, `55-synthesis-v2.md`):
   - Kerdock-dual clusters capture a stabilizer state on a $d$-flat at $\approx N^22^{-d}$, which is **quadratic amplification** and sharp on flats (routes 40, 42, 67). **Whether coherent amplification happens on $\Lambda_k$ is the central question of this round.**
   - One common-support cluster of $p$ post-R5 pieces captures $\le4p^22^{-d}$ (route 42, Thm 18.2).
   - Pairwise overlap data cannot decide capture (route 52, Prop 8.1). A global uncertainty statement is needed: partial Gauss sums over coset ∩ support.
   - The CCP ("$N$ pieces capture $\le CN^22^{-d}$") is the unifying open core (REPORT UPDATE 52–57).
   - Counting and coverage arguments stall at linear, because they do not price the *junk*: the off-layer mass of high-dimensional terms, which other terms cancel.
6. **Norm-exponent dichotomy:** a robust mechanism must be an affine restriction up to $O(1)$ generators, and restriction recursions only add constants. So think one-shot and global.

## Rules for agents
- **Pure-reasoning agents: use only Read, Write and Edit. Never use Bash, Grep, Glob or any other tool** (they trigger permission prompts that interrupt the user). To find something in a file, Read it with offset/limit.
- Write your report to your own file `attacks/round23-capture/NN-name.md`. **Append in small pieces** (edit or rewrite at most about 150 lines at a time): long single outputs crash on the output limit.
- Keep a short "Status" line at the top of your file, and update it as you go.
- Label every claim **Proved** (full proof in the file), **Sketch**, **Conjecture**, or **Refuted**.
- Check each new hypothesis against adversarial families before relying on it. Round 21 lost many conjectures to explicit counterexamples: nested chains, the Fibonacci plane chain, Kerdock duals, the path basis, and rigid 3-dimensional subspaces.
- Math in `$...$` (Obsidian vault). No Unicode math symbols.
- Finish with a section "Hand-back": main results with labels, the best exponent obtained, what the next step should be, and what you need from other routes.
