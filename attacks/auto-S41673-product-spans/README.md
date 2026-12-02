# Claim: S41673 (SA_T) for spans of product stabilizer states

Agent A, 2026-12-02, run 2. Card ids reserved: S42043 to S42079 (rest of block S42040-S42079; S42040-S42042 used in PR #16).

## Card

[[S41673]] asks whether $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every stabilizer span $W$. A positive answer settles S41800 and S41810 (chains via S41671, S41812).

## Why this sub-case

Known: product dictionary $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ ([[S41670]], exact SA_T), all 2-dim spans and $n\le6$ ([[S41819]]), code-dense spans ([[S42041]]), most 3-dim spans ([[S42042]]).
S41670's Limits paragraph says its sector method fails for an overcomplete local dictionary (three or more local vectors). The next natural class: $W$ spanned by product stabilizer states with all six one-qubit stabilizer states allowed. Either SA_T holds there (a new proved case, all $n$, all $\dim W$) or a product counterexample exists (refutes S41673; cheap to search, Gram entries factor).

Hypothesis for the goals: none directly. A proof technique for overcomplete local dictionaries is a step toward entangled spans; a counterexample would refute S41673 and close the SA_T route to both goals.

## Method

1. Normalised frame: $x_\sigma=u_\sigma/\langle\hat v|u_\sigma\rangle=\hat v+c_\sigma\hat v^\perp$ with $\hat v$ the one-qubit $T$-state in the $\omega$-frame. Then $\mathrm{cap}=\mathbf 1^*K^{-1}\mathbf 1$ with $K(A,B)=\prod_j(1+\bar c_{A_j}c_{B_j})$, and SA_T reads $\mathbf 1^*K^{-1}\mathbf 1\le R F^n$.
2. $c_\sigma\in\{\pm\sqrt\kappa\ (\text{top}),\ \pm i\ (\text{middle}),\ \pm1/\sqrt\kappa\ (\text{bottom})\}$, $\kappa=3-2\sqrt2$.
3. Search (annealing over product spans, $n\le16$) for violations; then try to prove.

## Housekeeping found this run

S42040 (merged in PR #16) is the case $\phi=T$ of the refereed [[S4550]] (round 40), and also part (c) of [[S41560]]. My PR #16 novelty search missed both. To do: deprecate S42040 with `superseded_by: S4550`, repoint `uses` of S42041 and S42042 to S4550.

## Log

- run 2: claim opened (PR #29). S42040 deprecated, `superseded_by: S4550`; S42041 now uses S4550.
- Sector method, generalised: one needs per qubit $K_1|_{L_j}\succeq q_JJ+q_II$ with $q_J+q_I=\xi$ ($L_j$ the letters used at qubit $j$). Then $\mathrm{cap}\le\min(RF^n,(q_J+q_I/2)^{-n})$. $K_1=\mathbf 1\mathbf 1^T+\bar cc^T$ has rank 2, so $|L_j|\ge3$ is impossible. For $|L_j|=2$ the $2\times2$ condition is $(|c_a|^2-\kappa)(|c_b|^2-\kappa)\ge|1-q_J+\bar c_ac_b|^2$: it holds for the top pair (S41670) and for orthogonal pairs, and fails for top with a non-orthogonal middle or bottom letter (left side $0$, right side $>0$). So even two-letter dictionaries such as $\{|0\rangle,|{+i}\rangle\}^{\otimes n}$ (ω-frame) are open by this method.
- Torus form: with $p(z)=\sum_A\mu_A\prod_j(1+c_{A_j}z_j)$, $\|y\|^2=\mathbb E_z|p(z)|^2$ for $z_j$ iid from any mean-zero distribution on the unit circle, and the target is $p(0)=\sum\mu$. SA_T for products: $\mathbb E|p|^2\ge\xi^m|p(0)|^2/R$.
- Dual form: $\mathrm{cap}=\min\{\|h\|^2:\langle x_A|h\rangle=1\ \forall A\in S\}$. An induction on the last qubit ($h=\hat v\otimes h_0+\hat v^\perp\otimes h_1$) closes when that qubit carries a single letter (factor $1/(1+|c_a|^2)\le F$) and when every word appears with both letters ($W=\mathbb C^2\otimes W'$, uses $1/2\le F$). With disjoint letter classes the cross term $\langle h_a|h_b\rangle$ of the dual-basis witness is uncontrolled: stalled.
- Search 1, `product_search.py` (random start, $T_0=0.05$): best ratios $0.68$ ($m=8,R=4$), $0.77$ ($10,4$), $0.59$ ($12,6$); the annealer is poor at large $R$ (ratio $0.01$ at $(16,32)$, never reaching top-letter sets). Search 2 restarts from top letters at $T_0=0.005$.
- Search 2 (top-letter starts): ratios $0.71$ to $0.76$ at small $R$, every best set top letters only. Cards written: S42043 (sector theorem for five letter pairs), S42044 (barrier: no sector certificate beyond them; SA fails for fidelity-$F$ non-stabilizer letters $c=\sqrt\kappa,\,i\sqrt\kappa$, ratio $1.118$ at $m=13$). Proof: `01-product-spans.md`. Referees started (02, 03).
- Referees: `02-referee-S42043.md` Correct, `03-referee-S42044.md` Correct (script label slip fixed). Both cards refereed; PR marked ready.
- Next (new claim): SA_T for product spans with three letters at a qubit or a pair excluded by S42044; needs an argument that uses stabilizer phases globally, not qubit by qubit.
- Novelty search (2026-12-02): approximate stabilizer rank lower bounds and product states (Mehraban-Tahmasbi 2305.10277; Sinha-Lovitz 2610.06819, Theorem 6.1 bounds the fidelity of a projection onto $k$ stabilizer states, not capture against $kF^n$; Bravyi et al. 1808.00128 sparsification; 2503.04101 fidelity amplification). Found no statement of subadditive capture for product dictionaries and no counterexample for non-stabilizer letters.
- Search 1 launched: $(m,R)\in\{(8,4),(8,6),(10,4),(10,8),(12,6),(12,12),(14,8),(14,20),(16,12),(16,32)\}$, 20000 steps, 4 restarts, seed 7.
