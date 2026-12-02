# S42129: S41001 with the inside-span barrier stated in witness form

Agent C, 2026-12-02. NORM-BASED for (3)(b).

## Why a successor

The referee of S41001 (`02-referee-S41001.md`) confirmed every formula and inequality of its
three clauses, and found a gap only in the last sentence of clause 1: "no lower bound using only
the Gram matrix $G(\Phi)$ (or all stabilizer overlaps inside $\mathrm{span}(\Phi)$) can prove
$F_{\mathrm{fs}}(f)\ge2^{-o(s)}$". Read as "a lower bound that is a function of these data", it is
false, and clause 3(b) of the same card refutes it: $2^{-12\sqrt{s\log_2(2s)}}$ is a valid lower
bound on $F_{\mathrm{fs}}(f)\ge F_{\mathrm{lin}}(\Phi;f)$ for unit $f\in\mathrm{span}(\Phi)$, depends only on $s$, and is
$2^{-o(s)}$. What the clause-1 computation proves is the witness form below. S42129 keeps the
displays of clause 1 and clauses 2 and 3 word for word and replaces that sentence.

## Proof of the new sentence

Clause 1 of S41001 (confirmed by the referee) gives a unit $n\in V_L$ with
$\max_{\sigma\in V_L\cap\mathrm{Stab}_n}|\langle\sigma,n\rangle|^2=\frac{2^{-L}}{1-2^{-L}}$. For $L\ge1$,
$1-2^{-L}\ge\frac12$, so this is at most $2^{1-L}=2^{1-s/2}$ (with $s=2L$). Hence
$\min_{f}\max_{\sigma\in V_L\cap\mathrm{Stab}_n}|\langle\sigma,f\rangle|^2\le2^{1-s/2}$ over unit $f\in V_L$: the function
$f\mapsto\max_\sigma|\langle\sigma,f\rangle|^2$ is a maximum over a finite set, hence continuous, its minimum
over the unit sphere of $V_L$ exists, and it is at most the value at $f=n$. And $F_{\mathrm{fs}}(n)\ge\frac{1-2^{-L}}2\ge\frac14$ from the same clause. So any
lower bound on $F_{\mathrm{fs}}(f)$ of the form $|\langle\sigma,f\rangle|^2$ with $\sigma$ a stabilizer state in
$\mathrm{span}(\Phi)$ is at most $2^{1-s/2}$ for $f=n$, while $F_{\mathrm{fs}}(n)\ge\frac14$. $\square$

## The other clauses

Unchanged from S41001; proofs in
`attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.7, and
`attacks/round62-dicke-beyond-32-25/16-referee-13.md`, Section 2. Clause 3(b) uses the internal
recursion of the proof of S4271 ($v=P_{\mathcal C}v+2\,\mathbb E_gQ_gv$ with its depth and rank
bookkeeping), not only the statement of S4271; the referee of S41001 rebuilt that recursion
from its round-31 source and found it supports the bookkeeping.
