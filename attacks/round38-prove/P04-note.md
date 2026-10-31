# Round 38, P04 note: pruned hypergraph slicing

Agent P04, 2026-10-31. Nothing was run. This note holds the proofs of the new cards S4350-S4356 and the reasons for the outcomes on S3335, S3336, S3337, S3345. Cards S4341-S4346 are those of `attacks/round38-prove/cards-P03/`, proved in `attacks/round38-prove/P03-note.md` and not yet refereed. Every section that rests on one says so.

## 0. Setting and the closure step {#sec-0}

Throughout, the setting is S3920 with $T_* \ge T^\flat(k, e_{\mathrm{cut}})$ and $e_{\mathrm{sh}} := e_{\mathrm{cut}}$. This $e_{\mathrm{sh}}$ is the sealed $e_{\mathrm{sh}}$ of S3335-S3337; their $e_{\mathrm{cut}}$ is $e_{\mathrm{sh}} + 2$. Write $U := U_{\le T_*}$, $\mathcal{M} := \varpi^{-e_{\mathrm{sh}}}R$, $m := |H_{\mathrm{deep}}|$, $e_l := -v_\varpi(c_l)$, $T_\#(e) := a_\# - 1 + \lceil\frac{k}{2}(e + 3)\rceil$, so $T^\flat = T_\#(e_{\mathrm{sh}} + 2)$. For a shift $d$ take $\tilde{c}$, $\mathcal{H}_m$, $\mathcal{R}_m$, $\mathcal{E}_m$, $\mathcal{O}$, $E = U \cup \mathcal{E}_3 \cup \mathcal{E}_4 \cup \mathcal{O}$ as in S4342.

**Hilbert function.** $h_X(k)$ is the dimension of the space of functions on $X \subseteq \mathbb{F}_2^n$ induced by polynomials of degree at most $k$ (S0047). Three facts.

- (H1) $h$ is monotone in $X$, and $h_{X \cup Y}(k) \le h_X(k) + h_Y(k)$, since restriction to $X$ and to $Y$ is injective on functions on $X \cup Y$.
- (H2) If $A$ is a flat, $h_A(k) = D_k(\dim A)$.
- (H3) $h_{\Lambda_k}(k) = \binom{n}{k}$: for $y \in \Lambda_k$ the monomial $\prod_{i \in \mathrm{supp}\,y} x_i$ is $1$ at $y$ and $0$ at the other points of $\Lambda_k$.

**Atoms are fibres.** (A) If $Q \subseteq H_{\mathrm{deep}}$, $|Q| \ge 2$ and $A_{Q,a} \ne \emptyset$, then $\dim A_Q \le \dim A_{Q,a} + |Q| - 1$. Indeed $A_{Q,a}$ is cut out of $A_Q$ by the conditions of S2940, and these are $|Q| - 1$ affine equations, because each $\lambda_l$ is affine on $A_l$ (S2260, setting).

**Lemma 0 (closure for the web; rests on S4342).** In this setting $\binom{n}{k} \le h_E(k)$. If moreover $a_\# = k$, then $\binom{n}{k} \le |E \cap \Lambda_k| + h_{E^+}(k)$, with $E^+ := \{x \in E : |x| > k\}$.

*Proof.* If $\Lambda_k \subseteq E$: (H1), (H3) give the first bound, and the second holds because $|E \cap \Lambda_k| = \binom{n}{k}$. Otherwise let $P := \Lambda_k \setminus E \ne \emptyset$. Write the web $G$ of S4342 as a sum of pieces $b_\alpha\tau_\alpha\mathbf{1}_{F_\alpha}$ with $b_\alpha \ne 0$, $e_\alpha = \max(0, -v_\varpi(b_\alpha))$. All $b_\alpha$ lie in $\mathbb{Q}(i)$ and each $\tau_\alpha$ is a Clifford phase on $F_\alpha$. Apply S3621 with $a = a_\#$, which is allowed since $|P| \le \binom{n}{k}$. Piece condition: a piece $\tilde{c}_l\tau_l\mathbf{1}_{A_l}$, $l \in H$, has $e_\alpha \le e_{\mathrm{sh}} + 2$, since $\tilde{c}_l \in \mathcal{M}$ on $H_{\mathrm{top}}$ by S3920(b) and $\tilde{c}_l = c_l$ of depth at most $e_{\mathrm{sh}} + 2$ on $H \setminus H_{\mathrm{top}}$; and $\dim A_l > T_* \ge T_\#(e_{\mathrm{sh}} + 2) \ge T_\#(e_\alpha)$. A piece on $A_{Q,a}$, $(Q,a) \in \mathcal{H}_3 \cup \mathcal{H}_4$, has $e_\alpha \le e(Q,a)$ and $\dim A_{Q,a} > T_\#(e(Q,a)) \ge T_\#(e_\alpha)$. So every $\alpha$ has $\dim F_\alpha \ge a_\# + \lceil\frac{k}{2}(e_\alpha + 3)\rceil$. By S4342(1), $G = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n \setminus E$, which is the congruence hypothesis. S3621(1) gives the first bound and S3621(2) the second. $\square$

This is the first paragraph of the proof of S4343, repeated because S4343 states only the split form, and the sets below are not disjoint from one another.

## S4350: low pairs and low triples absorb residual atoms of the shifted web {#s4350}

Rests on S4342. Compare S3641, S3644, where the web is unshifted, the threshold is higher by $k$ dimensions, and all of $\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U$ is kept.

