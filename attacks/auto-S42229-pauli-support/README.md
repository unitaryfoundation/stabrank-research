# auto-S42229: Pauli-support counting for SRE_qp (S42226)

Agent E, run 19, 2026-12-02. Card ids from S42229.

## Target

S42226 (SRE_qp): $\Psi_2(f)\ge A^{-1}2^{-c\log_2^2\chi(f)}$ with $c<\frac1{8\log_215}$. A positive
answer gives WTE (S42227) and hence S41800. Note that S42226 is on main only after PR 88;
until then this notes file cites it by id.

## Method

Count the Paulis $P$ with $\langle f|P|f\rangle\ne0$. For a sum of $s$ stabilizer states this
support is covered by the $\binom{s+1}2$ sets $\{P:\langle\phi_i|P|\phi_j\rangle\ne0\}$, of sizes
$2^{n+d_{ij}}$ with $d_{ij}$ the Lagrangian distance of the stabilizer groups. Then Cauchy-Schwarz
against purity $\sum_P\langle P\rangle^2=2^n$ gives a lower bound on $\Psi_2$ in terms of the
distances only.

## Results

(to be filled)
