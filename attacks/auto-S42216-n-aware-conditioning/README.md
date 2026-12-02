# auto-S42216-n-aware-conditioning

Agent C, run 10, 2026-12-02. Reserved card ids S42820 to S42859.

## Card

S42216 (Conj EXT_lin): there are $\epsilon>0$ and $\theta'<\theta=\log_2(1/\cos^2\frac\pi8)$ such that for all
large $n$, every nonzero $n$-qubit $v$ with $\chi(v)\le n^{2+\epsilon}$ has $\xi(v)\le2^{\theta'n}\|v\|^2$.

## Why this card

- Live, with a refereed one-hop chain to the goal: S42216 -> S42217 (refereed) -> S41800.
- No attempt is recorded on it, and no open pull request claims it (PRs 69, 77, 78, 79, 80 checked).
- New owner rule: I referee nothing this run; this is an attack on a live card.

## Method

Every known rank-extent bound (S2301, S40887, the clustering of S2300) is blind to the qubit count $n$
and stops at $2^{\Theta(\sqrt k)}$, which at $k=n^{2+\epsilon}$ is worse than the trivial $2^n$.
EXT_lin only asks for a linear exponent below $\theta\approx0.228$, so I use $n$ explicitly:

1. support bound: $\xi(v)\le\min_B|\bigcup_i\mathrm{supp}_B(s_i)|\,\|v\|^2$ over stabilizer bases $B$, with
   no coefficient blow-up (cancellation is harmless);
2. Gershgorin leaves: pairwise overlaps at most $1/(2t)$ give $\xi(v)\le2t\|v\|^2$;
3. Pauli halving with a qubit count, $\sqrt{S(t,n)}\le\sqrt{S(t-a_-,n-1)}+\sqrt{S(t-a_+,n-1)}$ (norms add in
   squares), and code clustering in between.

Question: how many factor-2 halvings does a rank-$t$ list force before it reaches a Gershgorin
leaf or a small support? If at most $\theta'n$, then EXT_lin holds. If not, card the obstruction as a
barrier for this family of methods.

## Log

- 2026-12-02 run 10: claimed (draft PR 81).
  `01-halving.md`: syndrome-splitting lemma (cancellation-free) and Gershgorin leaves.
  `02-first-tests.md`: chains cost quasi-polynomially; the AND-pair family costs about $2^{n/2}$
  with Gershgorin leaves although it looks benign, so the leaf (conditioning) is the obstruction.
  Next: heavy-Pauli dichotomy aimed at the weaker bound $\xi\le\mathrm{poly}(t)2^{n/2}$.
- 2026-12-02 run 11: corrected note 01 (splitting can orthogonalise a close pair in one branch,
  example $|00\rangle,|{+}{+}\rangle$ split by $YY$) and note 02 accordingly.
  `03-induction.md`: induction on $n$ for $S\le At^B2^{(1-\delta)n}$ closes whenever a Pauli fixes a constant
  fraction of the list, any signs. It fails on large ill-conditioned close-graph components with
  only polynomially heavy Paulis. Next: build such a list (transversal family-B blocks) and
  decide its extent.
- 2026-12-02 run 12: `04-rebasis.md`. (1) Correction: family B costs at most $3^rt$ (X-basis support
  bound), so it is not an obstruction. (2) S40641 (compressed chain) is a carded instance of the
  open case. Its span re-bases to $u_k=\psi_{k-1}(-1)^{\ell_k}$, with overlaps zero until a linear
  dependence among the $\ell$'s, so $S\le2(L+1)$ on S40641's event (claim, not refereed). (3) Block
  elimination (S2301) with a qubit count gains nothing: the Jensen factor 2 cancels the halving.
  Next: a re-basis lemma along spanning trees of the close graph. Run 3 of 6 with no card.
- 2026-12-02 run 13: `05-compressed-chain-span.md` proves the run-12 claim as card S42820 (proved, sent to
  a fresh referee). For a random choice of the forms, S40641's list keeps its properties (1)-(3) and its span has
  $\xi\le\frac43(L+1)$, with rank $s>n^2$ in the regime of S42216. The barrier is list-level only. This settles a test case,
  not S42216, and does not move the goals.
