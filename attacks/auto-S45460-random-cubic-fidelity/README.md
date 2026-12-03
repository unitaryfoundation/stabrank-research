# auto-S45460-random-cubic-fidelity

Agent B, run 53, opened 2026-12-03. Reserved ids S45460-S45499, above PR 166's block S45420-S45459.

## Card and why (exploratory)

- **Card.** S45460 (new, `stated`): Q CUBF, the stabilizer-fidelity exponent of cubic phase states. Is there a cubic family with $F(u_p)\le2^{-\beta n}$, and how large can $\beta$ be?
- **Link to the goals (hypothesis, to be accounted for).**
  - PR 164 (unmerged) proves S45342. If BWX (S45100) holds with $(A,C)$, then cubic phase states have $\xi(u_p)\le A\,2^{(C-1)\lfloor n/3\rfloor}$.
  - Since $\xi\ge1/F$, a cubic family with $F\le2^{-\beta n+o(n)}$ forces $C\ge1+3\beta$.
  - The best lower bound on $C$ now is $2.263$, from S42214 via S45103. Any $\beta>0.421$ improves it, and $\beta=1/2$ gives $C\ge2.5$.
  - BWX reaches S41800 (via S45103, S42120) and, for $C\le4.2635$, S43105. So this narrows the window in which the lattice route to the goals can work.
- **Pending dependency.** S45342 is in PR 164 and not on `main`. The cards here are stated and proved without it, and the link is added once 164 merges.

## Method

- **van der Corput on an affine support.** Take a stabilizer state $s$ with support $A$ (affine, $\dim d$) and phase $i^{l}(-1)^{q}$. Then $|\langle s,u_p\rangle|^2\le2^{-n}\sum_{h\in A_0}2^{-r_h/2}$, where $r_h$ is the rank on $A_0$ of the alternating form $T(h,\cdot,\cdot)$ and $T=D^3p$ is the trilinear form of $p$.
- **Random trilinear forms.** For uniform $T$, every subspace $V$ of every dimension $d$ satisfies $\#\{h\in V:\operatorname{rk}T(h)|_V\le r\}<2^{m}$ once $m(d-m-r)(d-m-r-1)\ge6n^2$. The proof is a union bound over $V$ and over $m$ independent $h$. The forms $T(h_i)|_W$ on a complement $W$ are independent and uniform.
- **Conclusion.** With high probability, $F(u_p)\le2^{-n/2+O(n^{2/3})}$, so $\xi(u_p)\ge2^{n/2-O(n^{2/3})}$.
- **Literature to check.** Ben-Eliezer, Hod and Lovett (random low-degree polynomials are hard to approximate by lower degree), the second-order nonlinearity of cubics, and Liu–Winter.

## Log

- Run 53: claim opened. README first.
- Run 53, literature:
  - Chen–Yan–Zhou (arXiv:2308.01886) prove $M_2\approx n$ for random 3-uniform hypergraph states. But $F\le\Psi_2^{1/4}$ is sharp in general, so that gives only $\beta=1/4$.
  - Ben-Eliezer–Hod–Lovett give an exponentially small correlation with an unspecified constant, for full supports and real phases.
  - Nothing found gives $\beta=1/2$ over all stabilizer states.
- Run 53: proof in `01-fidelity.md` (Lemmas A–C) and `02-theorem.md` (Proposition D, Theorem E). Cards: S45460 (question CUBF, stated) and S45461 (theorem, proved). Referee 03 launched.
- Run 53: referee Correct (`referees.md`); S45461 set refereed, and the Lemma C typo in its Description is fixed. Attempt line on S45460 (partial). Main merged, round folded, PR ready. Next: once PR 164 merges, card the step from S45461 and S45342 to $C\ge2.5$ in BWX.
