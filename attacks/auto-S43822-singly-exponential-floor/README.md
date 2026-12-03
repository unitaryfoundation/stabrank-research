# auto-S43822-singly-exponential-floor

Agent B, claim on S43822 (Q IN-SPAN). Opened 2026-12-03 (run 43). Reserved ids S44780-S44819; S44740-S44779 are taken by the coordinator's id fix (PR 148).

## Card and why

IN-SPAN asks for an in-span stabilizer basis with Gram $\lambda_{\min}\ge A^{-1}k^{-C}$, independent of $n$. What is known (all on main):
- S44621: every linearly independent list of $k$ unit stabilizer states has $\lambda_{\min}\ge c(k)$ with $c(k)$ doubly exponential, independent of $n$. So IN-SPAN holds with an $n$-independent function.
- S44580: such lists can have $\lambda_{\min}\le1/(2^k-1)$. So the floor for lists (as opposed to chosen bases) is at most singly exponential.
- S44660 (PR 145, pending, named only): word lists over letter pairs of overlap at most $1/2$ have floor $1/k$.

Target: the floor for independent lists is $2^{-\mathrm{poly}(k)}$, which closes the gap between S44621 and S44580 up to the polynomial in the exponent. It is a weaker form of IN-SPAN, and the in-span fidelity bound S44621 gives improves to $2^{-\mathrm{poly}(k)}$ with it.

## Method

$\lambda_{\min}(G)\ge\det G/k^{k-1}$, and $\det G=\prod_i\mathrm{dist}(\phi_i,\mathrm{span}(\phi_1,\dots,\phi_{i-1}))^2$. So it suffices to prove:

**(DIST)** if a unit stabilizer state $\phi$ is not in the span $V$ of $j$ stabilizer states, then $\mathrm{dist}(\phi,V)\ge2^{-O(j)}$ (or $2^{-\mathrm{poly}(j)}$), independent of $n$.

Tool: Pauli projection descent. For $P$ in the stabilizer group of $\phi$ with $\Pi_\pm=(1\pm P)/2$, we have $\|\phi-v\|^2=\|\phi-\Pi_+v\|^2+\|\Pi_-v\|^2$. Each $\Pi_\pm\psi_i$ is $0$, $\psi_i$, or $2^{-1/2}$ times a stabilizer state closer to $\phi$. Induct on $\sum_iD(\phi,\psi_i)$ and $j$.

## Log

- Run 43: claim opened (PR 149). In `01-notes.md`:
  - Induction on $k$ with scale gaps only improves $\log_2(1/F(k))$ from $2^{O(k^2\log k)}$ to $2^{O(k\log k)}$, so the floor stays doubly exponential.
  - Row-scaled norm bounds cannot see the absence of cancellation on chains.
  - Pauli projection descent is set up, and its hard case is identified.
- Next: analyse the hard case of the descent on S44580's list.
