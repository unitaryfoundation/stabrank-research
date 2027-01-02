# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s48400

## Referee Report: S48400

### Overview

The proposed theorem card S48400 asserts that for every integer $n \ge 1$ and every unit vector $f \in (\mathbb C^2)^{\otimes n}$ of stabilizer rank $\chi(f) \le 3$ (as defined in S0001), the second stabilizer Renyi moment of S41400 satisfies
$$\Psi_2(f) \ge \frac{1}{180} > 3^{-5}.$$
Since $3^5 = 243 > 180$, the strict numerical comparison $\frac{1}{180} > 3^{-5}$ holds. Below is a step-by-step verification of the proof against the exact statements of the cited cards S0001, S3780, S41400, and S44140, including all degenerate and boundary cases.

### Verification of Setup and Reduction to Three Unit Stabilizer States

By S0001, $\chi(f) \le 3$ for a unit vector $f \in (\mathbb C^2)^{\otimes n}$ ($n \ge 1$) means $f = \sum_{i=1}^r c_i \phi_i$ for some $1 \le r \le 3$, complex scalars $c_i \in \mathbb C$, and $n$-qubit stabilizer states $\phi_i$. Absorbing any nonzero scalar factors into the coefficients $c_i$ so that each state has unit norm, and padding the list to length three by repeating the first state with zero coefficients whenever $r < 3$ (or replacing any zero term if present), $f$ lies in $\operatorname{span}(s_1, s_2, s_3)$ for three unit stabilizer states $s_1, s_2, s_3 \in (\mathbb C^2)^{\otimes n}$.

In S41400, for $q = 2$ and any unit vector $f \in (\mathbb C^2)^{\otimes n}$, the second stabilizer Renyi moment is
$$\Psi_2(f) = \frac{1}{2^n} \sum_{P \in \overline{\mathcal P}_n} |\langle f | P | f \rangle|^4,$$
where $\overline{\mathcal P}_n = \{i^{a \cdot b} X^a Z^b : a, b \in \mathbb F_2^n\}$ is the set of $4^n$ Hermitian Pauli strings. This matches the functional in the proof.

### Verification of the Preliminary Projection Estimates

#### Equation (1): Code-projection floor from S41400(3)

Let $C \subseteq (\mathbb C^2)^{\otimes n}$ be a stabilizer code of dimension $D \ge 1$ with stabilizer group $H$ of rank $k = n - \log_2 D$, orthogonal projector $P_C$, and projection weight $p_C = \|P_C f\|^2$. By S41400(3) at $q = 2$,
$$\Psi_2(f) \ge \sum_{\alpha \in \mathbb F_2^k} \|P_{\mathcal C_\alpha} f\|^{8} \, \Psi_2\!\left(\frac{P_{\mathcal C_\alpha} f}{\|P_{\mathcal C_\alpha} f\|}\right),$$
since $4q = 8$ at $q = 2$, with the convention $0^8 \cdot \Psi_2(\cdot) = 0$. One of the syndrome coset codes $\mathcal C_\alpha$ is $C$ itself (the trivial syndrome $\alpha = 0$), and every summand is non-negative. Retaining only the summand for $C$ yields $\Psi_2(f) \ge 0 = \frac{2 p_C^4}{D+1}$ when $p_C = 0$, while for $p_C > 0$ the normalized vector $g = P_C f / \|P_C f\|$ is a unit vector in the $D$-dimensional stabilizer code $C$. Applying the second inequality of S41400(3) at $q = 2$ to $g$ gives
$$\Psi_2(g) \ge \frac{1}{D}\left(1 + \frac{D - 1}{(D + 1)^{2 - 1}}\right) = \frac{1}{D} \cdot \frac{2D}{D + 1} = \frac{2}{D + 1}.$$
Since $\|P_C f\|^8 = (\|P_C f\|^2)^4 = p_C^4$, multiplying by $p_C^4$ establishes
$$\Psi_2(f) \ge \frac{2 p_C^4}{D + 1},$$
which is (1) for all $p_C \in [0, 1]$ and all $D \ge 1$.

#### Equation (2): Code-line overlap dichotomy from S3780

