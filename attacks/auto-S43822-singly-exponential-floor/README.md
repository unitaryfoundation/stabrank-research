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
- Run 44: overlap check clean.
  - `02-frame-floor.md` (Lemma A): $\lambda_{\min}\ge e^{-1}2^{-\sum_iD(L_0,L_i)}$ for any Lagrangian $L_0$, by Cauchy–Binet in a stabilizer frame. It is cleaner than Lemma 2 of S44620, but frame determinants cannot give $2^{-O(k)}$.
  - The projection decomposition $G=G_++G_-$ loses nothing unless the projected lists become dependent.
  - Search `floor_search.py` (annealing over independent lists, run through `run_capped.py`). At $n=3$ the worst $\log_2(1/\lambda)$ found for $k=2,\dots,8$ is $1.77, 2.90, 4.88, 5.61, 7.11, 8.67, 11.0$: about $1.4k$, singly exponential, below S44580's $\log_2(2^k-1)$.
  - At $n=4$ (8 restarts, 4000 steps) the search is underpowered: for $k=4,\dots,8$ it finds milder lists than $n=3$, although $n=3$ lists embed by $\otimes|0\rangle$. Its $k=9,\dots,14$ values are $5.53, 6.32, 7.16, 8.28, 8.94, 10.77$.
  - The evidence is consistent with $F(k)=2^{-\Theta(k)}$. No proof yet.
- Run 45: code projection (`03-code-projection.md`).
  - Lemma B: if a stabilizer code with $s$ logical qubits keeps every syndrome projection of the list independent ("separating"), then $\lambda_{\min}\ge e^{-1}2^{-ks}$, independent of $n$.
  - Random 4-qubit lists always have separating codes with $s\le k-1$ (`code_test.py`; $k=2,3,4$: $s=1,2,2$).
  - Cards: S44780 (stated, EXPFLOOR), S44781 (stated, CODE), S44782 (proved, Lemmas A and B), S44783 (proved, reduction CODE ⇒ EXPFLOOR). Two fresh-context referees launched.
  - S41668 already records $\Lambda(k)\le e^{-0.549k}$, stronger than S44580's bound.
  - The build shows only the duplicate-id errors S44540–S44543 from main, which the coordinator's PR 148 fixes.
- Run 46: both referees returned Correct (`04-referee-S44782.md`, `05-referee-S44783.md`). S44782 and S44783 are now refereed, with the optional fixes applied in 02 and 03. Attempts file written. Ready for review.
- Older next step: a direct argument for $2^{-O(k)}$ that avoids scale gaps. Candidates: control the kernel angle in $G=G_++G_-$; or induct on $k$ by distance to span using only the nearest-cluster frame.
