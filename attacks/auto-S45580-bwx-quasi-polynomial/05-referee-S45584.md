# Referee: S45584 (BWX_poly implies polynomial rank-extent)

Fresh-context referee, 2026-12-03. Proof: `02-corollaries.md`, Proposition 2.

## Statement checked

If S45581 (BWX_poly) holds with $(A,C_1,C_2)$, then $\mathcal S_{\rm opt}(k)\le A\,4^{1+C_1}(9/2)^{C_2}k^{1+2C_1+C_2}$ for every $k\ge1$; in particular S42120 holds.

## Hypothesis BWX_poly: caveat on the source

I could not open the S45581 card (file name not in the generated indexes of this worktree, no directory listing). I checked against the form in `02-corollaries.md`: $A\ge1$, $C_1,C_2\ge0$, and $\xi(b)\le A(n+1)^{C_1}\|b\|^{2C_2}$ for every $n\ge1$ and every nonzero $b\in L_n$. The proof needs exactly: $A\ge1$ (for $\Phi\ge1$), $C_1\ge0$ (to use $m(k)+1\le4k^2$ and for $\Phi\ge1$), $C_2\ge0$ (monotonicity in $N$ and $\Phi\ge1$), and the bound for all $n\ge1$. Any Statement of S45581 with these or stronger hypotheses is covered. The coordinator should confirm this against the card.

## Cited card

S45582 (transfer lemma), refereed Correct in `03-referee-S45582.md`: $\mathcal S_{\rm opt}(k)\le4k\,\Phi(m(k),9k/2)$ for $k\ge2$, for any $\Phi:\{1,2,\dots\}\times[1,\infty)\to[1,\infty)$ nondecreasing in its second argument with $\xi(b)\le\Phi(n,\|b\|^2)$ on all nonzero $b\in L_n$, $n\ge1$.

## Step-by-step check

1. **$k=1$.** $\mathcal S_{\rm opt}(1)=1$ ($\xi(cs)=|c|^2$ for a unit stabilizer state $s$: $\le$ from the one-term decomposition, $\ge$ because $\xi(v)\ge\|v\|^2$ always). The right side at $k=1$ is $A\,4^{1+C_1}(9/2)^{C_2}\ge4\ge1$. Correct.
2. **$\Phi$.** $\Phi(n,N)=A(n+1)^{C_1}N^{C_2}$ on $n\ge1$, $N\ge1$: each factor is $\ge1$, so $\Phi\ge1$; nondecreasing in $N$ as $C_2\ge0$. BWX_poly is literally $\xi(b)\le\Phi(n,\|b\|^2)$.
3. **Transfer, $k\ge2$.** $\mathcal S_{\rm opt}(k)\le4k\,A(m(k)+1)^{C_1}(9k/2)^{C_2}$.
4. **$m(k)+1\le4k^2$ for $k\ge2$.** $m(k)\le2(k-1)\log_2(2k)\le2k\log_2(2k)\le2k^2$, using $\log_2(2k)\le k$ for $k\ge2$ (equality at $k=2$, and $k-\log_2(2k)$ increases). So $m(k)+1\le2k^2+1\le4k^2$. Spot checks: $k=2$: $5\le16$; $k=3$: $m=\lfloor4\log_26\rfloor=10$, $11\le36$. With $C_1\ge0$, $(m(k)+1)^{C_1}\le(4k^2)^{C_1}=4^{C_1}k^{2C_1}$.
5. **Constants.** $4k\cdot A\cdot4^{C_1}k^{2C_1}\cdot(9/2)^{C_2}k^{C_2}=A\,4^{1+C_1}(9/2)^{C_2}k^{1+2C_1+C_2}$. Matches the Statement exactly.
6. **S42120.** Its Statement asks for $A'\ge1$ and $C>0$ with $\mathcal S_{\rm opt}(k)\le A'k^C$ for all $k\ge1$, $\mathcal S_{\rm opt}$ the sup over all $n\ge1$ and $\chi(v)\le k$ (the same quantity as in S41162 and S45582). Take $A'=A\,4^{1+C_1}(9/2)^{C_2}\ge1$ and $C=1+2C_1+C_2\ge1>0$. The conclusion matches.

Remark (not part of the Statement): with $C_1=0$ this gives degree $1+C_2$ and a factor $16$, weaker than S45103's degree $C-1$; the card's Description says so. No issue.

Verdict: Correct
The transfer lemma with $\Phi=A(n+1)^{C_1}N^{C_2}$, the bound $m(k)+1\le4k^2$ for $k\ge2$, and the separate $k=1$ case give exactly $A\,4^{1+C_1}(9/2)^{C_2}k^{1+2C_1+C_2}$, hence S42120, provided the S45581 Statement has $A\ge1$, $C_1,C_2\ge0$ and covers every $n\ge1$ as in `02-corollaries.md`.
