# Round 35, wave 2, agent W2-I: proofs not in routes 42, 43

Date 2026-10-30. Cards in `attacks/round35-repair/cards-W2-I/`. Sections 2 and 3 repair route 42, sections 4 and 5 repair route 43. Referee files: `referee-R16.md`, `referee-R17.md`. Everything here is a repair of an existing argument, nothing here is new mathematics beyond that.

## 1. The tripartite bound for S3952 {#sec-1}

This is the proof sketched in `referee-R16.md` (S3121 notes), with the steps written out. Route 42's "merge classes by a projection" is not a proof: a projection kills triples.

Setting: nonzero $u_1, \dots, u_p \in G := \mathbb{F}_2^c$. Put $a_v := |\{i : u_i = v\}|$ for $v \in G \setminus \{0\}$, so $\sum_v a_v = p$. A line is an unordered triple $\{u, v, w\}$ of nonzero vectors with $u + v + w = 0$; its three vectors are distinct. Let $\Theta(a) := \sum_{\text{lines}} a_u a_v a_w$. By S3951, $\iota(e_{i_1} + e_{i_2} + e_{i_3}) \in A$ iff $u_{i_1} + u_{i_2} + u_{i_3} = 0$, so $|A \cap Y_3| = \Theta(a)$. Put $\beta(p) := \max_{a + b + c = p} abc$ over non-negative integers.

**Claim.** $\Theta(a) \le \beta(p)$.

Two facts on $\beta$. By residues mod 3, $\beta(p)$ equals $p^3/27$, $p^3/27 - p/9 + 2/27$, $p^3/27 - p/9 - 2/27$ for $p \equiv 0, 1, 2$, so
$$\beta(p) \ge \frac{p^3}{27} - \frac{p}{9} - \frac{2}{27}. \tag{1.1}$$
And $\beta(p) \le (p/3)^3$ by AM-GM.

*Step 1, compression.* $\Theta$ is multilinear, and the coefficient of $a_u a_v$ ($u \ne v$) is $a_{u+v}$. Among the maximisers of $\Theta$ over non-negative integer vectors of sum $p$ take one, $a$, of smallest support $V$. If $u \ne v$ lie in $V$ and $a_{u+v} = 0$, then $t \mapsto \Theta(a + t(e_v - e_u))$ is affine on $-a_v \le t \le a_u$, so one end point is a maximiser of smaller support, a contradiction. Hence $V \cup \{0\}$ is a subspace, of dimension $m$ say. If $m \le 1$ then $\Theta(a) = 0$; if $m = 2$ then $\Theta(a)$ is a product $abc$ with $a + b + c = p$. So let $m \ge 3$. All $2^m - 1 \ge 7$ classes are non-empty and $p \ge 7$. Let $\alpha := \max_v a_v$.

*Step 2, the case $\alpha \le p/3 - 1$.* Let $\mu(v) := a_v/p$, and let $\hat\mu(\chi) \in [-1, 1]$ be its Fourier transform on $G$. For $t \le 1$, $(t - 1)(t + \frac13)^2 \le 0$, that is $t^3 \le \frac13 t^2 + \frac59 t + \frac19$. Average over characters. The mean of $\hat\mu$ is $\mu(0) = 0$, the mean of $\hat\mu^2$ is $\sum_v \mu(v)^2 \le \alpha/p$, the mean of $\hat\mu^3$ is $6\Theta(a)/p^3$ (each line has 6 orderings, and a zero-sum triple of nonzero vectors has distinct entries). So
$$\Theta(a) \le \frac{p^3}{54} + \frac{\alpha p^2}{18} \le \frac{p^3}{27} - \frac{p^2}{18} \le \beta(p),$$
the last step by (1.1), since $3p^2 - 6p - 4 \ge 0$ for $p \ge 3$.

*Step 3, the case $\alpha > p/3 - 1$.* Let $\partial_v := \sum a_w a_{w'}$ over the pairs $\{w, w'\}$ with $w + w' = v$. By multilinearity, for $u \ne v$ with $a_u \ge 1$,
$$\Theta(a + e_v - e_u) = \Theta(a) + \partial_v - \partial_u - a_{u+v},$$
so maximality gives $\partial_v \le \partial_u + a_{u+v}$. Fix $u \in V$, multiply by $a_v$, sum over $v \ne u$, and add $a_u \partial_u$. Since $\sum_v a_v \partial_v = 3\Theta(a)$ and $\sum_{v \ne u} a_v a_{u+v} = 2\partial_u$,
$$3\Theta(a) \le (p + 2)\, \partial_u. \tag{1.2}$$
Take $a_u = \alpha$ and put $q := p - \alpha$. The $N := 2^{m-1} - 1 \ge 3$ pairs $\{w, u + w\}$ partition $V \setminus \{u\}$, with pair sums $s_j \ge 2$, $\sum_j s_j = q$. So $\partial_u \le \sum_j s_j^2/4$. By convexity this is at most $g(N) := (q - 2N + 2)^2/4 + N - 1$, and $g(N + 1) - g(N) = -(q - 2N) < 0$ when $q \ge 2N + 2$, so $\partial_u \le g(3) = (q - 4)^2/4 + 2$. Now $6 \le q < 2p/3 + 1$, hence $0 \le q - 4 < 2p/3 - 3$, and (1.2) gives
$$\Theta(a) < \frac{(p + 2)\big((2p/3 - 3)^2 + 8\big)}{12} = \frac{p^3}{27} - \frac{7p^2}{27} + \frac{3p}{4} + \frac{17}{6}.$$
By (1.1) this is at most $\beta(p)$ once $28p^2 \ge 93p + 314$, which holds for $p \ge 7$. $\blacksquare$