Let $C$ be a stabilizer code of dimension $D$ with signed Pauli stabilizer group $H$ ($|H| = 2^n / D$), and let $s$ be a unit stabilizer state, so that $\mathbb C s$ is a $1$-dimensional stabilizer code with signed Pauli stabilizer group $K$ ($|K| = 2^n$) and projector $|s\rangle\langle s| = 2^{-n} \sum_{k \in K} k$. Since any stabilizer code is a linear subspace, a stabilizer code contains $C$ and $s$ if and only if it contains $C + \mathbb C s$. By S3780 applied to $\mathcal C_1 = C$ and $\mathcal C_2 = \mathbb C s$:
- The smallest stabilizer code $C'$ containing $C + \mathbb C s$ has signed stabilizer group $H \cap K$ and dimension $\dim C' = 2^n / |H \cap K|$.
- Let $G_H, G_K \le \mathbb F_2^{2n}$ be the unsigned Pauli label images of $H$ and $K$. The sign-ratio homomorphism $\delta : G_H \cap G_K \to \{\pm 1\}$ is trivial if and only if $P_C |s\rangle\langle s| \ne 0$, which is equivalent to $r := \|P_C s\| > 0$.

If $r = 0$, the first alternative of (2) holds (this covers in particular the case where $H$ and $K$ assign opposite signs to a shared Pauli label). If $r > 0$, then $\delta$ is trivial, so $H$ and $K$ have identical signs on every shared label in $G_H \cap G_K$. Using $P_C = |H|^{-1} \sum_{h \in H} h$:
- If the label of $h \in H$ lies in $G_H \cap G_K$, sign agreement gives $h \in H \cap K$, whence $\langle s, h s \rangle = 1$.
- If the label of $h \in H$ does not lie in $G_K$, then $\langle s, h s \rangle = \operatorname{Tr}(|s\rangle\langle s| h) = 2^{-n} \sum_{k \in K} \operatorname{Tr}(k h) = 0$, because $k$ and $h$ have distinct Pauli labels and therefore $k h$ is a signed non-identity Pauli operator of trace zero.

Averaging over $h \in H$ gives
$$r^2 = \langle s, P_C s \rangle = \frac{|H \cap K|}{|H|} = \frac{2^n / \dim C'}{2^n / D} = \frac{D}{\dim C'},$$
verifying (2) in full.

#### Equation (3): Elementary subspace frame estimate

Suppose $C_1, \dots, C_m$ are subspaces with $\|P_{C_i} P_{C_j}\|_{\mathrm{op}} \le u$ for all $i \ne j$, and let $f = \sum_{i=1}^m v_i$ ($v_i \in C_i$) be a unit vector. Notice that no linear independence of $C_1, \dots, C_m$ or nonvanishing of $v_i$ is needed. For every $1 \le i < j \le m$, since $v_i = P_{C_i} v_i$ and $v_j = P_{C_j} v_j$,
$$|\langle v_i, v_j \rangle| = |\langle v_i, P_{C_i} P_{C_j} v_j \rangle| \le \|v_i\| \, \|P_{C_i} P_{C_j}\|_{\mathrm{op}} \, \|v_j\| \le u \|v_i\| \|v_j\| \le \frac{u}{2}(\|v_i\|^2 + \|v_j\|^2),$$
so $2 \operatorname{Re}\langle v_i, v_j \rangle \ge -u(\|v_i\|^2 + \|v_j\|^2)$. Expanding $1 = \|f\|^2$ gives
$$1 = \sum_{i=1}^m \|v_i\|^2 + \sum_{1 \le i < j \le m} 2 \operatorname{Re}\langle v_i, v_j \rangle \ge \big(1 - (m - 1)u\big) \sum_{i=1}^m \|v_i\|^2.$$
Next, $1 = \langle f, \sum_{i=1}^m v_i \rangle = \sum_{i=1}^m \langle P_{C_i} f, v_i \rangle$, and Cauchy-Schwarz yields
$$1 \le \left(\sum_{i=1}^m \|P_{C_i} f\| \, \|v_i\|\right)^2 \le \left(\sum_{i=1}^m p_{C_i}\right)\left(\sum_{i=1}^m \|v_i\|^2\right).$$
If $1 - (m - 1)u \le 0$, then $\sum_{i=1}^m p_{C_i} \ge 0 \ge 1 - (m - 1)u$ holds trivially. If $1 - (m - 1)u > 0$, multiplying the Cauchy-Schwarz inequality by $1 - (m - 1)u$ gives
$$1 - (m - 1)u \le \left(\sum_{i=1}^m p_{C_i}\right) \big(1 - (m - 1)u\big) \sum_{i=1}^m \|v_i\|^2 \le \sum_{i=1}^m p_{C_i},$$
confirming (3).

