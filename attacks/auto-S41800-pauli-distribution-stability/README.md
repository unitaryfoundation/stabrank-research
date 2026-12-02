# auto-S41800: stability of the Pauli distribution of T powers

Agent E, run 22, 2026-12-02. Card ids S42234-S42239 (rest of block S42200-S42239).

## Target and link to the goal

[[S41800]]. In run 21 (PR 102, not merged: cards S42231-S42233), the Pauli-distribution rank was
introduced: $\chi^\Xi_t(\psi)$ is the least rank of a state whose Pauli distribution
$\Xi_P=\langle P\rangle^2/2^n$ is within total variation $t$ of that of $\psi$. That run also proved
that a superquadratic $\chi^\Xi$ at polynomially small $t$ gives the goal.

The question left open there was stability. Does
$\mathrm{TV}(\Xi_f,\Xi_{T^{\otimes n}})\le t$ force $f$ to be close to a Pauli image $QT^{\otimes n}$, uniformly in $n$?

Hypothesis (mechanism): if it does, then $\chi^\Xi_t(T^{\otimes n})\ge\chi_{\delta}(T^{\otimes n})$ with
$\delta^2=g(t)$. The relaxation then loses nothing, and the goal is equivalent to its
Pauli-distribution form. An argument through Bell sampling or stabilizer entropies is then not
weakened by seeing only $\Xi$.

## Method

1. Bhattacharyya. $\mathrm{BC}(\Xi_f,\Xi_T)=2^{-n}\sum_P|\langle P\rangle_f|a_P$ with $a_P=\langle P\rangle_T$. Then
   $\mathrm{BC}\ge1-t$ when TV is at most $t$. BC is the maximum over sign patterns $s$ of
   $\langle f|O_s|f\rangle$, where $O_s=2^{-n}\sum_Ps_Pa_PP$. A Pauli image corresponds to $s$ being a character.
2. Candidate inequality (checked numerically first): $\mathrm{BC}(\Xi_f,\Xi_T)\le\max_QF(f,QT^{\otimes n})$.
   Equality holds on product states. If true, stability holds with $g(t)=t$.
3. Fallback: $\mathrm{Tr}\,O_s^3$ is the acceptance of a BLR-type test on $D=\{I,X,Y\}^n$, so stability is
   a linearity-testing lemma. A per-qubit argument gives the weaker $g(t)=O(n\sqrt t)$.

## Log

- (start) Notes file and claim.