Finally $(p/3)^3 < \binom{p}{3}$ iff $7p^2 - 27p + 18 > 0$ iff $p > 3$, the roots being $6/7$ and $3$. At $p = 3$ both are 1, which is why the sealed strict inequality of S3121 fails there.

## 2. The sunflower ceiling for S3954 {#sec-2}

Notation of S3953: $T \subseteq H$, $m = |T|$, $\mathcal{X} \subseteq (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ a $p$-sunflower ($p \ge 3$), $g = \sum_{l \in T} c_l \tau_l$ on $F_p$, $P = \mathbf{1}_{g \ne 0}$, $r = \deg P \le 3(m - 1)$. Let $d \ge T_*$ with $\dim(A_{T'} \cap F_p) \le d$ for every $T' \supsetneq T$ in $H$ such that $A_{T'} \cap F_p \not\subseteq \Lambda_k \cup U_{\le T_*}$.

Every $y \in \mathrm{supp}\, P \setminus (\Lambda_k \cup U_{\le T_*})$ lies in $A_{l'}$ for some $l' \in H \setminus T$, by S2621(1): $y \in A_T$ and $g(y) \ne 0 = \mathbf{1}_{\Lambda_k}(y)$ exclude $y \in C_T^H \setminus U_{\le T_*}$. Then $T' := T \cup \{l'\}$ qualifies, and $y \in A_{T'} \cap F_p$. Since $|F_p \cap A_l| \le 2^{T_*} \le 2^d$ for $l \in L$, for any subset $G \subseteq F_p$:
$$|\mathrm{supp}\, P \cap G| \le |G \cap \Lambda_k| + (|L| + |H \setminus T|)\, 2^d \le |G \cap \Lambda_k| + M\, 2^d. \tag{2.1}$$

*Case $p - 1 \ge r + 2$.* Take $G = F_p^{\{i_1, i_2\}}$ from S3953(2). Then $G \cap \Lambda_k = \emptyset$ and $2^{p - 3 - \psi_*(m)} \le M 2^d$, so $p - 1 \le d + \psi_*(m) + \lceil \log_2 M \rceil + 2$.

*Case $p - 1 \le r + 1$.* Then $p \le 3m - 1 \le 3M$. Suppose $p - 1 \ge d + \psi_*(m) + \lceil \log_2 M \rceil + 3$. By S3953(1) and (2.1) with $G = F_p$, $8M\,2^d \le 2^{p - 1 - \psi_*(m)} \le p + M\,2^d$, so $7M\,2^d \le p \le 3M$, which is false. $\blacksquare$

The hypothesis $d \ge T_*$ cannot be dropped: `referee-R16.md` (S3122) gives the example, with vacuous hypothesis at $d = 0$.

## 3. The two-translation covering for S3956 {#sec-3}

Route 42 Theorem 4.1 cites S2842(2) with index set $L \cup (H \setminus T)$ on both branches. On the deep branch $\Omega = A_T \setminus (U_{\le T_*} \cup \bigcup_{l \in H_{\mathrm{deep}} \setminus T} A_l)$, so the family of punctures in S2842 is $\mathcal{E} = L \cup (H_{\mathrm{deep}} \setminus T)$, as S2844 has it. A piece of $H \setminus H_{\mathrm{deep}}$ may contain $F$ (Ex A of R16). With $\mathcal{E}$ the route's proof runs unchanged: for $x \in E$ outside the core of $(x_1, x_2)$, $y = u_{12} + x$ lies in $F \subseteq A_T$ and has weight at least $k + 2$ (S2840(3)), so either $y \in (\Omega \cap F) \setminus \Lambda_k$ or $y \in A_{l'} \cap F$ for some $l' \in \mathcal{E}$; and S2842(2) with $\mathcal{I} = \mathcal{E}$ gives codimension at least 2. If $\Omega \setminus \Lambda_k = \emptyset$ the first alternative is void, and $h$ is subadditive with $h_G(k) \le D_k(\dim G)$ for a flat $G$. $\blacksquare$

## 4. The swap cap for S3966 {#sec-4}

Put $\ell := \lceil \log_2 M \rceil$, and for $1 \le m \le \mu_0 + 1$
$$\bar{d}(m) := d^{\mathrm{rel}}_{\mathrm{cut}}(m) + 3(m - 1) = T_* + \frac{3}{2}(\mu_0 - m)(\mu_0 + m - 1) + 3(m - 1) + (\mu_0 - m + 1)(\ell + 1).$$
From $(\mu_0 - m)(\mu_0 + m - 1) - (\mu_0 - m - 1)(\mu_0 + m) = 2m$ one gets
$$\bar{d}(\mu_0 + 1) = T_*, \qquad \bar{d}(m) = \bar{d}(m + 1) + 3(m - 1) + \ell + 1 \quad (1 \le m \le \mu_0). \tag{4.1}$$
The sealed $d^{\mathrm{rel}}_{\mathrm{cut}}$ satisfies neither: $d^{\mathrm{rel}}_{\mathrm{cut}}(\mu_0 + 1) = T_* - 3\mu_0$, which is the fault R17 found.

Proof of the cap. Let $m = |T| \le \mu_0$, $B \in \{F_*(T), A_T^{(k)}\}$, $x_0 \in \Omega_T^{(k)}$, $E_0 = E^{(0)}_{\mathrm{hull}}(B, x_0)$, $d_0 = \dim E_0$. Since $g_T^H(x_0) = 1$, the polynomial $P_T^{\ne 0}|_{E_0}$ is nonzero of degree at most $3(m - 1)$ (S2620(1)), so its support has at least $2^{d_0 - 3(m-1)}$ points (S2620(3)). By S3965, $x_0$ is the only point of $E_0$ in $\Lambda_k$. Every other support point $y$ is off the layer, so by S2621(1) it lies in $U_{\le T_*}$ or in $A_{l'}$ with $l' \in H \setminus T$; in the second case, if $y \notin U_{\le T_*}$, then $T' = T \cup \{l'\}$ meets $(E_0 \setminus \{x_0\}) \setminus U_{\le T_*}$, so $\dim(E_0 \cap A_{T'}) \le \bar{d}(m + 1)$. As $\bar{d}(m + 1) \ge T_*$ and $|L| + |H \setminus T| \le M - 1$,
$$2^{d_0 - 3(m-1)} \le 1 + |L|\, 2^{T_*} + |H \setminus T|\, 2^{\bar{d}(m+1)} \le M\, 2^{\bar{d}(m+1)},$$
so $d_0 \le \bar{d}(m + 1) + 3(m - 1) + \ell = \bar{d}(m) - 1$ by (4.1). Then S3965 gives $d_{\mathrm{pair}}(B) \le d_0 + k - r_1(B)$ and $s_{\max}(B) \le d_0 + 1 + k - r_1(B)$. $\blacksquare$

## 5. The hull cutoff for S3968 {#sec-5}

Put $\bar{d}^{\mathrm{hull}}(m) := \bar{d}(m) + (\mu_0 - m + 1)(k + 1)$. It equals the sealed $d^{\mathrm{hull,rel}}_{\mathrm{cut}}(m) + 3(m - 1)$, and by (4.1)
$$\bar{d}^{\mathrm{hull}}(\mu_0 + 1) = T_*, \qquad \bar{d}^{\mathrm{hull}}(m) = \bar{d}^{\mathrm{hull}}(m + 1) + (k + 1) + 3(m - 1) + \ell + 1.$$
Let $m = |T| \le \mu_0$, $x_0 \in \Omega_T^{(k)}$, $d = d^{(k)}(A_T)$, $Q = P_T^{\ne 0}|_{A_T^{(k)}}$, nonzero of degree $r \le 3(m - 1)$. If $d \le k + r$, then $d \le k + 3(m - 1) \le \bar{d}^{\mathrm{hull}}(m)$. Otherwise S2824(2) gives a flat $F_{I_+} \subseteq A_T^{(k)} \setminus \Lambda_k$ of dimension $d - k - 1$ on which $g_T^H \ne 0$ at no fewer than $2^{d - k - 1 - 3(m-1)}$ points. As in section 4, each such point lies in $U_{\le T_*}$ or in $A_{T \cup \{l'\}} \cap A_T^{(k)}$ of dimension at most $\bar{d}^{\mathrm{hull}}(m + 1)$, so $d - k - 1 - 3(m - 1) \le \bar{d}^{\mathrm{hull}}(m + 1) + \ell$, which is $d \le \bar{d}^{\mathrm{hull}}(m) - 1$. Finally $|A_T \cap \Lambda_k| \le D_k(d)$ by S2820(3). $\blacksquare$