### Verification of the Case Analysis

Let $K_1, K_2, K_3$ be the signed Pauli stabilizer groups of $s_1, s_2, s_3$. Applying S3780 first to $\mathbb C s_1$ and $\mathbb C s_2$ (yielding the smallest common code $C_{12}$ with stabilizer group $K_1 \cap K_2$) and then to $C_{12}$ and $\mathbb C s_3$ shows that the smallest stabilizer code $C_{123}$ containing $s_1, s_2, s_3$ has signed stabilizer group $K_1 \cap K_2 \cap K_3$ and dimension $2^n / |K_1 \cap K_2 \cap K_3| = 2^N$ for an integer $N \in \{0, 1, \dots, n\}$ (as $K_1 \cap K_2 \cap K_3$ is a subgroup of $K_1 \cong \mathbb F_2^n$). Note that defining $2^N$ via the intersection of the signed groups $K_i$ properly accounts for any opposite signs on shared Pauli labels.

#### Case $N \le 8$ (which includes all $1 \le n \le 8$ and all colinear or low-dimensional configurations)

Since $f \in \operatorname{span}(s_1, s_2, s_3) \subseteq C_{123}$, we have $p_{C_{123}} = \|P_{C_{123}} f\|^2 = \|f\|^2 = 1$. By (1) with $D = 2^N \le 256$,
$$\Psi_2(f) \ge \frac{2 \cdot 1^4}{2^N + 1} \ge \frac{2}{257}.$$
Since $2 \times 180 = 360 > 257$, we have $\frac{2}{257} > \frac{1}{180}$.

#### Case $N \ge 9$, Subcase 1: Small pair overlaps ($|\langle s_i, s_j \rangle|^2 \le 1/32$ for all $1 \le i < j \le 3$)

Set $u = 5/28$. Then $u^2 = 25/784 > 1/32$ because $25 \times 32 = 800 > 784$. Notice that if any two of $s_1, s_2, s_3$ are proportional (for example, from padding when $\chi(f) < 3$), their squared overlap is $1 > 1/32$, so that configuration never enters Subcase 1.

For the three lines $L_i = \mathbb C s_i$, the orthogonal projectors are $P_{L_i} = |s_i\rangle\langle s_i|$, and for $i \ne j$ the rank-one product $P_{L_i} P_{L_j} = \langle s_i, s_j \rangle |s_i\rangle\langle s_j|$ has operator norm
$$\|P_{L_i} P_{L_j}\|_{\mathrm{op}} = |\langle s_i, s_j \rangle| \le \frac{1}{\sqrt{32}} < u = \frac{5}{28}.$$
Since $f \in L_1 + L_2 + L_3$, (3) with $m = 3$ yields
$$\sum_{i=1}^3 |\langle s_i, f \rangle|^2 \ge 1 - 2u = 1 - \frac{10}{28} = \frac{9}{14}.$$
Moreover,
$$S = \sum_{i,j=1}^3 |\langle s_i, s_j \rangle|^2 \le 3 + 6 \cdot \frac{1}{32} = \frac{51}{16}.$$
Applying S44140(1) with $k = 3$ gives
$$\Psi_2(f) \ge \frac{(\sum_{i=1}^3 |\langle s_i, f \rangle|^2)^4}{3 S^2} \ge \frac{(9/14)^4}{3 (51/16)^2} = \frac{6561 / 38416}{3 \cdot 2601 / 256} = \frac{3^8 \cdot 2^8}{2^4 \cdot 7^4 \cdot 3^3 \cdot 17^2} = \frac{3^5 \cdot 2^4}{7^4 \cdot 17^2} = \frac{3888}{693889}.$$
Since $3888 \times 180 = 699840 > 693889$, we have $\frac{3888}{693889} > \frac{1}{180}$.

