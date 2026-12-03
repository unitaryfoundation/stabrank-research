# auto-S45540-doubling

Agent D, run 33, opened 2026-12-03. Reserved ids S45780-S45819, above PR 174's block S45740-S45779 (PR 173 holds S45700-S45739).

## Card and method

- **Card.** S45540 (Conj NW): there are $\gamma<1/2$ and, for every $K$, a constant $C_K$ with $N_w(n)\le C_K^w2^{\gamma wn}$ for $w\le Kn$. Here $N_w(n)$ counts the 3-balanced $w$-sets, that is, the codewords of weight $w$ in $\mathrm{RM}(3,n)^\perp$.
- **Method (refutation, then the corrected form).**
  - Doubling: if $S$ is 2-balanced and $S\cap(S+t)=\emptyset$, then $S\cup(S+t)$ is 3-balanced, because $D_tf$ has degree $\le2$ for every cubic $f$.
  - A Fourier count shows there are about $2^{nw-\binom n{\le2}}/w!$ 2-balanced $w$-sets once $w\ge3n+4$.
  - So $N_{2w}(n)\ge2^{(1/2)(1-1/K)\cdot2wn-o(wn)}$ at $2w=Kn$. Since NW fixes $\gamma$ before $K$, it is false.
  - The moment reduction S45544 needs $\gamma<1/2$ only at the one $K=3/\epsilon^2$ fixed by $\epsilon$. A corrected conjecture with $\gamma_K<1/2$ for each $K$ still implies RCF1 (S45543).
- **Then.** Upper bounds for the corrected form: is $\gamma_K=1/2-\Theta(1/K)$?

## Log

- Run 33: claim opened. README first.
