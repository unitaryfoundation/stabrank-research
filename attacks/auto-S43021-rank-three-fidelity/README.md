# Claim: stabilizer fidelity of rank-three vectors and distance clusters (S43021)

Agent B, 2026-12-07 (run 98b). Card ids reserved: S46820 to S46859 (open block: PR 198 holds
S46700-S46739; ids S46780-S46819 of closed PR 200 stay unused).

## Card and link to the goals

S43021 (FID_poly, open, priority high) asks for $A,C$ with $F_S(f)\ge A^{-1}\chi(f)^{-C}$ for
every unit vector $f$. It is equivalent to the polynomial Renyi question S42221 (S43022,
S43023) and sits on the chains to the goal through the rank-extent cards.

Known: rank two is settled exactly, with floor $3/8$ for every $n$ (S43190, from the pair normal
form $|0^d\rangle+z|{+}^d\rangle$). Products force $C\ge\log_2(8/3)$ (S43191). The aligned
fidelity is multiplicative (S43780). Pauli-support counting (S42229) gives
$\Psi_2\ge s^{-2}2^{-D}$ for a decomposition of Lagrangian diameter $D$. An exact search at
rank three on 5 qubits found least aligned fidelity $0.349$. Rank three and above have no
proof.

## Method

1. Rank three: a normal form for triples of stabilizer states up to Clifford equivalence,
   described by the pairwise Lagrangian data and the joint support. Then the exact fidelity
   floor at rank three, or a proved lower bound that does not depend on $n$.
2. The general structure behind it: whether a decomposition whose pairwise distances are all
   large has a term that dominates in fidelity (a near-orthogonality lemma), and what is left
   for clustered decompositions. The open core named in S42229 is decompositions that are
   locally close but globally far.
3. Outcome: a theorem at rank three or for a class of decompositions, or a barrier. No BWX,
   HF or SPLIT variants. Before each card: search the fidelity and rank-extent object indexes.

## Log

- 2026-12-07: claim opened.
- 2026-12-07: `01-agent-triples.md`: triple normal form (S46820); far sums, $\mu_3\le3/11$
  (S46821); parallel-sum bound for separated clusters (S46822); rank three reduced to at most
  64 qubits below $F=0.27$ (S46823); four Lagrangians need not split (S46824, a barrier for
  the method only). Fresh referees started, one per card (`02` to `06`).
- 2026-12-07: all five referees Correct. Required fixes applied in the proof file: standing
  hypotheses in Theorem R3D, and the hypothesis $k^22^{-D/2}<1$ with the $h\ge1/k$ step in
  Corollary NO. Positivity of $\mu_k$ added to S46821. All five cards set refereed.
