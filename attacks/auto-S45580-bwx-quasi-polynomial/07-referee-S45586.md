# Referee: S45586 (BWX_poly implies BWX_qp)

Fresh-context referee, 2026-12-03. Proof: `02-corollaries.md`, Proposition 1(b).

## Statement checked

If S45581 (BWX_poly) holds with $(A,C_1,C_2)$, then S45580 (BWX_qp) holds with $a=1$ and $A'=\log_2A+C_1+C_2+1$.

## Sources

S45580 and S45581 could not be opened (file names not in the generated indexes, no directory listing). Checked against `02-corollaries.md`: BWX_poly$(A,C_1,C_2)$ with $A\ge1$, $C_1,C_2\ge0$: $\xi(b)\le A(n+1)^{C_1}\|b\|^{2C_2}$; BWX_qp$(A',a)$ with $A',a\ge1$: $\log_2\xi(b)\le A'\log_2^a(2(n+1)\|b\|^2)$; both for every $n\ge1$ and nonzero $b\in L_n$. S45101(1) (refereed): nonzero $b\in L_n$ has $\|b\|\ge1$.

## Check

- $\Lambda=\log_2(2(n+1)\|b\|^2)$. With $n\ge1$ and $\|b\|^2\ge1$: $2(n+1)\|b\|^2\ge4$, so $\Lambda\ge2\ge1$.
- $\log_2(n+1)\le\Lambda$ because $2\|b\|^2\ge1$; $\log_2\|b\|^2\le\Lambda$ because $2(n+1)\ge1$. Both terms are $\ge0$.
- $\xi(b)>0$ for $b\ne0$, so $\log_2\xi(b)\le\log_2A+C_1\log_2(n+1)+C_2\log_2\|b\|^2\le\log_2A+(C_1+C_2)\Lambda$ (uses $C_1,C_2\ge0$) $\le(\log_2A+C_1+C_2)\Lambda$ (uses $\log_2A\ge0$, $\Lambda\ge1$) $\le A'\Lambda$.
- Constants: $a=1\ge1$; $A'\ge1$ because of the $+1$. With $a=1$, $\log_2^a\Lambda$-form is $\Lambda$ itself. Matches the Statement.
- **Coordinator check.** If the S45580 Statement uses $\log_2^a(2(n+1)(1+\|b\|^2))$ (the variant in the round `README.md`), the conclusion still holds with the same $A'$, since that argument is $\ge\Lambda$ and $A'\ge0$. So this card is correct under either form.

Verdict: Correct
Since $\|b\|\ge1$ and $n\ge1$ force $\Lambda\ge1$ with $\log_2(n+1),\log_2\|b\|^2\le\Lambda$, BWX_poly gives $\log_2\xi(b)\le(\log_2A+C_1+C_2+1)\Lambda$, which is BWX_qp with $a=1$ under either reading of the S45580 argument.
