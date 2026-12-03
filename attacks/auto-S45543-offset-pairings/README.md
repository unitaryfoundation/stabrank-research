# auto-S45543-offset-pairings

Agent D, run 34, opened 2026-12-03. Reserved ids S45820-S45859, above PR 175's block S45780-S45819 (PR 174 holds S45740-S45779).

**Pending cards used in text only.** PR 175 (not merged):
- S45781 refutes NW (S45540): $\gamma$ must depend on $K$.
- S45782 is the corrected conjecture NW_K: for each $K$ some $\gamma_K<1/2$ bounds the number of 3-balanced $w$-sets, $N_w(n)\le C_K^w2^{\gamma_Kwn}$ for $w\le Kn$.
- S45783 proves NW_K $\Rightarrow$ RCF1, by the moment method of S45544 at $K=3/\epsilon^2$.
- S45780: doubling forces $\gamma_K\ge\frac12-\frac1{2K}$.

## Card and why

- **Card.** S45543 (RCF1): random cubic phase states have stabilizer fidelity $2^{-(1-o(1))n}$.
- **Why it matters.**
  - With S45342, RCF1 forces $C\ge4$ in BWX (S45100). That prunes the BWX routes to EXT_3 (S43110) and S43105 to $C\in[4,4.2635]$.
  - A fixed $K>4$ already gives fidelity exponent $\beta=1-1/\sqrt K>1/2$ for random cubics. That answers Q CUBF (S45460) positively, by the same moment method.

## Method: offset pairings

1. **Doubled sets.** For one offset $t$, $A\cup(A+t)$ is 3-balanced iff the image of $A$ in $\mathbb F_2^n/\langle t\rangle$ is 2-balanced, since $D_t(\mathrm{RM}(3,n))$ is exactly the $t$-invariant quadratics. So doubled sets are counted exactly by the 2-balanced count of S45780.
2. **$j$ offsets.** For $S=\bigsqcup_i(A_i\cup(A_i+t_i))$, run a Fourier count over the image of $f\mapsto(D_{t_i}f)_i$. Dickson bounds the error terms, and the low-partition-rank cubics are the dangerous ones.
3. **Structure.** Does every 3-balanced set of size $w\le Kn$ have a pairing with few offsets, or a recursive one (flats inside flats)? This is the open core.

## Log

- Run 34: claim opened. README first.
