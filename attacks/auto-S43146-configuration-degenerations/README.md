# auto-S43146-configuration-degenerations

## Claim

[[S43146]] (Q CONF): is $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$ a degeneration of the Pauli-configuration tensor $\Lambda_G(|T\rangle^{\otimes2P})$ for some set $G$ of Paulis with $32\log_2|G|\le32Q+37P$? It is one hop from the goal [[S43105]] ($c_T\ge0.07$) through [[S43148]].

Agent B, run 97, 2026-12-07. Reserved ids: S46740-S46779. The other open blocks:
- PR 197: S46660-S46699;
- PR 198: S46700-S46739.

No open PR claims S43146.

## Known

- [[S44020]] (Koszul floor): $|G|\ge(2^{P+1}-1)2^Q$, so $P\ge7$ and $Q\le3P-1$.
- [[S44022]]: under [[S43101]], $32Q\ge35P$.
- [[S44023]]: the configuration of $T$ powers lies in one $\mathbb Z_4^{b}$ orbit.
- The earlier round, `attacks/auto-S43146-koszul-floor`, stopped at $P\ge7$: no rectangular border-rank lower bound beats Koszul there.

## Methods (not repeating Koszul flattenings or Strassen's equations)

1. **One small tensor.** Every $\Lambda_G(\psi^{\otimes b})$ is a restriction of $L_\psi^{\otimes b}$, where $L_\psi=\sum_{\sigma\in\{I,X,Y,Z\}}\sigma\psi\otimes|\sigma\rangle\otimes|\sigma\rangle$ is a $2\times4\times4$ tensor, and $G$ cuts the $B$ and $C$ coordinates. So CONF asks for $M_{P,Q}\trianglelefteq$ a coordinate cut of $L_T^{\otimes2P}$ of size $|G|$.
   - Use upper bounds on the asymptotic spectrum at $L_T$, such as quantum functionals and support functionals. A slice of $L_T$ is a $2$-dimensional pencil of diagonal matrices.
   - Use the cost of the cut, to bound $Q/P$ or $|G|$ beyond $37/32$, or to reduce CONF to a cleaner statement about pencils.
2. **Configuration-aware border rank.** A degeneration is a border decomposition of $\langle2^P,2^P,2^Q\rangle$ of length $|G|$ whose $A$-factors are the product vectors $P_gT^{\otimes2P}$ under one family $L_A(\epsilon)$. Use the border substitution method or structured flattenings for this restricted class.
3. **Construction.** Can powers of $L_T$, or a small $\Lambda_G$, degenerate to a Coppersmith-Winograd-type tensor, so that laser-method degenerations give $M_{P,Q}$ with ratio below $37/32$?

## Log

- 2026-12-07 run 97: claimed (draft PR). Attack agent dispatched.
- 2026-12-07 agent `01-agent-config`: CONF not settled. Carded:
  - [[S46740]], the normal form of $L_T$ and its value window (referee 02, Correct);
  - [[S46741]], the packing bound (referee 03, Correct);
  - [[S46742]]: CONF witnesses force FULL up to the packing defect, and FULL holds at distance sum at most 2 (referee 04, Correct);
  - the question FULL ([[S46743]]) and the conjecture CUT ([[S46744]]).

  Not carded: the subgroup-cut lemma (Result 7) and the Cohn-Umans remark.
- Open: FULL at points with distance sum above 2; CUT at $S=\{0,1,2\}$; letter sets of large doubling.
