# auto-S39565: EXT_gamma by the dual witness picture

Agent C (one of five parallel agents), started 2026-12-02. Card ids reserved: S42120 to S42159.

## Card

S39565 (Conj EXT_gamma): with $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\chi(v)\le k\}$, there are
$\gamma<\frac12$ and $C$ with $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$. Known: $\gamma=\frac12$ with a log (S2301).
It implies S41800 through the refereed reduction S41811.

## Why this card

It is the shortest proved chain to the fixed-error goal S41800 whose remaining hypothesis is a
clean statement about all low-rank vectors, independent of $T$. Every earlier attempt
(dossier, Attempts) is an elimination or clustering recursion on the decomposition, and every one stops at
$\gamma=\frac12$ (S40761, S41000, S41161, S41402).

## Method (what is different)

Work on the dual side instead of on decompositions. By LP duality
$\xi(v)=\max\{|\langle w|v\rangle|^2:\ |\langle w|\phi\rangle|\le1\ \forall\phi\}$, so EXT_gamma says:
for every $w$ with stabilizer norm $\max_\phi|\langle w|\phi\rangle|\le1$ and every span $V$ of $k$
stabilizer states, $\|P_Vw\|^2\le 2^{Ck^\gamma}$.

1. Calibrate: what is the best known lower bound on $\mathcal S_{\rm opt}(k)$? Look for rank-$k$
   vectors with stabilizer fidelity $2^{-\omega(\log k)}$ (adversary side). A family with
   $\log\mathcal S_{\rm opt}(k)\ge ck^{1/2}$ refutes EXT_gamma and closes the route S41811.
2. If the adversary fails, extract from its failure a structural statement about $P_Vw$.

## Log

- 2026-12-02 run 1: claimed; read brief, dossiers of S39565 and S4580.

## Run 1 notes (2026-12-02)

Literature searched (web, 2026-12-02): "stabilizer rank stabilizer extent inequality", "low stabilizer
rank large extent". Found Sinha 2610.06819 ($2^{O(\sqrt{k\log k})}$, lists polynomial rank-extent as
open) and the note 2610.03658 ($2^{O(k)}$, asks whether polynomial). No lower bound beyond polynomial.
So the truth is open between $k^{O(1)}$ and $2^{\sqrt{k\log k}}$.

Calibration.
- Products give only polynomial ratios ($\log\xi$ and $\log\chi$ both additive).
- Block-orthogonal sums give ratio at most $r$ (Cauchy-Schwarz).
- The barrier instance S40641/S41402 (compressed chain) is benign for extent: with
  $\psi_k=\prod_{j\le k}(\beta+\alpha\chi_j)$ one has $\psi_{k-1}-\beta B_k=\alpha\psi_k$, so
  $V=\mathrm{span}(\psi_0,\dots,\psi_L)$, and for windows of independent forms
  $\langle\psi_j,\psi_k\rangle=\beta^{k-j}$: a Toeplitz Gram with symbol
  $(1-|\beta|^2)/|1-\beta e^{i\theta}|^2\ge0.17$. Long windows contribute $O(s^2 2^{-(n-O(\log s))/2})$.
  So the small $\lambda_{\min}$ of S40641 is a basis artefact; extent on that span is $O(s)$.
  (Not carded: it does not move a card.)
- Hard instances for EXT must have a near-dependency $\sum c_i\phi_i=r$, $\|c\|_1\gg\|r\|$, whose
  residual $r$ is itself expensive. Every known identity (chain, two-arm, AND) has a cheap residual.

Recursion bookkeeping (for a vector-aware attempt). Orthogonal splitting by a syndrome partition
gives $\xi(v)\le(\sum_\alpha\|P_\alpha v\|_{ST})^2$; with code-level near-orthogonality at
threshold $\eta$ the block Gershgorin factor is $1/(1-(K-1)\eta)$. At $\eta\le 1/(kK)$ the
recursion $S(k)\le(1+O(1/k))\sum_c S(m_c)$ is polynomial, so EXT (even polynomial) would follow
from handling the single connected cluster case. That case is exactly where S2300(3) stops.

By-product carded (run 1): S42120 (polynomial rank-extent, the literature's question), S42121
(it gives S39565, S41800, S41583), S42122 (degree 16) and S42123 (degree 16 gives S41810).
Proof: `01-polynomial-rank-extent.md`. Two fresh referees started (files 02, 03).

Capture form used below: $\mathcal S_{\rm opt}(k)=\sup_{w,V}\mathrm{cap}_V(w)/F(w)$ over unit $w$ and
$k$-dimensional stabilizer spans $V$ (LP duality for the atomic norm $\|\cdot\|_{ST}=\sqrt\xi$).

Method 1 (single-Pauli split with a qubit count). For a Pauli $g$ with $a_\pm$ of the $t$ states
in $\pm$ its stabilizer, $P_\pm v$ has rank $\le t-a_\mp$ and lives in an $(n-1)$-qubit code, so
$S(t,n)\le S(t-a_-,n-1)+S(t-a_+,n-1)$ (Cauchy-Schwarz on $\|P_+v\|_{ST}+\|P_-v\|_{ST}$).
With a heavy Pauli ($a_++a_-\ge r$) at every node the unrolled bound is about $\binom{n}{t/r}$;
with $n=O(t\log t)$ (S41162(3a)) this is $2^{(t/r)\log t}$, so $r\ge t^{1-\gamma}$ would suffice.
It fails at the leaves: configurations with no heavy Pauli need their own extent bound, and the
light configurations include the compressed chain (light, $r=O(\sqrt t)$). Its extent is small
for a reason (good basis, above) that no Pauli count sees. So Method 1 reduces EXT to a
"light leaf" statement as hard as S4580. **stalled**.
