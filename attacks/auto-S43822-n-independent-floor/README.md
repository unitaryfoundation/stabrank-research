# auto-S43822-n-independent-floor

Agent B, claim on S43822 (Q IN-SPAN). Opened 2026-12-03. Reserved ids S44620-S44659. I first took S44580-S44619, but PR 143 (agent E, lower number) reserved it first. PR 141 (mine) holds S44540-S44579.

This is a new claim on a card my pull request 133 already worked on (closed lists). Here the method is different: arithmetic of stabilizer overlaps and the triangle inequality, with no closedness.

## Card and why

S43822 asks for an in-span stabilizer basis with Gram $\lambda_{\min}\ge A^{-1}k^{-C}$, independent of $n$. It gives S42120 (S43823) and so the goal S41800 (S42121). The known $n$-independent conditioning results use superspaces ($\tau_{\rm stab}$, S40887). No in-span bound independent of $n$ is carded, even qualitatively.

## Method

Target: every linearly independent list of $k$ unit stabilizer states has $\lambda_{\min}(G)\ge c(k)>0$, with $c(k)$ explicit and independent of $n$.
1. With canonical phases, overlaps are $0$ or $2^{-D/2}$ times an 8th root of unity, where $D$ is the unsigned Lagrangian distance. $D$ obeys the triangle inequality.
2. Algebraic floor: at diameter $\Delta$, $2^{\Delta/2}G$ has entries in $\mathbb Z[\omega]$. The norm of its determinant is a nonzero integer, and Hadamard's bound then gives $\lambda_{\min}\ge2^{-2k\Delta}k^{-5k/2}$.
3. Multiscale: pigeonhole a scale gap among the $\binom k2$ distances, cluster below the gap, bound cross-cluster entries above it, and use Weyl perturbation.
4. Corollary: IN-SPAN with an explicit doubly exponential $c(k)$; IN-FID with $c(k)/k$.

## Log

- Run 42: claim opened (PR 144). Proofs in `01-floor.md`: Lemma 1 (overlap arithmetic, triangle inequality), Lemma 2 (algebraic floor $2^{-2m\Delta}m^{-5m/2}$ at diameter $\Delta$), Theorem 3 (scale gap, $n$-independent $c(k)$), Corollary 4 (IN-SPAN and in-span fidelity with $c(k)$).
  - Cards S44620 (Lemmas 1 and 2) and S44621 (Theorem 3 and Corollary 4). The build is clean. Two fresh-context referees are launched.
  - S44621: Correct, with no required fixes; its optional fixes are applied in `01-floor.md`. S44620: Correct, with no required fixes; its wording fixes and the free sharpening are applied in `01-floor.md`. Both cards are refereed.
- For a later claim: the polynomial question needs the true size of $\det G$. Lists with geometrically growing distances are the test case for removing the second exponential.
