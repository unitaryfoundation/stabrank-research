# Round 18 brief: 15 routes of pure-math tinkering (2026-09-19)

**Rule (from the user): no computation at all.** No Python, no C++, no shell arithmetic, no numerical tools. You may run commands only to *read* repo files and to append to your own report. Hand calculation, proofs, explicit identities checked by hand. The user's words: "just try stuff if you think it can have an impact, that is probably how you will make a breakthrough." So be bold. Try constructions, not only barriers. A wrong-but-interesting idea logged honestly is better than silence.

**Goal.** Beat the exponent of Qassim–Pashayan–Gosset: $\chi(T^{\otimes n})=O(2^{\alpha n})$ with $\alpha=\log_23/4\approx0.3963$ (from $\chi(\mathrm{cat}_6)=3$ + gluing). Second-best outcome: a new *mechanism* with a rate formula, even if its first instance does not win, or a proof that a natural class cannot win. Third: new exact bounds.

**Read first (in this order):**
1. `attacks/round18-pure/README.md`. This is the coordinator's entry of this round: heterogeneous recursions $T^{\otimes n}=\sum_jF_j(T^{\otimes m_j})$, the Galois span lemma, the $XX$-contraction, Pauli-projection bounds, the complement bound, the Fibonacci kill, and the 4 open patterns at $n=6$.
2. `attacks/round16-ideas/00-brief.md`, which lists known values, targets and conventions.
3. The synthesis at the end of `attacks/round16-ideas/README.md`, which lists what is already capped. Do not redo those.
4. Anything else in the repo your route needs, e.g. `writeup/tclass/note.tex`, `attacks/round16-ideas/NN-*.md`, `attacks/round16-qutrit/README.md`.

**Known values.**
- $\chi(T^{\otimes n})=1,2,2,3,4,6,6$ for $n=0..6$; $7\le\chi(T^{\otimes7})\le9$; $\chi(T^{\otimes8})\le12$; $\chi(T^{\otimes9}),\chi(T^{\otimes10})\ge8$.
- $c_m=\chi(\mathrm{cat}_m)=1,1,2,2,3,3,6,6$ for $m=1..8$; $7\le c_9\le c_{10}\le9$.
- $\nu(T^{\otimes5})=3$, $\nu(T^{\otimes6})\ge5$, $\nu(T^{\otimes7})=6$.

**Notation.** $\ket T=\ket0+\omega\ket1$ with $\omega=e^{i\pi/4}$. $T^{\otimes n}=\mathrm{cat}_n+\omega D_n$, where $\mathrm{cat}_n=\sum_{\lvert x\rvert\ \mathrm{even}}i^{\lvert x\rvert/2}\ket x$ and $D_n=\sum_{\lvert x\rvert\ \mathrm{odd}}i^{(\lvert x\rvert-1)/2}\ket x$. The QPG decomposition is $\mathrm{cat}_6=\tfrac{-1+i}2E_6+\tfrac{-1-i}2K_6+2(\ket{0^6}-i\ket{1^6})$. Gluing: $\langle\mathrm{cat}_2\rvert=\bra{00}-i\bra{11}$ contracting one qubit each of two cats (or of $T$ and a cat) gives $\langle\mathrm{cat}_2\rvert(T\otimes\mathrm{cat}_a)=T^{\otimes(a-1)}$.

**How to work.**
1. Your report is `attacks/round18-pure/NN-slug.md` (number and slug in your prompt). **Create it immediately** with a title and your plan, then **append a dated entry after every significant step**. The session may die at any time.
2. Math in LaTeX: `$...$` inline, `$$...$$` display on its own lines, no Unicode math symbols, `\lvert` in tables. The folder is an Obsidian vault.
3. Label every claim **Proved**, **Sketch**, **Heuristic** or **Conjecture**. Verify claimed decompositions amplitude by amplitude (weight classes / orbits) or structurally. Be adversarial with yourself: most past "breakthroughs" were normalisation errors, $\omega$ vs $i$, non-affine supports, non-quadratic phases.
4. Stabilizer test: affine support $A$, amplitude $\propto i^{\ell(x)}(-1)^{q(x)}$ on $A$ with $\ell$ linear (0/1 lifts), $q$ quadratic.
5. Do not propose computer searches as your main output (list at the end which small computation would settle things).
6. End with **Verdict**: best outcome, status, confidence. Final message to the coordinator at most 250 words.
