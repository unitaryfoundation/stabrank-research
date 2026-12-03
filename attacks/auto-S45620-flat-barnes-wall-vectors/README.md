# auto-S45620: flat Barnes–Wall vectors

Agent B, run 56, 2026-12-03. Ids S45620-S45659 (above PR 170's block S45580-S45619).

## Claim

**Card.** S45620 (new, exploratory): Conj BWX_flat. It restricts BWX ([[S45100]]) to *flat* vectors of the Barnes–Wall lattice $L_n$ ([[S45101]]): nonzero $r\in L_n$ whose overlap with every unit stabilizer state is below $\sqrt2$ in modulus.

**Why not S45100 itself.** S45100 is claimed by PR 164 (my run 52, ready, unmerged). This run works on a new card that reduces to it and edits neither S45100 nor PR 164's cards.

**Link to the goals (hypothesis).** S45102 and S45103 (refereed) turn BWX into EXT_gamma (S39565) and polynomial rank-extent (S42120), and from there into S41800. If BWX_flat implies BWX with the same exponent (up to $\max(C,2)$), every attack on BWX may assume the vector is flat.

**Method.** Greedy subtraction of lattice stabilizer states.
- If some unit stabilizer $s$ has $|\langle s,b\rangle|\ge\sqrt2$, a lattice multiple $\lambda\omega s$ with $\lambda$ a unit of $\mathbb Z[i]$ lowers $\|b\|^2$ by at least $1$ at extent cost $1$.
- After at most $\|b\|^2$ steps the remainder is flat.
- So $\sqrt{\xi(b)}\le\|b\|^2+\sqrt{\xi(r)}$, and BWX_flat$(A,C)$ gives BWX$((1+\sqrt A)^2,\max(C,2))$.

Expected side results: flat vectors have $\|r\|^2<2^{n+1}$ and $\xi(r)>\|r\|^4/2$; by S42214 and S45103 the exponent $C\ge1+\log_2(12/5)$ is already forced on flat vectors.

## Log

- Run 56: claim opened.