**Statement.** For integers $t_2, t_3 \ge -1$ put
$$\mathcal{P}_{t_2} := \{P \in \tbinom{H_{\mathrm{deep}}}{2} : A_P \ne \emptyset,\ \dim A_P \le t_2\}, \qquad \mathcal{S}_{t_3} := \{S \in \tbinom{H_{\mathrm{deep}}}{3} : A_S \ne \emptyset,\ \dim A_S \le t_3\}.$$
Let $\mathcal{F}(t_2, t_3)$ be the set of $(Q,a) \in \mathcal{R}_3 \cup \mathcal{R}_4$ such that $Q$ contains no member of $\mathcal{P}_{t_2} \cup \mathcal{S}_{t_3}$, and $\mathcal{J}(t_2, t_3) := \bigcup_{(Q,a) \in \mathcal{F}(t_2, t_3)} \Omega_{Q,a}^\circ$. Let $J''$ be the number of Hadamard atoms in $\mathcal{F}(t_2, t_3)$ and $J'$ the number of the others. Then:

1. $\binom{n}{k} \le |L|\,D_k(T_*) + |\mathcal{P}_{t_2}|\,D_k(t_2) + |\mathcal{S}_{t_3}|\,D_k(t_3) + h_{\mathcal{J}(t_2,t_3)}(k) + h_{\mathcal{O}}(k)$.
2. $h_{\mathcal{J}(t_2,t_3)}(k) \le J'\,D_k(T^\flat) + J''\,D_k(T_\#(e_{\mathrm{sh}} + 4))$.
3. If $t_3 \ge T^\flat + 2$, then $\mathcal{F}(t_2, t_3)$ contains no 3-atom.

An empty family contributes $0$, so $t_2 = -1$ or $t_3 = -1$ switches that budget off.

**Proof.** Let $B := \bigcup_{P \in \mathcal{P}_{t_2}} A_P \cup \bigcup_{S \in \mathcal{S}_{t_3}} A_S$. Let $(Q,a) \in \mathcal{R}_3 \cup \mathcal{R}_4$. If $Q$ contains $Z \in \mathcal{P}_{t_2} \cup \mathcal{S}_{t_3}$, then $\Omega_{Q,a}^\circ \subseteq A_Q \subseteq A_Z \subseteq B$. Otherwise $(Q,a) \in \mathcal{F}(t_2, t_3)$ and $\Omega_{Q,a}^\circ \subseteq \mathcal{J}(t_2, t_3)$. So $\mathcal{E}_3 \cup \mathcal{E}_4 \subseteq B \cup \mathcal{J}(t_2, t_3)$, and
$$E \subseteq U \cup B \cup \mathcal{J}(t_2, t_3) \cup \mathcal{O}.$$
Clause 1 follows from Lemma 0, (H1), (H2), the bound $h_U(k) \le |L|\,D_k(T_*)$, and $D_k$ increasing on non-negative integers. A family that is empty contributes nothing, whatever $D_k(-1)$ is.

Clause 2. A pair $(Q,a) \in \mathcal{R}_m$ is non-clean with $\dim A_{Q,a} \le T_\#(e(Q,a))$. By S4342(2), $e(Q,a) \le e_{\mathrm{sh}} + 2$ unless it is a Hadamard 4-atom, and then $e(Q,a) \le e_{\mathrm{sh}} + 4$. Since $T_\#$ is increasing and $\Omega_{Q,a}^\circ \subseteq A_{Q,a}$, (H1), (H2) give the bound.

Clause 3. If $(S,b) \in \mathcal{R}_3$ then $\dim A_{S,b} \le T_\#(e(S,b)) \le T^\flat$ by S4342(2), so $\dim A_S \le T^\flat + 2 \le t_3$ by (A). Thus $S \in \mathcal{S}_{t_3}$, and $S$ contains a member of the family. $\square$

**Test.** At $t_2 = n$: every $Q$ has $A_Q \ne \emptyset$, so it contains a member of $\mathcal{P}_n$, $\mathcal{J} = \emptyset$, and the bound is $\binom{n}{k} \le |L|\,D_k(T_*) + |\mathcal{P}_n|\,D_k(n) + h_{\mathcal{O}}(k)$. This is trivial when $\mathcal{P}_n \ne \emptyset$, as $D_k(n) \ge \binom{n}{k}$. When $\mathcal{P}_n = \emptyset$ no two pieces of $H_{\mathrm{deep}}$ meet, so S2240(2) gives $A_l \subseteq U$ for $l \in H_{\mathrm{deep}}$. Then $\mathcal{O} = \emptyset$, there are no atoms, $E = U$, and the bound is Lemma 0 itself.

## S4351: pruned slicing, the polynomial bound, the on-layer form {#s4351}

Rests on S4342, S4343.

**Statement.** In the setting of S4342:

