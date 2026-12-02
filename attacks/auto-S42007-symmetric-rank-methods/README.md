# Autonomous claim: symmetric degree-k rank methods (S42007)

Agent E (one of five parallel agents), run 1, 2026-12-02. Id block reserved: S42200 to S42239. Next free: S42200.

## Card

[[S42007]]: for linear $\Phi$ on $\mathrm{Sym}^k(\mathbb C^N)$, is there $n,k,\Phi$ with $R_k(\Phi)>(k+1)C_k^\vee(\Phi)$, i.e. does a symmetric degree-$k$ rank method with one uniform bound on symmetrised products of stabilizer states ever certify $\chi\ge3$?

## Why this card, and the link to a goal (hypothesis, not proved)

It is the only uniform-count rank method that [[S42002]] and [[S42006]] leave open. Two outcomes, both carded:
- **No** ($\rho_k^\vee(n)\le k+1$ for all $n,k$, or any bound $\rho_k^\vee\le\binom{k+2}{k}$ or similar): every uniform-count rank method, of every degree, certifies at most a constant. This completes the barrier family S42002/S42006 and closes the route for S41800 for good.
- **Yes, with growth**: the count $\binom{r+k-1}{k}\ge R_k/C_k^\vee$ allows certifying $r\approx0.29k$ when the ratio is near $2^k$. With $k\le\mathrm{poly}(n)$ and $\delta=n^{-C}$, $\|\varphi^{\otimes k}-T^{\otimes nk}\|\le k\delta$ is small, so a flat-spectrum Eckart-Young version would give $\chi_\delta(T^{\otimes n})\ge r$ at $\delta=n^{-C}$, and S41581/S41582 carry polynomial bounds at $\delta=n^{-C}$ to fixed $\delta$. So a symmetric family with ratio at $T^{\otimes n}$ above $\binom{n^{2+\epsilon}+k-1}{k}$ for some $k=\mathrm{poly}(n)$ would bear on [[S41800]]. (Mechanism to be carded as a reduction if the window turns out real.)

Note on the card's Description: "certifies rank at most about $k+1$" is the crude form; the sharp form from $\binom{r+k-1}{k}<2^k$ is $r\lesssim0.294k$ (01-barrier.md, Cor. 4.5). Either way certification grows linearly in $k$ at best, so the degree must grow with the target rank.

## What is different from the closed routes

S42002/S42006 iterate the degree-one barrier slot by slot; that loses $\rho_1^k$ and is not sharp for symmetric maps (at $n=1$, $\rho_k^\vee\le k+1<(6/5)^k$ for large $k$). Here the free set is the symmetrised products, and the natural averaging set for an upper bound is the union of 2-planes spanned by pairs of stabilizer states (on which the count $k+1$ is exact). Nothing in the S42005 notes tried that.

## Method

- M1 (bounding): extend the proof of S42002 from stabilizer states to vectors $as+bs'$ in stabilizer 2-planes: show that for every symmetric $\Phi$ some $(as+bs')^{\otimes k}$ has rank $\ge c\,R_k$ with $c$ independent of $k$ (then $\rho_k^\vee\le(k+1)/c$).
- M2 (construction): small cases ($k=2$, $n=3$; $n=2$, $k\ge3$), maps far from induced symmetric powers (an induced $\mathrm{Sym}^k\Lambda$ gains nothing: its pattern-refined count reduces to the degree-one count $R>rC$).

## Log

- 2026-12-02 run 1: read brief, literature-watch findings, the S42005 notes. WWLL lead (arXiv:2610.02172) read by a fetch agent: the normal form is $|M_t\rangle$ reached by Gaussian postselection with yield $p_\psi$; for $T$ powers the analogous step is empty (single-qubit $T$ is already the normal form, and Pauli postselection on $T\otimes T$ gives stabilizer states), and the engine after it is a linear rank method (closed by S42002). Not pursued.
- 2026-12-02 run 1: claimed S42007 (draft pull request 19; no collision with 15-18).
- 2026-12-02 run 1: own idea, M3 "directional degree" (a pattern-refined method, item 4 of 01-barrier.md Sec. 6 of the S42005 round). If a degree-$k$ form $f$ has degree at most $d$ along every stabilizer direction ($\partial_s^{d+1}f\equiv0$ for all $s$), then $f(\sum_{j\le r}c_js_j)$ has degree $\le d$ in each $c_j$, so $f$ vanishes on $X_r$ when $k>dr$. Equivalently $\psi^{\otimes k}\in J_k:=\mathrm{span}\{s^{d+1}\cdot y\}$ when $\chi(\psi)\le r<k/d$. Needs a form of degree $d+1$ vanishing on all stabilizer states, so $d+1\ge4$ (3-design), and I believe $d+1\ge5$ (the 4th moment of stabilizer states has full support on $\mathrm{Sym}^4$: both Clifford irreps get positive weight, $\langle\Pi_4\rangle_s=1/N$); by counting, $d+1\lesssim n/2+O(\log n)$ suffices. Dimension count: $\dim J_k\le|S|\binom{N+k-d-2}{k-d-1}$, a vanishing fraction of $\mathrm{Sym}^k$ for $k$ up to exponential in $n$, so no a priori cap. Robust form: $\mathrm{dist}(T^{\otimes mk},J_k)>ek\delta$ gives $\chi_\delta(T^{\otimes m})>k/d$; at $k=\mathrm{poly}(m)$, $\delta=m^{-\ell}$ this would feed S41581 and give S41800. Sent to a third agent.
- 2026-12-02 run 1: all three agents back. S42007 not settled: `01-bound.md` (no bound better than $\rho_1^k$; submultiplicativity, rigidity, small cases), `02-construct.md` (no construction; equivariant flattenings have $C\ge R$). M3 worked as a method: `03-directional-degree.md` (certificate verified, fat-point form, explicit sextic from the GNW anti-identity, no constant ceiling, frame bound). I wrote `04-reduction.md` (DD implies S41800 with S41581's constants checked from its card, monotonicity from S41577; DD' implies DD). Scripts the agents wrote were not run and are deleted (no card needs them).
- Carded: S42200 certificate (proved), S42201 sextic (proved, corollary of GNW), S42202 Conjecture DD (stated), S42203 DD implies S41800 (proved), S42204 no constant ceiling (proved), S42205 Conjecture DD' (stated), S42206 DD' implies DD (proved). Attempts added to S42007 and S41800. Next free id: S42207.
- Literature (web, 2026-12-02): searched for vanishing forms on stabilizer states (only GNW's six-copy anti-identity test, 1712.08628), for fat points or Waldschmidt constants with stabilizer rank (nothing), for apolarity or inverse systems in stabilizer-rank lower bounds (nothing; Peleg-Shpilka-Volk use directional derivatives of quadratic phases, Lovitz-Steffan number theory). No prior use of the certificate found.
- Two independent fresh-context referees on S42200, S42201, S42203, S42204, S42206 (S42203 concludes a goal): both Correct on all five (`05-referee-A.md`, `06-referee-B.md`). Recorded; minor wording from the referees applied to the S42203 Description, the S42204 title and a notation line in 04.
- Pull request 19 marked ready. Next claim, if any, is a new pull request: the natural one is Conjecture DD' (S42205): compute or bound the spectrum of the Clifford-twirled fat-point frame, small $n$ first.
