# auto-S42125-square-rank-splitting

Agent C, run 14, 2026-12-02. Reserved card ids S42821 to S42859 (the rest of the block of PR 81).

## Card

S42125 (Conj MESO): there are $\epsilon\in(0,1)$ and $C>0$ such that every nonzero $n$-qubit $u$ with
$\chi(u)\le n^{2-\epsilon}$ has $\xi(u)\le2^{Cn^{1-\epsilon}}\|u\|^2$.

## Why this card

- Live, priority high, with refereed chains to the goal: S42125 -> S42126 (refereed) -> S39565 -> S41811 (refereed) -> S41800,
  and on through S42218 -> S42216 -> S42217.
- No attempt is recorded on it, and no open pull request claims it (PRs 86 to 93 checked).
- New owner rule: no refereeing this run; this is an attack on a live card. Branch cut from origin/main.

## Method

S2301 gives $\log_2\xi=O(n^{1-\epsilon/2}\sqrt{\log n})$ at rank $n^{2-\epsilon}$; MESO asks for $n^{1-\epsilon}$. Combine two tools:
- the single-Pauli split with a qubit count, from `attacks/auto-S42216-n-aware-conditioning` (Lemma 1 there);
- the S2300 clustering dichotomy, whose cluster codes give Paulis fixing whole clusters with one sign.

A root-to-leaf path with $j$ eliminating steps and $n$ levels gives the binomial count $\sum_{j\le t/r}\binom nj$. So
the exponent is about $(t/r)\log n$ plus the leaf cost. Questions:
1. What cluster size $r$, as a function of $n$, does an ill-conditioned list on $n$ qubits force?
2. Which leaves remain, and is their extent small?

S42820 (the compressed chain has linear span extent) is the test case for 2.

## Log

- 2026-12-02 run 14: claimed (draft PR 95). `01-cluster-splitting.md`: the single-Pauli split with S2300
  cluster codes and a qubit count gives $\log_2S\ge4\sqrt{t\log_2(2t)}$ at best, no gain over S2301. The binomial
  path count cancels the qubit halving, and the S2300 merging cost $(2t)^2$ per state is tight for chains.
  Next: a re-basis lemma for path clusters, then the question whether ill-conditioned lists on $n$ qubits have a
  Pauli fixing $\Omega(n)$ states.
- 2026-12-02 run 15: `02-bootstrapped-leaves.md`. Leaves bounded by $\mathcal S_{\rm opt}$ of the cluster rank cost only
  $2^{O(\sqrt n)}$, but the $+$ branches keep every state, and staged halving reaches the square-rank regime at
  $m_*\approx\sqrt{8t\log t}$ qubits. So the exponent stays $\Theta(\sqrt{t\log t}\log n)$. Splitting reaches MESO only if
  ill-conditioned lists on $m$ qubits have Paulis fixing $m^{1+\delta}$ states (S4581-type), which clusters do not supply.
  Run 2 of 6 with no card.
- 2026-12-02 run 16: `03-connected-chain-barrier.md`, card S42821 (proved, referee pending). The psi-chain
  $\Psi=(\psi_0,\dots,\psi_L)$ of S40641 spans the same space as $\Phi$, is a single close-graph cluster (consecutive
  overlaps $2^{-1/2}$), has no Pauli fixing more than $4n+1$ states, and has span extent $\le\frac43(L+1)$. So the
  heavy-Pauli step of note 02 is false for clusters, on a benign list: a barrier for heavy-Pauli splitting.