1. If $\mathcal{O} = \emptyset$, in particular if $\mathrm{Ov}_5(H_{\mathrm{deep}}) \subseteq U$, then
$$\binom{n}{k} \le |L|\,D_k(T_*) + \Bigl(4\tbinom{m}{3} + 8\tbinom{m}{4}\Bigr) D_k(T_\#(e_{\mathrm{sh}} + 4)),$$
and if also $T_* = T^\flat$, a decomposition with $M$ pieces has $M^4\,D_k(T_\#(e_{\mathrm{sh}} + 4)) \ge \binom{n}{k}$.
2. If $a_\# = k$ and $\mathrm{Ov}_5(H_{\mathrm{deep}}) \cap \Lambda_k \subseteq U$, then with $E_0 := U \cup \mathcal{E}_3 \cup \mathcal{E}_4$ and $X^+ := \{x \in X : |x| > k\}$,
$$\binom{n}{k} \le |E_0 \cap \Lambda_k| + h_{(E_0 \cup \mathcal{O})^+}(k).$$
3. If $H_{\mathrm{top}} = \emptyset$, then $d = 0$, $\mathcal{R}_3 = \mathcal{R}_4 = \emptyset$, $\mathcal{O} = \emptyset$ and $\binom{n}{k} \le |L|\,D_k(T_*)$.

**Proof.** 1. If $\mathrm{Ov}_5(H_{\mathrm{deep}}) \subseteq U$ then $\mathcal{O} = \emptyset$, since $\mathcal{O} \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U$ by definition. S4343 with $h_{\mathcal{O}}(k) = 0$ gives $\binom{n}{k} \le |L|\,D_k(T_*) + |\mathcal{R}_3|\,D_k(T^\flat) + |\mathcal{R}_4|\,D_k(T_\#(e_{\mathrm{sh}} + 4))$. Atoms are indexed by $a \in W_Q$ and $|W_Q| = 2^{|Q| - 1}$, so $|\mathcal{R}_3| \le 4\binom{m}{3}$, $|\mathcal{R}_4| \le 8\binom{m}{4}$; and $T^\flat \le T_\#(e_{\mathrm{sh}} + 4)$. For the last claim, $4\binom{m}{3} + 8\binom{m}{4} = \frac{1}{3}m(m-1)^2(m-2) \le m^4$ for every integer $m \ge 0$, $|L| \le |L|^4$, and $|L|^4 + m^4 \le (|L| + m)^4 \le M^4$.

2. $\mathcal{O} \cap \Lambda_k \subseteq (\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U) \cap \Lambda_k = \emptyset$, so $E \cap \Lambda_k = E_0 \cap \Lambda_k$, and $E^+ = (E_0 \cup \mathcal{O})^+$. Apply the second bound of Lemma 0.

3. Condition (a) of S3920 forces $d = 0$, so $\Delta_d = 0$ everywhere. Then every 3-atom is clean, $\mathcal{H}_3 = \emptyset$, every 4-atom is clean, $\mathcal{H}_4 = \emptyset$, and $\mathcal{O} = \emptyset$. So $E = U$, and Lemma 0 with (H1), (H2) finishes. $\square$

**Remarks.** (i) Clause 3 is also S3931 at $d = 0$. At $e_{\mathrm{sh}} = k - 3$, $k \ge 3$, its hypothesis says that no piece of $H$ has depth above $k - 1$, and it gives $|L| \ge \binom{n}{k}/D_k(T^\flat(k, k-3))$, with $T^\flat(k, k-3) = a_\# - 1 + \lceil\frac{k(k+2)}{2}\rceil$, with no pruning and no hypergraph. (ii) Clause 2 shows what the on-layer hypothesis of the sealed S3335 buys: $\mathcal{O}$ leaves the first term and stays in the second. S3621 needs the web at off-layer points, so I see no way to drop it. I have no example showing that it cannot be dropped. (iii) The web of S4342 has at most $|H| + 3|\mathcal{H}_3| + 4|\mathcal{H}_4| \le |H| + 12\binom{m}{3} + 32\binom{m}{4}$ pieces. This is the honest form of the sealed $R_{\mathrm{deep}}$ and of the $O(L^4)$ of S3336; S3621 does not charge for it.

**Test.** $k = 3$, $e_{\mathrm{sh}} = 0$: $T^\flat = a_\# + 7$, as in S3933; $T_\#(4) = a_\# - 1 + \lceil\frac{21}{2}\rceil = a_\# + 10$. At $m = 4$: $4 \cdot 4 + 8 = 24 = \frac{1}{3} \cdot 4 \cdot 9 \cdot 2$. At $m = 3$: $4 = \frac{1}{3} \cdot 3 \cdot 4 \cdot 1$.

## S3335: outcome B, successors S4351, S4350, with S4342, S4343 {#s3335}

The sealed text cannot be proved as it stands. Its faults, each independent of the others:

1. **Undefined objects.** $\mathcal{D}_k(\mathbb{F}_2^n)$, "Dicke-hierarchy state", $H_l$, $\dim W_S$, $\mathcal{R}_\bullet^{\mathrm{hi}}$ and $k_{\mathrm{eff}}$ occur in no other card with a meaning. `the prior result` is a placeholder. S2683 is a classification of 4-cells, not a solver (round 36, Z5). S3330 is refuted.
2. **Threshold.** "Hull-dimension threshold $T_* \ge 3$" gives nothing at small $T_*$: the closure needs a dimension cutoff $T_* \ge T^\flat$ with $L$ the low pieces. This is the correction of S3920, against CE-A of `attacks/round35-repair/referee-R15.md`, and it is why S3338 fell.
3. **Shells.** "$1 \le e \le k - 1$" is not a property of a decomposition. Read as a hypothesis, it makes the cutoff $e_{\mathrm{sh}} = k - 3$ unconditional and removes the need for the theorem: S4351(3).
4. **Depth at Type $(4)$.** Clause 1 claims depth at most $e_{\mathrm{cut}} = e_{\mathrm{sh}} + 2$ on all 4-cells. For corrections by the phases of the cell this fails at Hadamard atoms. Example: for $e \in \{e_{\mathrm{sh}} + 3, e_{\mathrm{sh}} + 4\}$ take $c = \varpi^{-e}(1,1,1,1)$ on $\mathbb{F}_2^n$, $\tau = (1, (-1)^{x_1}, (-1)^{x_2}, (-1)^{x_1 + x_2})$. The sum is $4\varpi^{-e}\mathbf{1}_{x_1 = x_2 = 0} = -\varpi^{4-e}\mathbf{1}_{x_1 = x_2 = 0}$, of depth at most $e_{\mathrm{sh}}$, constant on four blocks of dimension $n - 2$. For $n - 2 > T_*$, S3688 realizes it, the atom has all four rows, and S4341(2) says $f = c$ is the only solution. With linear signs as here, a single piece of depth at most $e_{\mathrm{sh}}$ on $\{x_1 = x_2 = 0\}$ would do. With quadratic signs the support is an intersection of quadrics, not a flat, so no single piece does it, and no card says what does.
5. **On-layer hypothesis.** The pruning condition is stated on $\Lambda_k$, but S3621 needs the web at off-layer points. See S4351(2).
6. **Clause 2.** "A polynomial-in-$L$ stabilizer rank decomposition" has no content as an upper bound: the decomposition with $M$ pieces is given. The true statement runs the other way, a lower bound on $M$: S4351(1).

Reading $e_{\mathrm{sh}}$ of the card as $e_{\mathrm{cut}}$ of S3920, the rest is sound. Sealed clause 1 is S4342 (exact web off $E$), with the Hadamard exception in S4342(2). Its 1-cells are S2240(2), its 2-cells S3921(2). Sealed clause 2 is S4343 at the slicing level, S4350 with low pairs and triples, which is route Theorem 5.1(4), and S4351 under pruning. `superseded_by`: S4351, the card that carries the sealed hypothesis.

## S4352: pruned 2-3-4 slicing at $k = 5$ {#s4352}

Rests on S4342, S4343, through S4350, S4351.

**Statement.** Let $k = 5$, $n \ge 5$, $e_{\mathrm{sh}} \in \{0, 2\}$, $T_* = T^\flat(5, e_{\mathrm{sh}})$, that is $a_\# + 12$ at $e_{\mathrm{sh}} = 0$ and $a_\# + 17$ at $e_{\mathrm{sh}} = 2$. Let $\bar{T} := T_\#(e_{\mathrm{sh}} + 4)$, that is $a_\# + 17$ and $a_\# + 22$. In the setting of S4342, for every admissible shift and every integer $t \ge T_*$, with $\mathcal{J}_t := \mathcal{J}(t, -1)$ of S4350:

1. $\binom{n}{5} \le \bigl(|L| + \binom{m}{2}\bigr) D_5(t) + h_{\mathcal{J}_t}(5) + h_{\mathcal{O}}(5)$.
2. If $h_{\mathcal{J}_t}(5) + h_{\mathcal{O}}(5) \le (1 - \delta)\binom{n}{5}$ with $\delta > 0$, a decomposition with $M$ pieces has $M^2 D_5(t) \ge \delta\binom{n}{5}$.
3. If $\mathcal{O} = \emptyset$, then $M^4 D_5(\bar{T}) \ge \binom{n}{5}$.
4. If $e_{\mathrm{sh}} = 2$ and no piece of $H$ has depth above $4$, then $\binom{n}{5} \le |L|\,D_5(a_\# + 17)$.

**Proof.** Arithmetic: $\lceil\frac{5}{2} \cdot 5\rceil = 13$, $\lceil\frac{5}{2} \cdot 7\rceil = 18$, $\lceil\frac{5}{2} \cdot 9\rceil = 23$, so $T_\#(2) = a_\# + 12$, $T_\#(4) = a_\# + 17$, $T_\#(6) = a_\# + 22$. Clause 1 is S4350(1) at $t_2 = t$, $t_3 = -1$, with $|\mathcal{P}_t| \le \binom{m}{2}$, $\mathcal{S}_{-1} = \emptyset$, $D_5(T_*) \le D_5(t)$. Clause 2: $|L| + \binom{m}{2} \le |L|^2 + m^2 \le (|L| + m)^2 \le M^2$. Clause 3 is S4351(1). Clause 4: $H_{\mathrm{top}} = \{l \in H : e_l \ge 5\} = \emptyset$, then S4351(3). $\square$

For $n \ge 7$, $a_\# = 5$, so the cutoffs are $17$, $22$ and $\bar{T} = 22$, $27$. Clause 2 then reads $M = \Omega_\delta(n^{5/2})$ with $t = T_*$, the rate of S3644. The remainder differs from that of S3644: the threshold is lower, and clean atoms and the clean part of $\mathrm{Ov}_5$ leave it. This card does not prove S0045: the hypothesis of clause 2 is open.

## S3336: outcome B, successor S4352 {#s3336}

Sealed clause 1 rests on S3335 and on the same undefined objects, and adds:

- "Type $(3+1)$" cells in $(4,4,4,3)$ are empty: three deepest pieces violate S2400(1). A Type $(2+2)$ or $(2+1+1)$ cell cannot have that profile, so the list is garbled.
- "$(4,4,4,4)$ is collapsed to depth $2$": at $e_{\mathrm{sh}} = 0$ depth $4 = e_{\mathrm{sh}} + 4$ is exactly a Hadamard depth, and the example under S3335 applies.
- "$T_*(2) \ge 4$" allows values below the closure threshold $a_\# + 12$.
- "$e_{\max} = 4$": if this is a hypothesis, then S4352(4) is unconditional, with no $\mathrm{Ov}_5$ condition.
- "Solved by the cubic Dicke bound S2683": no such bound. A web of depth $2$ congruent to $\mathbf{1}_{\Lambda_5}$ is not a decomposition of $\mathbf{1}_{\Lambda_3}$; the threshold of S3621 keeps $k = 5$.
- "$\chi(\psi) \le \mathrm{poly}(L, n)$": see fault 6 under S3335. True form: S4352(3).

Sealed clause 2 applies S3335 twice, with a pruning hypothesis for the first step only. The second step acts on a web, not on a decomposition, and its 5-overlap involves the correction flats. S4354 states what a second step honestly gives. The two-level form at $e_{\mathrm{sh}} \in \{0, 2\}$ is S3932.

## S4353: pruned 2-3-4 slicing at $k = 7$ {#s4353}

Rests on S4342, S4343, through S4350, S4351.

**Statement.** Let $k = 7$, $n \ge 7$, $e_{\mathrm{sh}} \in \{0, 2\}$, $T_* = T^\flat(7, e_{\mathrm{sh}})$, that is $a_\# + 17$ at $e_{\mathrm{sh}} = 0$ and $a_\# + 24$ at $e_{\mathrm{sh}} = 2$. Let $\bar{T} := T_\#(e_{\mathrm{sh}} + 4)$, that is $a_\# + 24$ and $a_\# + 31$. In the setting of S4342, for every admissible shift and every integer $t \ge T_* + 2$, with $\mathcal{J}_t := \mathcal{J}(-1, t)$ of S4350:

1. $\binom{n}{7} \le \bigl(|L| + \binom{m}{3}\bigr) D_7(t) + h_{\mathcal{J}_t}(7) + h_{\mathcal{O}}(7)$, and $\mathcal{J}_t$ is a union of 4-atoms, with $h_{\mathcal{J}_t}(7) \le J'\,D_7(T_*) + J''\,D_7(\bar{T})$ as in S4350(2).
2. If $h_{\mathcal{J}_t}(7) + h_{\mathcal{O}}(7) \le (1 - \delta)\binom{n}{7}$ with $\delta > 0$, a decomposition with $M$ pieces has $M^3 D_7(t) \ge \delta\binom{n}{7}$.
3. If $\mathcal{O} = \emptyset$, then $M^4 D_7(\bar{T}) \ge \binom{n}{7}$.

**Proof.** Arithmetic: $\lceil\frac{7}{2} \cdot 5\rceil = 18$, $\lceil\frac{7}{2} \cdot 7\rceil = 25$, $\lceil\frac{7}{2} \cdot 9\rceil = 32$. So $T_\#(2) = a_\# + 17$, $T_\#(4) = a_\# + 24$, $T_\#(6) = a_\# + 31$. Clause 1 is S4350 at $t_2 = -1$, $t_3 = t$, with $|\mathcal{S}_t| \le \binom{m}{3}$, $D_7(T_*) \le D_7(t)$, and S4350(3). Clause 2: $|L| + \binom{m}{3} \le |L|^3 + m^3 \le (|L| + m)^3 \le M^3$. Clause 3 is S4351(1). $\square$

For $n \ge 10$, $a_\# = 7$ since $\binom{10}{7} = 120 > 64$. At $e_{\mathrm{sh}} = 2$: $T_* = 31$, $\bar{T} = 38$, and $t = 33$ is allowed; S3625 needs $d \ge 41$ there and keeps all of $\mathrm{Ov}_5$. Clause 2 then reads $M = \Omega_\delta(n^{7/3})$, above $n^2$. It does not prove S0622: its hypothesis is open, and S3569 realizes $\Omega(n^7)$ jump cells on $O(n^2 \log n)$ support flats, so no bound by the count of cells alone can give it.

## S4354: a web exact off $E$ restarts as a decomposition {#s4354}

Rests on S4342 for clause 2 only.

**Statement.** Let $n \ge k \ge 2$, let $G = \sum_{\alpha \in I} b_\alpha\tau_\alpha\mathbf{1}_{F_\alpha}$ be a finite sum with $b_\alpha \in \mathbb{Q}(i)^\times$, flats $F_\alpha$ and Clifford phases $\tau_\alpha$, and let $E_1 \subseteq \mathbb{F}_2^n$ with $G = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n \setminus E_1$. Put $v := \mathbf{1}_{\Lambda_k} - G$ and $E_0 := \{x : v(x) \ne 0\} \subseteq E_1$.

1. $\mathbf{1}_{\Lambda_k} = G + \sum_{x \in E_0} v(x)\mathbf{1}_{\{x\}}$ is a decomposition in the sense of S3920. At every cutoff $T' \ge k$ its high pieces are the $\alpha$ with $\dim F_\alpha > T'$, and its low union is $U' = E_0 \cup \bigcup_{\dim F_\alpha \le T'} F_\alpha$.
2. Let $e' \ge 0$, $T' \ge T^\flat(k, e')$, let $d'$ be an admissible shift of this decomposition at $(e', T')$, and let $\mathcal{E}_3', \mathcal{E}_4', \mathcal{O}'$ be the sets of S4342 for it. Then
$$\binom{n}{k} \le h_{E_1}(k) + \sum_{\alpha :\, \dim F_\alpha \le T'} D_k(\dim F_\alpha) + h_{\mathcal{E}_3'}(k) + h_{\mathcal{E}_4'}(k) + h_{\mathcal{O}'}(k).$$

**Proof.** 1. $v$ has values in $\mathbb{Q}(i)$, as $b_\alpha \in \mathbb{Q}(i)$ and phases lie in $\mu_4$. The identity holds pointwise. A singleton is a piece of dimension $0 \le T'$ with phase $1$ and coefficient $v(x) \ne 0$, so it is low. S3920 asks that pieces of $H_{\mathrm{deep}}$ be normalized, which S2342(1) arranges by moving a root of unity from the coefficient to the phase, without changing any term.

2. Lemma 0 for this decomposition gives $\binom{n}{k} \le h_{U' \cup \mathcal{E}_3' \cup \mathcal{E}_4' \cup \mathcal{O}'}(k)$. Now (H1), (H2) and $E_0 \subseteq E_1$ give the bound. $\square$

The number of singletons does not enter: $h_{E_1}(k)$ replaces $|L|\,D_k(T_*)$. So a first web may be followed by a second step at a lower cutoff, and $k$ stays what it was. Clause 2 also shows the price of the second step: $\mathcal{E}_3', \mathcal{E}_4', \mathcal{O}'$ are built from the pieces of the first web, correction flats included. Nothing about the first web bounds them.

**Test.** $G = \sum_{y \in \Lambda_k}\mathbf{1}_{\{y\}}$, $E_1 = \emptyset$, $T' \ge T^\flat(k, 0)$: no high piece, the sum over low $\alpha$ is $\binom{n}{k}D_k(0) = \binom{n}{k}$, and the bound is sharp. Second test: $G = 0$, $E_1 = \Lambda_k$. Then $E_0 = \Lambda_k$, and the bound reads $\binom{n}{k} \le h_{\Lambda_k}(k)$, an equality by (H3).

## S4355: ambient rank-one piece on chain cells at every $p$ {#s4355}

Rests on S4345. This is S3672 for the chains of S4345.

**Statement.** In the setting of S4345 with module $\mathcal{M}$ (there called $M$), let $p \ge 3$, $T = \{l_1, \dots, l_p\}$ a chain, $\xi$ realized, $d \in \mathbb{Q}(i)^p$, $D_p$ as in S4345(3), $a(\xi)$ as in S4345(4), and $g := D_p\tau_{l_p}\mathbf{1}_{A_{T,a(\xi)}}$. Then:

1. $\dim A_{T,a(\xi)} \ge \dim A_T - (p - 1)$;
2. $g(x) = \sum_{j=1}^p d_{l_j}\tau_{l_j}(x)$ for every $x \in \Omega_{T,\xi}$;
3. $g$ vanishes off $\Omega_{T,\xi} \cup U \cup \mathrm{Ov}_{p+1}(H_{\mathrm{deep}})$;
4. if $c_{l_j} - d_{l_j} \in \mathcal{M}$ for all $j$, then $D_p \in \mathcal{M}$.

**Proof.** 1 is in S4345(4). 2: $\Omega_{T,\xi} \subseteq A_{T,a(\xi)}$ by S4345(4), and the sum is $D_p\tau_{l_p}$ there by S4345(3). 3: off $A_{T,a(\xi)}$, $g = 0$; and $A_{T,a(\xi)} \setminus (U \cup \mathrm{Ov}_{p+1}(H_{\mathrm{deep}})) = \Omega_{T,\xi}$ by S4345(4). 4: by S4345(3), $D_p = \Lambda(d)$ for a linear form $\Lambda$ with coefficients in $\mu_4$, and $\Lambda(c) = C_p \in \mathcal{M}$ by S4345(2). So $D_p = \Lambda(c) - \Lambda(c - d) \in \mathcal{M}$, since $\mathcal{M}$ is an $R$-module. $\square$

**Test.** $p = 3$, $e_{\mathrm{sh}} = 0$, depths $(5,5,3)$, $r = 0$: $\xi_2 = 1$, $C_2 = 2\varpi^{-5} = -i\varpi^{-3}$, $\xi_3 = i$, $C_3 = \varpi^{-3} + (-i)(-i)\varpi^{-3} = 0$, and $D_3 = d_{l_3} - i(d_{l_1} + d_{l_2})$, the form $L_h$ of S3670 at $\zeta = 1$, $\eta = i$.

For an admissible shift the hypothesis of clause 4 holds, by S3920(b), as $T \subseteq H_{\mathrm{top}}$.

## S3337: outcome B, successor S4353, with S4354, S4355, S4345, S4346 {#s3337}

The sealed text inherits the faults of S3335. In detail:

- **Jump 1.** At $e_{\mathrm{sh}} = 2$ the listed Type $(4)$ cells in $(6,6,6,6)$ and $(5,5,5,5)$ sit exactly at the Hadamard depths $e_{\mathrm{sh}} + 4$, $e_{\mathrm{sh}} + 3$ of S4341(2). Elsewhere this is S4342, S4353 at $e_{\mathrm{sh}} = 2$.
- **Jump 2.** It applies S3336, a statement at $k = 5$, to a web for $k = 7$. "$k_{\mathrm{eff}} = 5$" and "$\Lambda_5^{\mathrm{eff}}$" have no meaning: a web of depth $4$ congruent to $\mathbf{1}_{\Lambda_7}$ is congruent to no $\mathbf{1}_{\Lambda_5}$, and the threshold of S3621 keeps $k = 7$. The honest second step is S4354 at $k = 7$.
- **S2683** is not a solver at depth $2$ (round 36, Z5).
- **Clause 2** is S4353 at $e_{\mathrm{sh}} = 0$, with the Hadamard exception at depths $3$, $4$.
- **Clause 3.** "Relaxing to $\mathrm{Ov}_7$" needs a level 5 and level 6 web. S3622 gives depth control only at $m \le 4$, and a pure 5-cell or 6-cell outside the chains and tiers has no bound in any card. So $\mathrm{Ov}_5 \setminus \mathrm{Ov}_7$ cannot leave the residual on the strength of these cells alone. What is true is local: chain cells carry one rank-one piece (S4345, S4355), and tiered cells collapse pair by pair (S4346(1)), with no single term claimed; for $m = 4$ S4346 shows four effective pieces of one depth.

`uses` of S3337 include S3331, S3332, deprecated by P03; this does not matter once S3337 is deprecated.

## S4356: the sign lock at gap one {#s4356}

Uses S2240, S2342, S2860 (bits only), S3688, S3928, all refereed. No card of P03.

**Statement.** In the setting of S2240 with phases normalized as in S2342(1), let $Q = \{l_1, l_2, l_3, l_4\} \subseteq H_{\mathrm{deep}}$ with $e_1 := e_{l_1} = e_{l_2} > e_3 := e_{l_3}$, $e_4 := e_{l_4} = e_3 - 1$. Let $x \in C_Q^{\mathrm{deep}} \setminus U_{\le T_*}$, put $\zeta := \tau_{l_2}(x)\overline{\tau_{l_1}(x)}$, $\eta := \tau_{l_3}(x)\overline{\tau_{l_1}(x)}$, $\theta := \tau_{l_4}(x)\overline{\tau_{l_3}(x)}$, and let $\eta^* \in \mu_4$ with $\varpi^{e_3}(c_{l_1} + \zeta c_{l_2}) \equiv -\eta^* \pmod{\varpi^3 R}$.

1. $\eta \in \{i\eta^*, -i\eta^*\}$.
2. If $e_4 \ge e_{\mathrm{sh}} + 2$, then $\eta = i\eta^*$ when $\theta \in \{\pm 1\}$, and $\eta = -i\eta^*$ when $\theta \in \{\pm i\}$.
3. For all $e_{\mathrm{sh}} \ge 0$, $T_* \ge k \ge 2$, $n \ge \max(k, T_* + 2)$ there are decompositions as in S3688 with:
   (a) depths $(e_4 + 2, e_4 + 2, e_4 + 1, e_4)$ for any given $e_4 \ge e_{\mathrm{sh}} + 1$, one cell, one value of $\zeta$, and both signs of $\eta$ on it;
   (b) depths $(e_{\mathrm{sh}} + 3, e_{\mathrm{sh}} + 3, e_{\mathrm{sh}} + 2, e_{\mathrm{sh}} + 1)$, one cell, one value of $\zeta$, one value of $\theta$, and both signs of $\eta$.

So the sign of $\eta$ is no function of the coefficients, and the floor in 2 is sharp.

**Proof.** S3928 applies: $e_3 > e_4$, and $e_1 \ge e_4 + 2 \ge e_{\mathrm{sh}} + 3$. So $v_\varpi(c_{l_1} + \zeta c_{l_2}) = -e_3$, $w := \varpi^{e_3}(c_{l_1} + \zeta c_{l_2}) \in R^\times$, and $\eta^*$ exists by S2342(1). Put $\tilde{c} := c_{l_3} + \overline{\eta}(c_{l_1} + \zeta c_{l_2})$. By S2240(1), at $x$,
$$\tilde{c}\,\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x) \in \varpi^{-e_{\mathrm{sh}}}R. \tag{1}$$
Since $v_\varpi(c_{l_4}) = -e_4 < -e_{\mathrm{sh}}$, $v_\varpi(\tilde{c}) = -e_4 = 1 - e_3$. Also $\varpi^{e_3}\tilde{c} = 1 + \varpi^3 r_{l_3} + \overline{\eta}w \equiv 1 - \overline{\eta}\eta^* \pmod{\varpi^3}$ has valuation $1$. Since $v_\varpi(1 - \omega)$ is $\infty, 2, 1$ for $\omega = 1, -1, \pm i$, we get $\overline{\eta}\eta^* = \pm i$, which is 1.

2. Write $\eta = si\eta^*$, $s = \pm 1$, and $\overline{\eta^*}w = -1 + \varpi^3 t$, $t \in R$. Then $\overline{\eta} = -si\overline{\eta^*}$, so $\overline{\eta}w = si - si\varpi^3 t$ and
$$\varpi^{e_3}\tilde{c} = (1 + si) + \varpi^3(r_{l_3} - sit).$$
Since $1 + i = \varpi$, $1 - i = -i\varpi$, dividing by $\varpi$ gives $\varpi^{e_4}\tilde{c} \equiv 1$ if $s = 1$ and $\equiv -i$ if $s = -1$, modulo $\varpi^2$. Multiply (1) by $\varpi^{e_4}\overline{\tau_{l_3}(x)}$. As $e_4 \ge e_{\mathrm{sh}} + 2$,
$$\varpi^{e_4}\tilde{c} + (1 + \varpi^3 r_{l_4})\theta \in \varpi^{e_4 - e_{\mathrm{sh}}}R \subseteq \varpi^2 R.$$
So $\theta \equiv -1$ if $s = 1$ and $\theta \equiv i$ if $s = -1$, modulo $\varpi^2$. Modulo $\varpi^2$ one has $-1 \equiv 1$, $-i \equiv i$, $1 \not\equiv i$. Hence $\theta \in \{\pm 1\}$ if and only if $s = 1$.

3. All flats are $\mathbb{F}_2^n$ and $r = 0$; each deep sum $f$ below takes values in $\varpi^{-e_{\mathrm{sh}}}R$ and is constant on $\{x_1 = 0\}$, $\{x_1 = 1\}$, of dimension $n - 1 > T_*$, so S3688 gives a decomposition with $H_{\mathrm{deep}}$ these four pieces and $U_{\le T_*} = \Lambda_k$. Each block has points off $\Lambda_k$: $0$ and the unit vector at coordinate $1$, as $k \ge 2$. Both have $\zeta = i$, $w = 1$, $\eta^* = -1$.

(a) $c = \varpi^{-e_4}(\varpi^{-2}, \varpi^{-2}, \varpi^{-1}, 1)$, $\tau = (1,\ i,\ i(-1)^{x_1},\ -(-i)^{x_1})$. At $x_1 = 0$: $\varpi^{e_4}f = \varpi^{-2}(1 + i) + i\varpi^{-1} - 1 = \varpi^{-1}(1 + i) - 1 = 0$. At $x_1 = 1$: $\varpi^{e_4}f = \varpi^{-1} - i\varpi^{-1} + i = \varpi^{-1}(1 - i) + i = 0$. So $f = 0$, and $\eta = i(-1)^{x_1}$ takes both signs. Here $\theta = i$ at $x_1 = 0$, $\theta = -1$ at $x_1 = 1$, as clause 2 says.

(b) With $E := e_{\mathrm{sh}}$: $c = \varpi^{-E}(\varpi^{-3}, \varpi^{-3}, \varpi^{-2}, \varpi^{-1})$, $\tau = (1,\ i,\ i(-1)^{x_1},\ i(-1)^{x_1})$. Then $\theta = 1$ everywhere. At $x_1 = 0$: $\varpi^E f = \varpi^{-2}(1 + i) + i\varpi^{-1} = \varpi^{-1}(1 + i) = 1$. At $x_1 = 1$: $\varpi^E f = \varpi^{-2}(1 - i) - i\varpi^{-1} = -2i\varpi^{-1} = -\varpi$. So $f \in \varpi^{-E}R$, and $\eta = i(-1)^{x_1}$ takes both signs at one $\theta$. $\square$

**Tests of clause 2.** Depths $(6,6,4,3)$, $e_{\mathrm{sh}} = 0$, $r = 0$, $\zeta = 1$: $w = -i$, $\eta^* = i$, $i\eta^* = -1$. Phases $(1, 1, -1, 1)$: the sum is $\varpi^{-3}(\tau_{l_4} - 1) = 0$, $\theta = -1$ is even and $\eta = -1 = i\eta^*$. Phases $(1, 1, 1, i)$: the sum is $\varpi^{-3}(\tau_{l_4} - i) = 0$, $\theta = i$ is odd and $\eta = 1 = -i\eta^*$. Agreement with S3674: example (a) has $\zeta_{34}(\zeta, -i\eta^*) = i = -i \cdot (-1) = -i\,\zeta_{34}(\zeta, +i\eta^*)$.

## S3345: outcome B, successor S4356, with S3694, S3685 {#s3345}

**Reading.** $u_l$ are the phases $\tau_l$ of the ledger; the sealed $\tau_{l_j}$ are the units $\varpi^{e_j}c_{l_j}$, normalized as in S2342(1); $\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*}$; $S_{\mathrm{sh}}(x) := -t_{\mathrm{deep}}(x)$ of S2240(1). The bits of the opening sentence are those of S2860, since S3340-S3344 are withdrawn; that sentence is S2342(1).

**Clause 1 holds.** At $x \in \Omega_T^\circ$, S2240(1) gives $\sum_j c_{l_j}u_{l_j}(x) \in \varpi^{-e_{\mathrm{sh}}}R$. Multiply by $\varpi^{e_1}\overline{u_{l_1}(x)}$ to get the lock modulo $\varpi^{e_1 - e_{\mathrm{sh}}}$. This is S3694 scaled by $\varpi^{e_1}$. One slip: "$\varpi^{e_1}u_{l_1}(x)^{-1} \in R^\times$" is false, as $e_1 \ge 1$; the step does not need it.

**Clause 2, first bullet.** Here $\delta_{34} = 1$, so $e_3 = e_4 + 1 \ge e_{\mathrm{sh}} + 2$ and $e_1 - e_{\mathrm{sh}} \ge \delta_{13} + 2$. So the displayed congruence is a reduction of the lock. Divided by $\varpi^{\delta_{13}}$, it fixes $\zeta_3$ modulo $\varpi^2$ only, that is, its parity. Two readings:

- "Sign" means the class in $(R/\varpi^2 R)^\times$. Then the clause holds, and S4356(1) says more.
- "Sign" means the element of $\mu_4$, as the word and the sentence on $\zeta_3 \mapsto -\zeta_3$ suggest. Then it is false: S4356(3a) has one cell, one $\zeta_2$, one coefficient tuple, $\zeta_4 \equiv 1 \pmod\varpi$, and both signs.

The readings differ in truth value, so the card is at fault. The shift $2\varpi^{\delta_{13}}\zeta_3\tau_{l_3}$ is computed modulo $\varpi^{\delta_{13}+3}$, not modulo the sealed $\varpi^{\delta_{13}+2}$. That finer congruence needs $e_3 \ge e_{\mathrm{sh}} + 3$, and then the sign is a function of $\zeta_4$ modulo $\varpi^2$: S4356(2). The floor is sharp: S4356(3b).

**Clause 2, second bullet.** $\gamma_{12}$ has no definition: the equation of S3340 has no solution at $\ell_{12} = 0$ (`attacks/round35-repair/succ-05a-note.md`, section 2). And the displayed congruence carries no information: on the branch, $1 + \zeta_2 \equiv \varpi^2$ and $\varpi\zeta_3(1 + \zeta_4\overline{\zeta_3}) = \varpi^2\zeta_3(-i)^{\beta_{34}} \equiv \varpi^2$ modulo $\varpi^3$, so the left side is $2\varpi^2 \equiv 0$ at every value of $\ell_{13}$. Read $\gamma_{12} := 1 \oplus \rho_{12}$, as S3685 proposes. Then the bullet holds at $e_3 \ge e_{\mathrm{sh}} + 3$, where it is S3685, but not below. Example, with $E := e_{\mathrm{sh}}$: $c = \varpi^{-E}(\varpi^{-3}, \varpi^{-3}, \varpi^{-2}, \varpi^{-2})$, $\tau = (1, 1, i^{x_1}, i^{x_1 + 1})$, all flats $\mathbb{F}_2^n$. Then $\varpi^E f = 2\varpi^{-3} + \varpi^{-2}i^{x_1}(1 + i) = \varpi^{-1}(i^{x_1} - i)$, which is $-i$ at $x_1 = 0$ and $0$ at $x_1 = 1$. S3688 realizes it. On it $\ell_{12} = \beta_{12} = 0$, $\ell_{34} = 1$, $\beta_{34} = 0$, $\rho_{12} = 0$, while $\ell_{13} = x_1$ takes both values.

So nothing is left of S3345 that a live card does not hold, except the sign lock, which is S4356. `superseded_by`: S4356. S3346, S3347 do not use this card; S3348, S3359 are refuted.
