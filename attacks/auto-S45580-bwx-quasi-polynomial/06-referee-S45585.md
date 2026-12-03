# Referee: S45585 (BWX implies BWX_poly)

Fresh-context referee, 2026-12-03. Proof: `02-corollaries.md`, Proposition 1(a).

## Statement checked

If S45100 (BWX) holds with $(A,C)$, then S45581 (BWX_poly) holds with $(A,0,C)$.

## Sources

- S45100 `## Statement` (read in `ledger/dossiers/dossier-S45100.md`): constants $A\ge1$, $C\ge1$ with $\xi(b)\le A\|b\|^{2C}$ for every $n\ge0$ and every nonzero $b\in L_n$.
- S45581: I could not open the card (file name not in the generated indexes, no directory listing). Checked against `02-corollaries.md`: $A\ge1$, $C_1,C_2\ge0$, $\xi(b)\le A(n+1)^{C_1}\|b\|^{2C_2}$ for every $n\ge1$ and nonzero $b\in L_n$.

## Check

- Constants: $A\ge1$; $C_1=0\ge0$; $C_2=C\ge1\ge0$. Admissible.
- For $n\ge1$ and nonzero $b\in L_n$: $\xi(b)\le A\|b\|^{2C}=A(n+1)^0\|b\|^{2C}$. BWX covers every $n\ge0$, so in particular every $n\ge1$.
- Only failure mode: if the S45581 Statement required $C_1>0$ strictly (or $n\ge0$ with a factor that vanishes or is undefined at $n=0$, which $(n+1)^{C_1}$ is not). With $C_1\ge0$ as in `02-corollaries.md` there is nothing to prove beyond the line above. The coordinator should confirm $C_1\ge0$ is allowed in the card.

Verdict: Correct
BWX$(A,C)$ restricted to $n\ge1$ is BWX_poly$(A,0,C)$ verbatim, since $(n+1)^0=1$ and $A\ge1$, $0\ge0$, $C\ge0$ are admissible constants, assuming the S45581 Statement allows $C_1=0$ as in `02-corollaries.md`.
