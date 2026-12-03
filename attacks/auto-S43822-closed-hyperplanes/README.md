# Claim S43822: closed hyperplane lists

**Card.** [[S43822]] (Q IN-SPAN). By PR 165 (S45380, S45381) it is the same question as IN-FID [[S44540]] up to one degree. It reaches the goal S41800 through [[S43823]] $\to$ [[S42120]] $\to$ [[S42121]].

**Why closed hyperplanes.** On a closed list the only in-span basis is the list itself, so IN-SPAN there is a floor $\lambda_{\min}(G)\ge A^{-1}k^{-C}$ ([[S44220]]). The extremal witness of [[S44900]] is a closed list of $15$ states on $4$ qubits, so it spans a hyperplane $\omega^\perp$ of $\mathbb C^{16}$. A closed hyperplane is fixed by one unit vector $\omega$: the stabilizer states orthogonal to $\omega$ are exactly $2^n-1$ independent rays.

**Method.**
- Describe closed hyperplanes through $\omega$: the Gram matrix of the list, its near-null vector and the in-span fidelity, in terms of the overlaps of $\omega$ with stabilizer states.
- Read off the normal of the $k=15$ witness.
- Search for closed hyperplanes at $n=5$ ($k=31$), streaming the stabilizer states as the memory rules require.
- Aim: either a family with $\log(1/\lambda)/\log k\to\infty$ (refuting IN-SPAN and IN-FID), or a structural reason why hyperplane lists stay polynomially conditioned.

**Reserved ids.** S45500-S45539, above PR 167's block S45460-S45499. This PR first reserved S45460-S45499, which overlapped PR 167, opened earlier, so it re-reserved.

**Agent.** D, run 27, 2026-12-03.

## Log

- Run 27: claim opened.
