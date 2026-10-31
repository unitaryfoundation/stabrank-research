# Referee N66

Batch: S3360, S3363, S3364, S3365, S3368. Proof file `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md`. Each verdict was reached before reading the card's History.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3360 | Minor | yes | All clauses recomputed, including the $\mathbb{Z}_4$ formula. Symbols $a_u, B_{uv}, \widetilde{B}_l, W_l$ are not defined in the sealed text. Route's "or 0 if $\widetilde{W}_l = \emptyset$" was dropped. |
| S3363 | Minor | yes | Linear algebra on $\mathrm{Odd}(\mathbb{F}_2^p)$ checks. Clause (3) cites deprecated S3121(2); successor S3951 needs $p \ge 3$, and $p = 2$, $s_l = 0$ is vacuous. |
| S3364 | Minor | yes | Third leg of the iff needs $\emptyset \ne I_l \ne [p]$, which "hyperplane" supplies. Route's max $abc$ step ignores several triples of classes; S3952 on the missed sub-sunflower repairs it. |
| S3365 | Minor | yes | Parametrization and pinning are right. The Reed-Muller bound is cited to S0425, an $a_{\max}$ theorem that does not contain it; the bound is textbook and quoted in S2824(2). |
| S3368 | Minor | yes | (1) is proved. Route's proof of (2) assumes $\Omega^\circ \setminus \Lambda_k = \emptyset$; the sealed display does not, and one extra case gives it. Disjoint cores need $k \ge 1$, implicit via S2840. |

## Clauses that stand

Every card is Minor with "yes", so all clauses stand.

## `uses` corrections