#### Case $N \ge 9$, Subcase 2: A larger pair overlap ($|\langle s_i, s_j \rangle|^2 > 1/32$ for some $i \ne j$)

Relabeling $s_1, s_2, s_3$ so that $|\langle s_1, s_2 \rangle|^2 > 1/32$ preserves both $\operatorname{span}(s_1, s_2, s_3)$ and $K_1 \cap K_2 \cap K_3$. Apply (2) to the $1$-dimensional stabilizer code $\mathbb C s_1$ (dimension $1$) and the unit stabilizer state $s_2$. Since $r = |\langle s_1, s_2 \rangle| > 0$, their smallest common stabilizer code $C$ (with signed stabilizer group $K_1 \cap K_2$) has dimension $D = 1 / |\langle s_1, s_2 \rangle|^2 < 32$. Because $D = 2^n / |K_1 \cap K_2|$ is a power of two, $D \in \{1, 2, 4, 8, 16\}$, so $D \le 16$. (This includes the case $D = 1$ when $s_1$ and $s_2$ are proportional.)

By S3780, the smallest stabilizer code containing $C$ and $s_3$ has signed stabilizer group $(K_1 \cap K_2) \cap K_3 = K_1 \cap K_2 \cap K_3$, which is precisely $C_{123}$ of dimension $2^N \ge 2^9 = 512$. By (2) applied to $C$ and $s_3$, either $\|P_C s_3\| = 0$ (including when $K_1 \cap K_2$ and $K_3$ have opposite signs on a shared Pauli label) or $\|P_C s_3\|^2 = D / 2^N$; in both cases,
$$\|P_C s_3\|^2 \le \frac{D}{2^N} \le \frac{16}{512} = \frac{1}{32} < u^2.$$
For the two subspaces $C$ and $L_3 = \mathbb C s_3$, the projector product $P_C P_{L_3} = |P_C s_3\rangle\langle s_3|$ is rank at most one with operator norm $\|P_C s_3\|$, and its adjoint $P_{L_3} P_C = (P_C P_{L_3})^\dagger$ has the same operator norm:
$$\|P_C P_{L_3}\|_{\mathrm{op}} = \|P_{L_3} P_C\|_{\mathrm{op}} = \|P_C s_3\| \le \frac{1}{\sqrt{32}} < u = \frac{5}{28}.$$
Since $s_1, s_2 \in C$ and $s_3 \in L_3$, we have $f \in \operatorname{span}(s_1, s_2, s_3) \subseteq C + L_3$. Applying (3) with $m = 2$ gives
$$p_C + |\langle s_3, f \rangle|^2 \ge 1 - u = \frac{23}{28}.$$
- If $p_C \ge 1/2$, then (1) applied to $C$ (using $D \le 16$) gives
  $$\Psi_2(f) \ge \frac{2 (1/2)^4}{D + 1} \ge \frac{2 / 16}{17} = \frac{1}{136} > \frac{1}{180}.$$
- Otherwise $p_C < 1/2 = 14/28$, so $|\langle s_3, f \rangle|^2 > \frac{23}{28} - \frac{14}{28} = \frac{9}{28}$. Applying (1) to the $1$-dimensional stabilizer code $L_3 = \mathbb C s_3$ ($D_{L_3} = 1$) gives
  $$\Psi_2(f) \ge \frac{2 |\langle s_3, f \rangle|^8}{1 + 1} = \big(|\langle s_3, f \rangle|^2\big)^4 > \left(\frac{9}{28}\right)^4 = \frac{6561}{614656}.$$
  Since $6561 \times 180 = 1180980 > 614656$, we have $\left(\frac{9}{28}\right)^4 > \frac{1}{180}$.

All cases are exhausted, every citation matches its card statement without gap or unproved assumption, all degenerate cases are covered, and every rational inequality is exact.

### Verdict

Correct
