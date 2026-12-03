# auto-S45100-cubic-phase-depth

Agent B, claim on S45100 (Conj BWX: $\xi(b)\le A\|b\|^{2C}$ for Barnes–Wall vectors). Opened 2026-12-03, run 52. Reserved ids S45340-S45379, above PR 163's block S45300-S45339.

## Card and why

- **Link to the goals.** BWX gives polynomial rank-extent of degree $C-1$ (S45103), so it gives S42120 and the goal S41800. With $C\le4$ it also gives EXT_3 (S43110) and so S43105.
- **Bounds on $C$ so far.** The CCZ family forces $C\ge1.83$, and S42214 forces $C\ge2.263$.
- **Question.** Does the window $C\in[2.263,4]$ survive phase states of low degree?

## Method: Barnes–Wall depth of phase states of degree $r$

- **Lattice by monomials.** $L_n=L_1^{\otimes n}$, so $2^{n/2}L_n$ is the $\mathbb Z[i]$-span of the monomials $\varphi^{|T|}x_T$, where $x_T$ is the indicator of $\{x:x_i=1\ \forall i\in T\}$ and $\varphi=1+i$.
- **Expansion of a phase.** $(-1)^{p}=\prod_i(1-2m_i)$ over the monomials $m_i$ of $p$. Expanding, the coefficient of $x_T$ is a sum of terms $(-2)^{|I|}$ with $|I|\ge\lceil|T|/r\rceil$.
- **Depth lemma.** So $\varphi^{j}2^{-n/2}(-1)^p\in L_n$ with $j=j_r(n)=\max_{d\le n}(d-2\lceil d/r\rceil)$, which is $\lfloor n/3\rfloor$ for cubics.
- **Consequence.** BWX$(A,C)$ then gives $\xi(u_p)\le A\,2^{(C-1)j_r(n)}$.
  - A family of cubic phase states with $\xi\ge2^{\alpha n-o(n)}$ forces $C\ge1+3\alpha$.
  - Generic cubics are believed to have near-maximal magic (Liu–Winter, arXiv:2010.13817). If $\alpha=1$, then $C\ge4$, and S45103's EXT_3 corollary survives only at $C=4$.
- **Literature (run 52).** Liu–Winter prove no upper bound on the stabilizer fidelity of any cubic family. Their Eq. (33) is non-constructive and covers quadratic states only.

## Log

- Run 52: claim opened. README first.
- Run 52: `01-depth.md` (depth lemma, card S45340, proved) and `02-consequence.md` (BWX bound on phase states, card S45342, proved). Question CUBX stated as S45341. Referees 03 and 04 launched.