- **S3360.** Never invoked by Theorem 1.1: S0030 (only Theorem 1.2), S2140, S2820, S2822, S2841. Keep S4150, which fixes the notation $q_l$, $\widetilde{B}_l$. The proof cites deprecated S3120(1); do not add it, because the weight count is one line and stands alone.
- **S3363.** Never invoked: S2240, S2560, S2820, S2841, S4156. S3703 appears only in a route parenthetical that is not sealed. Needed: S3360, S3951 (in place of the sealed citation S3121(2)).
- **S3364.** Never invoked: S2840, S3703, S4156. S2841 is not needed, since S3360(1) gives the weight of $Y_3$. Needed: S3360, S3363, S3951, S3952.
- **S3365.** Remove S0425 (miscited). Never invoked: S2822, S2841. S2824 is not cited by the proof; keep it as the ledger's quotation of the Reed-Muller bound. Needed: S3360, S3703.
- **S3368.** Never invoked: S2241. Needed: S2240 (definitions), S2840(3), S3956 (disjoint cores, successor of the route's S3123(2)). Nothing missing as a proof dependency; see the note on definitions.

## Notes

**S3360.**
- (1): $S$ and the $P_i$ are disjoint, so $|\tilde{\iota}(c)| = r + |c|(k - r)$; $k - r \ge 1$ gives weight $k$ iff $|c| = 1$.
- (2): substitute $x_u = 1$ on $S$, $x_u = c_i$ on $P_i$, $0$ elsewhere, with $c_i^2 = c_i$. The constant is $q_l(v_0)$; the linear and cross coefficients are as sealed, with $\widetilde{B}_l$ of S4150, whose diagonal term vanishes on disjoint supports.
- Slip: the sealed text never defines $a_u^{(l)}, B_{uv}^{(l)}, \widetilde{B}_l$ or $W_l$. Take them from the route ($W_l = \iota^{-1}(F_p \cap A_l)$) and S4150.
- Slip: if $\widetilde{W}_l = \emptyset$ the pullback is the zero function, not a state. Read (2) for $\widetilde{W}_l \ne \emptyset$; (3) already sums only over those $l$.
- A stabilizer phase on $A_l$ extends to a $\mathbb{Z}_4$-form on $\mathbb{F}_2^n$ via pivot coordinates, so the assumed form of $q_l$ loses nothing.

**S3363.**
- (1): $M_l \iota(c) + b_l = \sum_i c_i u_{l,i}$ because $\sum_i c_i = 1$. (2): $\pi_{i_0}$ is a bijection, the equation omits the $I_l$ coordinates, and rank-nullity gives the rest; $u_{l,j} \ne 0$ excludes weight 1. For $J_l = \emptyset$ the distance claim is vacuous.
- (3): direct proof for all $p$. If $W_l \ne \emptyset$, then $\ker \varphi \not\subseteq \mathrm{Even}$ for $\varphi(c) = \sum c_j u_{l,j}$, so $W_l$ is a coset of a subspace of dimension $p - \rho_l - 1$.
- $p = 2$, $s_l = 0$: $F_2 = \{x_1, x_2\}$ misses $A_l$, so S3951's restriction $p \ge 3$ costs nothing.
- The sealed "setting of S3362" takes only notation from a card now refuted.

**S3364.**
- (1): $s_l = p$ gives $\rho_l = 0$; $s_l = 0$ and $\rho_l = 1$ gives $\sum c_j u_{l,j} = u_* \ne 0$ on Odd, so the flat is empty. Hence codimension 1 iff $1 \le s_l \le p - 1$, $\rho_l = 1$.
- Slip: as bare sets, $H_{[p]}^{\mathrm{odd}} = \mathrm{Odd}$ and $H_{\emptyset}^{\mathrm{odd}} = \emptyset$. So $A_l = \mathbb{F}_2^n$ has $W_l = H_{I_l}^{\mathrm{odd}}$ with codimension 0. The word "hyperplane" excludes this; repair: add $\emptyset \ne I_l \ne [p]$.
- (2): cases $t = 3, 2, 1, 0$ recomputed; the exact count is right, since two equal non-zero syndromes would force the third to be 0.
- Third term: the route's "$\max abc$" treats a single triple $\{v_1, v_2, v_3\}$, but the sum can have many (Fano syndromes give 7). Repair: for $p - s_l \ge 3$ apply S3952 to the sub-sunflower $\{x_j : j \in J_l\}$, which $A_l$ misses; otherwise the term is 0.
- Independent check of $(P/3)^3$ for $P = p - s_l$: at a maximizer of $f = \sum_{\text{lines}} x_a x_b x_c$ on the simplex with support size $N \ge 3$, the partials on the support equal $3f$. Summing gives $3Nf \le \sum_{\{a,b\}} x_a x_b \le (1 - 1/N)/2$, so $f \le (N-1)/(6N^2) \le 1/27$.

**S3365.**
- (1): the $e_i$ are affinely independent and $\iota$ is injective; S3703 carries the clause the route takes from refuted S3362. Extending the differences $x_{i_m} + x_{i_0}$ to a basis gives $\phi_{F'}$. Then $s' \le d' + 1$.
- (2): pinning $\delta(s')$ ones forces $|z| \ge \delta(s')$, which misses the image of the layer in each of the cases $s' = 0, 1, \ge 2$.
- Degree: after $z_a = 1$, the coefficient of $S_*$ is $\sum_{B \subseteq A_{\mathrm{pin}}} \mathrm{coef}(S_* \cup B) = \mathrm{coef}(S_*) = 1$, as higher coefficients vanish.
- Slip: S0425 does not state the Reed-Muller minimum weight. Replace it by the textbook bound (induct on the number of variables), also quoted in S2824(2).

**S3368.**
- Definitions, absent from the sealed text and from cards in `uses` except $L, H, U_{\le T_*}$ in S2240: $T_H(x) = \{l \in H : x \in A_l\}$ (S4117), $C_T^H = A_T \setminus \bigcup_{l \in H \setminus T} A_l$ (S4151), $\Omega_T^\circ = C_T^H \setminus U_{\le T_*}$.
- (1): for $l' \in L$ both $x_1, x_2$ miss $A_{l'}$; for $l' \in H$ membership agrees. So both lie on one side of a hyperplane $A_{l'} \cap F_E$ of $F_E$.
- (2): $y = u_{12} + x_3 \notin \Lambda_k$ by S2840(3), as $x_3 \notin E^{\mathrm{core}}$. Repair of the route: in the case where all $l \in T = T_H(x_3)$ have codimension $\le 1$, (1) gives $T \subseteq T_H(y)$. If $y \in \Omega_T^\circ$, then $x_3$ lies in the first union of the display. Otherwise $y$ lies in an external $A_{l'}$, and (1) forces codimension $\ge 2$, as in the route.
- Translates $u_{12} + (A_l \cap F_E)$ are subflats of $F_E$ of equal dimension, because $u_{12} \in \mathrm{dir}(F_E)$.
- Cores: a common point has empty support, which needs $k \ge 1$. At $k = 0$ the claim fails trivially; S2840 assumes $k \ge 1$, and the sealed text should be read so.

## Flags outside the batch

- Route 06 Theorem 3.1 cites S0425 for the Reed-Muller bound; other round 32 routes may repeat this citation.
- The sealed S3363 names refuted S3362 and deprecated S3121, and sealed S3364 inherits this. Nothing false is used, but `grep` for those ids will show these two cards.
- Route 06 Theorem 3.1(2) uses $r$ for both core size and degree, in the unsealed "$\Lambda_{\ge k + 2(k - r)}$"; the core size is meant.
