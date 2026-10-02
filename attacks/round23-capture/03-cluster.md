# Route 03: cluster capture bounds on the Hamming layer

**Status (2026-09-27, final; Hand-back at the end):** Headline: a one-shot private-mass inequality (no angles, no conditioning) plus polynomial rigidity gives near-linear capture ($a=1+o(1)$) on the class "pairwise support intersections of dimension $\le t$" (superquadratic at $k=3$ for $t\le n^{1/3-\epsilon}$, at $k=5$ for $t\le n^{3/5-\epsilon}$), and linear capture for common-support clusters and Kraft-light families. Note: route 04 found the polynomial rigidity independently with the better bound $\binom d{\le k}$ (its Lemma 2.1); §1 below is superseded by it and kept only for self-containedness.

Labels: **Proved** (full proof here), **Sketch**, **Conjecture**, **Refuted**.

## 0. Setting and notation
- $u=N^{-1/2}\mathbf 1_{\Lambda}$ with $\Lambda=\Lambda_k\subseteq\mathbb F_2^n$, $N=\binom nk$. $\rho=\rho_k=\max_A\lvert A\cap\Lambda\rvert^22^{-\dim A}$, $F=\rho/N$.
- A family $\mathcal S=\{\tau_1,\dots,\tau_M\}$ of stabilizer states, $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{B_j}$, $B_j$ affine of dimension $m_j$, $\lvert\omega_j\rvert=1$ on $B_j$. $V=\mathrm{span}\,\mathcal S$, $\mathrm{cap}(\mathcal S)=\lVert P_Vu\rVert^2=\sup_{0\ne v\in V}\lvert\langle v,u\rangle\rvert^2/\lVert v\rVert^2$.
- $a_j=\langle\tau_j,u\rangle$, so $\lvert a_j\rvert^2\le\lvert B_j\cap\Lambda\rvert^22^{-m_j}/N\le F$.
- Intersection set $I=\bigcup_{j\ne l}(B_j\cap B_l)$; private part $P_j=B_j\setminus I$; coverage $\mathrm{cov}_j=\lvert B_j\cap I\rvert2^{-m_j}$, private fraction $\pi_j=1-\mathrm{cov}_j=\lvert P_j\rvert2^{-m_j}$.
- $b_k(d):=\max\{\lvert A\cap\Lambda_k\rvert:\dim A=d\}$.
- "Class bound": for a class $\mathcal K$ of families, $\chi^{\mathcal K}_\delta=\min\{M:\exists\,\mathcal S\in\mathcal K,\ \lvert\mathcal S\rvert=M,\ \mathrm{cap}(\mathcal S)\ge1-\delta^2\}$. Any $\delta$-approximant whose term set lies in $\mathcal K$ has $\ge\chi^{\mathcal K}_\delta$ terms (its span contains a vector within $\delta$ of $u$, so $\lVert P_Vu\rVert^2\ge1-\delta^2$). **Class bounds do not feed the transfer to $\ket T$** (that needs all approximants); they map the territory.

## 1. Polynomial rigidity (the layer has no large flats)

**Lemma 1.1 (polynomial rigidity). Proved.** For every affine $A\subseteq\mathbb F_2^n$ of dimension $d$,
$$\lvert A\cap\Lambda_k\rvert\ \le\ \binom{k(d+1)}{k}\ \le\ \big(e(d+1)\big)^k .$$
So $b_k(d)\le\min\big(\sqrt{\rho_k}\,2^{d/2},\ \binom{k(d+1)}k\big)$, and $b_k(d)\ge\binom dk$ (coordinate subcube), so $b_k(d)=\Theta_k(d^k)$ for $d\ge d_0(k)$.

*Proof.* Let $Z=A\cap\Lambda_k\ne\emptyset$ and let $z_0,\dots,z_r\in Z$ be a maximal affinely independent subset; $r\le d$. Every $z\in Z$ lies in $\mathrm{aff}(z_0,\dots,z_r)$, i.e. is a sum of an odd number of the $z_i$, so $\mathrm{supp}\,z\subseteq U:=\bigcup_i\mathrm{supp}\,z_i$, $\lvert U\rvert\le k(r+1)\le k(d+1)$. Hence $Z\subseteq\{x\in\Lambda_k:\mathrm{supp}\,x\subseteq U\}$. $\square$

The paper uses only the exponential form (eq:rigid, $\sqrt{\rho_k}2^{d/2}$), which is sharp only for $d=O_k(1)$. The polynomial form changes the dimension threshold at which terms become dangerous from $\log n$ to a power of $n$.

**Theorem 1.2 (dimension–coverage, polynomial form). Proved.** Every $\delta$-approximant of $D^n_k$ with terms of affine dimensions $d_l$ satisfies
$$\sum_l\binom{k(d_l+1)}{k}\ \ge\ (1-\delta^2)\binom nk .$$
In particular, if all $d_l\le D$ with $k(D+1)\le n$, then
$$\chi_\delta\ \ge\ (1-\delta^2)\binom nk\Big/\binom{k(D+1)}k\ \ge\ (1-\delta^2)\Big(\frac{n}{k(D+1)}\Big)^k .$$
*Proof.* The paper's coverage lemma (lem:coverage), then Lemma 1.1 term by term; $\binom nk/\binom mk=\prod_{i<k}\frac{n-i}{m-i}\ge(n/m)^k$ for $m\le n$. $\square$

**Consequences (Proved).**
- $k=3$: every approximant with all terms of dimension $\le D$ has $\chi_\delta\ge(1-\delta^2)n^3/(27(D+1)^3)$, which is **superquadratic for $D\le n^{1/3-\epsilon}$**.
- $k=5$: $\chi_\delta\ge(1-\delta^2)(n/(5(D+1)))^5$, **superquadratic for $D\le n^{3/5-\epsilon}$**; at $D=O(\log n)$ it is $\tilde\Omega(n^5)$.
- Sub-quadratic approximants of $D^n_2$ ($M=n^{2-\eta}$) need terms of dimension $\ge c\,n^{\eta/2}$, not merely $2\eta\log_2n$ as in the paper's Cor subquadratic.
- This strictly improves Thm dimcoverage / Cor boundeddim of the paper for every $d\ge d_0(k)$ and costs nothing.

## 2. The private-mass theorem (hub-set lemma transplanted)

Round 21 route 42 Lemma 28.1 (hub-set lemma): if $Q\supseteq$ all pairwise intersections, then $\mathrm{Gram}\succeq\mathrm{diag}(1-\mathrm{cov}_j(Q))$. On a flat target it was used with a Gauss-sum overlap bound. On the layer target the restriction of a piece to any subset of its support still has overlap $\le\sqrt F$ with $u$, and the heavy pieces can be paid by coverage with Lemma 1.1. This gives a much stronger statement than on flats.

**Lemma 2.1 (private Gram). Proved** (route 42 Lemma 28.1, restated). For every family and every coefficient vector $c$, $v=\sum_jc_j\tau_j$ satisfies
$$\lVert v\rVert^2\ \ge\ \lVert\Pi_{I^c}v\rVert^2\ =\ \sum_j\lvert c_j\rvert^2\pi_j .$$
*Proof.* $\Pi_{I^c}\tau_j=\Pi_{P_j}\tau_j$, the $P_j$ are pairwise disjoint (a point of $P_j\cap P_l$ would lie in $B_j\cap B_l\subseteq I$), and $\lVert\Pi_{P_j}\tau_j\rVert^2=\lvert P_j\rvert2^{-m_j}=\pi_j$. $\square$

**Theorem 2.2 (private-mass theorem). Proved.** Fix $\eta\in(0,1]$. Call $j$ *light* if $\pi_j\ge\eta$ and *heavy* otherwise; let $R=\bigcup_{j\ \mathrm{heavy}}B_j$, $M_L$ the number of light pieces. Then
$$\mathrm{cap}(\mathcal S)\ \le\ \Big(\sqrt{\lvert\Lambda\cap R\rvert/N}+\sqrt{M_LF/\eta}\Big)^2\ \le\ \frac{2\lvert\Lambda\cap R\rvert}N+\frac{2M_LF}\eta .$$
Nothing is assumed about dimensions, phases, overlaps, conditioning or linear independence.

*Proof.* Let $v=\sum c_j\tau_j\in V$. Split $\langle v,u\rangle=\langle\Pi_Rv,u\rangle+\langle\Pi_{R^c}v,u\rangle$.
- $\lvert\langle\Pi_Rv,u\rangle\rvert\le\lVert v\rVert\,\lVert\Pi_Ru\rVert=\lVert v\rVert\sqrt{\lvert\Lambda\cap R\rvert/N}$.
- Heavy pieces vanish off $R$, so $\Pi_{R^c}v=\sum_{j\ \mathrm{light}}c_j\Pi_{R^c}\tau_j$. For each $j$, $\lvert\langle\Pi_{R^c}\tau_j,u\rangle\rvert\le N^{-1/2}2^{-m_j/2}\lvert B_j\cap\Lambda\rvert\le\sqrt F$ (flat target: restricting the sum to fewer points of $\Lambda$ cannot increase the bound). By Cauchy–Schwarz and Lemma 2.1,
$$\lvert\langle\Pi_{R^c}v,u\rangle\rvert\le\Big(\sum_{\mathrm{light}}\lvert c_j\rvert^2\Big)^{1/2}(M_LF)^{1/2}\le\Big(\eta^{-1}\sum_j\lvert c_j\rvert^2\pi_j\Big)^{1/2}(M_LF)^{1/2}\le\lVert v\rVert\sqrt{M_LF/\eta}.$$
Add, divide by $\lVert v\rVert$, square. $\square$

**Corollary 2.3 (private-fraction class). Proved.** If every piece keeps a fraction $\ge\eta$ of its support private ($\pi_j\ge\eta$), then $\mathrm{cap}\le M F/\eta$, so $\chi_\delta\ge\eta(1-\delta^2)\binom nk/\rho_k$ on this class, at every layer, with any dimensions and any overlap pattern. (In fact $\mathrm{Gram}\succeq\eta I$ by Lemma 2.1, so this is also the paper's Thm master.)
- It **strictly contains** the paper's multiplicity class (Cor multiplicity): average multiplicity $\le2-\eta$ on $B_j$ forces $\pi_j\ge\eta$ (multiplicity $\ge2$ off $P_j$ gives average $\ge2-\pi_j$). It also drops the equal-dimension hypothesis, and allows arbitrarily high multiplicity at hub points (a star of $10^6$ pieces through one point has $\pi_j\approx1$).
- It contains the disjoint class ($\pi_j=1$). It does not contain the paper's "overlap components of size 2" class (two terms with a common support have $\pi_j=0$); §4 recovers that.

**Corollary 2.4 (bounded-dimension heavy part). Proved.** If every heavy piece (private fraction $<\eta$) has dimension $\le D$, then
$$\mathrm{cap}\ \le\ \frac{2M_H\,b_k(D)}{N}+\frac{2M_LF}\eta\ \le\ M\Big(\frac{2F}\eta+\frac{2\binom{k(D+1)}k}{N}\Big),$$
where $M_H$ is the number of heavy pieces ($\lvert\Lambda\cap R\rvert\le M_Hb_k(D)$ by Lemma 1.1). Hence on this class $\chi_\delta\ge(1-\delta^2)\binom nk\big/\big(2\rho_k/\eta+2\binom{k(D+1)}k\big)$.
- The class strictly contains both the paper's bounded-dimension class (take $D=\max d_l$) and the private-fraction class ($D=-1$, no heavy pieces). Light pieces can have **any** dimension, including $n$.

## 3. Bounded pairwise intersections: near-linear capture

**Theorem 3.1 (bounded intersections). Proved.** Suppose $\dim(B_j\cap B_l)\le t$ for all $j\ne l$ (empty intersections allowed). Then
$$\mathrm{cap}(\mathcal S)\ \le\ M\Big(4F+\frac2N\binom{k(t+2+\log_2M)}{k}\Big).$$
Consequently, on this class,
$$\chi_\delta(D^n_k)\ \ge\ \min\Big(\binom nk,\ \frac{(1-\delta^2)\binom nk}{4\rho_k+2\binom{k(t+2+k\log_2n)}k}\Big)\ =\ \Omega_k\Big(\frac{(1-\delta^2)\,n^k}{(t+\log n)^k}\Big).$$
*Proof.* Take $\eta=\tfrac12$ in Theorem 2.2. $B_j\cap I=\bigcup_{l\ne j}(B_j\cap B_l)$ (a point of $B_j$ in some $B_l\cap B_{l'}$ lies in $B_j\cap B_l$ or $B_j\cap B_{l'}$ with index $\ne j$), so $\lvert B_j\cap I\rvert\le(M-1)2^t$. A heavy piece has $\mathrm{cov}_j>\tfrac12$, so $2^{m_j}<2(M-1)2^t$ and $m_j<t+1+\log_2M$. Lemma 1.1 bounds $\lvert\Lambda\cap R\rvert\le M_H\binom{k(t+2+\log_2M)}k$ (using $m_j+1\le t+2+\log_2M$). Theorem 2.2 then gives the display with $2M_LF/\eta=4M_LF$. For the consequence: if $M\ge\binom nk$ there is nothing to prove; otherwise $\log_2M\le k\log_2n$, and $\mathrm{cap}\ge1-\delta^2$ forces the stated bound. $\square$

**Exponents (Proved).** With $t\le n^{\gamma}$:
- $k=3$: $\chi_\delta\ge\tilde\Omega(n^{3-3\gamma})$, **superquadratic for $\gamma<1/3$**. At $t=O(\log n)$: $\tilde\Omega(n^3)$, i.e. $a=1+o(1)$.
- $k=5$: $\chi_\delta\ge\tilde\Omega(n^{5-5\gamma})$, **superquadratic for $\gamma<3/5$**.
- In capture-exponent language: $\mathrm{cap}_M\le C_kM(\log M+t)^kF$ on the class, i.e. $a=1$ up to polylog, far below the Kerdock exponent $a=2$ that is sharp for flat targets.

**The class.** "Supports pairwise meet in flats of dimension $\le t$." It contains:
- the disjoint class ($t=-1$);
- the bounded-dimension class ($t\le\max d_l$), and every tiled decomposition in the paper;
- every family of $O(\log n)$-dimensional-intersection pieces of *arbitrary* dimensions, arbitrary phases and arbitrary overlap graph, in particular stars, hubs, the 32/31 family, and any number of full-dimensional pieces as long as they meet pairwise in small flats.

It excludes exactly the configurations with large pairwise intersections: common-support clusters (Kerdock duals), nested chains of large flats, near-duplicates. §4 puts common-support clusters back in.

**Why the layer and not a flat.** For a flat target $\hat s_F$ the same argument charges heavy pieces their mass $2^{m_j}\cdot2^{-d}$, which is $\approx M2^t2^{-d}$ per heavy piece: that is still linear. The difference is elsewhere: on a flat, pieces with pairwise small intersections cannot reach the Kerdock regime at all, so Theorem 3.1 is not where flats and layers differ. The difference appears in §4: a *big* common-support cluster on a flat is paid by mass $2^{\sigma-d}\approx p^22^{-d}$ (quadratic), on the layer by $b_k(\sigma)/N\le\sqrt\rho2^{\sigma/2}/N\approx p\,F$ (linear).

## 4. Blocks and clusters: the Kerdock gain disappears on the layer

**Setting.** Partition $\mathcal S$ into blocks $C_1,\dots,C_q$ ($p_a=\lvert C_a\rvert$, span $V_a$, union of supports $U_a$). Put $I_{\rm ext}=\bigcup\{B_j\cap B_l:\ j,l\text{ in different blocks}\}$, $P_a=U_a\setminus I_{\rm ext}$ (pairwise disjoint), exposure $\epsilon_j=\lvert B_j\cap I_{\rm ext}\rvert2^{-m_j}$, privacy $\eta_a=\inf_{0\ne w\in V_a}\lVert\Pi_{P_a}w\rVert^2/\lVert w\rVert^2$.

**Theorem 4.1 (block private-mass). Proved.** Fix $\eta\in(0,1]$; blocks with $\eta_a\ge\eta$ are light, the rest heavy; $R=\bigcup_{\rm heavy}U_a$; $\kappa_a=\sup_{0\ne w\in V_a}\lvert\langle w,\Pi_{R^c}u\rangle\rvert^2/\lVert w\rVert^2$ (capture of the sub-target $N^{-1/2}\mathbf 1_{\Lambda\setminus R}$). Then
$$\mathrm{cap}(\mathcal S)\ \le\ \Big(\sqrt{\lvert\Lambda\cap R\rvert/N}+\sqrt{\eta^{-1}\textstyle\sum_{\rm light}\kappa_a}\Big)^2 .$$
*Proof.* Write $v=\sum_av_a$, $v_a\in V_a$ (any representation). $\Pi_{I_{\rm ext}^c}v_a=\Pi_{P_a}v_a$ and the $P_a$ are disjoint, so $\lVert v\rVert^2\ge\sum_a\lVert\Pi_{P_a}v_a\rVert^2\ge\eta\sum_{\rm light}\lVert v_a\rVert^2$. Heavy $v_a$ vanish off $R$, so $\langle\Pi_{R^c}v,u\rangle=\sum_{\rm light}\langle v_a,\Pi_{R^c}u\rangle$, bounded by $\sum\lVert v_a\rVert\sqrt{\kappa_a}\le\lVert v\rVert(\eta^{-1}\sum\kappa_a)^{1/2}$. The $R$-part is $\le\lVert v\rVert\,\lVert\Pi_Ru\rVert$ as in Theorem 2.2. $\square$

**Lemma 4.2 (conditioned, weakly exposed blocks are light). Proved.** If $\mathrm{Gram}(C_a)\succeq\lambda_aI$ and $\epsilon_j\le\epsilon$ for $j\in C_a$, then $\eta_a\ge1-p_a\epsilon/\lambda_a$ and $\kappa_a\le p_aF/\lambda_a$.
*Proof.* For $w=\sum_{j\in C_a}c_j\tau_j$: $\lVert\Pi_{I_{\rm ext}}w\rVert\le\sum_j\lvert c_j\rvert\sqrt{\epsilon_j}\le\sqrt{p_a\epsilon}\lVert c\rVert\le\sqrt{p_a\epsilon/\lambda_a}\lVert w\rVert$, and $\lVert\Pi_{P_a}w\rVert^2=\lVert w\rVert^2-\lVert\Pi_{I_{\rm ext}}w\rVert^2$ since $w$ lives on $U_a=P_a\sqcup(U_a\cap I_{\rm ext})$. For $\kappa_a$: $\lvert\langle w,\Pi_{R^c}u\rangle\rvert^2=\lvert\sum c_j\beta_j\rvert^2\le\lVert c\rVert^2\lVert\beta\rVert^2\le\lVert w\rVert^2\lambda_a^{-1}p_aF$ with $\lvert\beta_j\rvert\le\sqrt F$ as in Theorem 2.2. $\square$

**Lemma 4.3 (one common-support cluster on the layer). Proved.** Let $C$ be $p$ pieces with common support $S$ ($\dim S=\sigma$), and suppose distinct pieces have $\lvert\langle\phi_i,\phi_j\rangle\rvert\le2^{-(\sigma-r)/2}$ ("relative radical $\le r$"; post-R5 pieces have $r=0$). Then for every sub-target $u'=N^{-1/2}\mathbf 1_{\Lambda'}$, $\Lambda'\subseteq\Lambda$:
$$\mathrm{cap}_C(u')\ \le\ 2^{1+r/2}\,p\,F,\qquad\text{and }\ \mathrm{Gram}(C)\succeq\tfrac12I\ \text{ if }p\le2^{(\sigma-r)/2}/2 .$$
*Proof.* If $p\le2^{(\sigma-r)/2}/2$, Gershgorin gives $\mathrm{Gram}\succeq\tfrac12I$ and $\mathrm{cap}\le2\sum_j\lvert\langle\phi_j,u'\rangle\rvert^2\le2pF$. Otherwise $2^{\sigma/2}<2p\,2^{r/2}$ and $\mathrm{cap}\le\lVert\Pi_Su'\rVert^2\le\lvert S\cap\Lambda\rvert/N\le\sqrt\rho\,2^{\sigma/2}/N<2^{1+r/2}p\sqrt\rho/N\le2^{1+r/2}pF$, using $\rho\ge1$. $\square$

**Comparison with round 21 Thm 18.2.** On a flat target the same cluster captures up to $4p^22^{-d}$, and the Kerdock cluster attains $\approx\tfrac18p^22^{-d}$. On the layer the exponent drops from $2$ to $1$. The reason is one line: the big-cluster branch pays the target's mass on $S$, which is $2^{\sigma}\times$(point mass) for a flat but only $\sqrt\rho\,2^{\sigma/2}\times$(point mass) for the layer, and $2^{\sigma/2}$ is exactly the Gershgorin threshold $p$. **So Kerdock-type amplification inside one support cannot happen on $\Lambda_k$.** (Also for Kerdock-dual clusters on large $S$: $\lvert S\cap\Lambda\rvert\le b_k(\sigma)=O(\sigma^k)$, so the cluster captures $\le O(\sigma^k)/N$, independently of $p$.)

**Theorem 4.4 (cluster families on the layer). Proved.** Let the blocks be common-support clusters $C_a$ on $S_a$ ($\dim\sigma_a$), and fix $\lambda_0\in(0,1]$. Call $C_a$
- *small* if $\mathrm{Gram}(C_a)\succeq\lambda_0I$ and $p_a\epsilon_a\le\lambda_0/2$, where $\epsilon_a=\lvert S_a\cap I_{\rm ext}\rvert2^{-\sigma_a}$;
- *big* if it has relative radical $\le r$ and $p_a>2^{(\sigma_a-r)/2}/2$;
- *exposed* otherwise.

Then
$$\mathrm{cap}(\mathcal S)\ \le\ \frac{4M_{\rm small}F}{\lambda_0}+\frac{2^{2+r/2}}{\sqrt\rho}M_{\rm big}F+\frac2N\sum_{\rm exposed}b_k(\sigma_a).$$
*Proof.* Theorem 4.1 with $\eta=\tfrac12$. Small clusters are light with $\kappa_a\le p_aF/\lambda_0$ (Lemma 4.2). Big clusters: $\lvert S_a\cap\Lambda\rvert\le\sqrt\rho2^{\sigma_a/2}<2^{1+r/2}\sqrt\rho\,p_a$. Exposed: $\lvert S_a\cap\Lambda\rvert\le b_k(\sigma_a)$. Then $(x+y)^2\le2x^2+2y^2$. $\square$

**Corollary 4.5 (cluster class). Proved.** Suppose every cluster is post-R5-like (relative radical $\le r$), and distinct clusters' supports meet in dimension $\le t$. Take $\lambda_0=\tfrac12$. A small-Gershgorin cluster that is exposed has $\lvert S_a\cap I_{\rm ext}\rvert>2^{\sigma_a}/(4p_a)$ while $\lvert S_a\cap I_{\rm ext}\rvert\le M2^t$, so $\sigma_a<t+2+2\log_2M$. Hence
$$\mathrm{cap}\ \le\ M\Big(\big(8+2^{2+r/2}\big)F+\frac2N\binom{k(t+3+2\log_2M)}k\Big),\qquad \chi_\delta=\Omega_k\Big(\frac{(1-\delta^2)n^k}{2^{r/2}+(t+\log n)^k}\Big)$$
on this class. It contains Theorem 3.1's class (singleton clusters, $r$ irrelevant) and adds arbitrary Kerdock / nonlinear-Kerdock / post-R5 common-support clusters of any size and dimension. **With $r=O(1)$, $t=O(\log n)$ this is $a=1+o(1)$ on the class, at both $k=3$ and $k=5$.**

**Remark (overlap components of size 2).** For blocks of size $2$, $\lambda_{\min}\ge1-2^{-1/2}$ always (distinct stabilizer rays). Lemma 4.2 then makes a two-piece block light whenever its exposure satisfies $2\epsilon\le(1-2^{-1/2})/2$. So "support-connected components of size $\le2$, weakly exposed" is inside Theorem 4.1 with a constant; with no exposure ($I_{\rm ext}=\emptyset$) it is the support version of the paper's Cor cluster(ii). The paper's overlap graph is defined by nonzero inner products, not by meeting supports, so the two classes are not nested; nothing asymptotic depends on this.

## 5. Adversary checks
Every theorem above is an inequality proved for all families in its class, so the checks are consistency checks and a record of which adversaries each class excludes.

| adversary | in which class | what the theorems say |
|---|---|---|
| Kerdock / Kerdock-dual cluster on $S$ | Cor 4.5 ($r=0$) | captures $\le\min(2pF,\ b_k(\sigma)/N)$; the flat-target $p^2$ gain is gone |
| 32/31 family (disjoint 6-sets through $0$, even $k$) | Thm 3.1 ($t=0$), Cor 2.3 ($\pi_j=31/32$) | Cor 2.3 gives $\mathrm{cap}\le\tfrac{32}{31}MF$: **sharp** on this family |
| Fibonacci plane chain, path basis, dyadic chain in bounded dimension | Thm 1.2, Thm 3.1 | linear; ill-conditioning irrelevant (paid by coverage) |
| stars / hubs (many pieces through few points) | Cor 2.3 | $\pi_j\approx1$: linear however large the multiplicity |
| nested chain $A_1\subset\dots\subset A_t$, top dimension $D$ | Cor 2.4 | all but the top are heavy, paid $b_k(D)$ each |
| rigid tower $V_\ast^{\otimes m}$ (paper Prop lambdaplus) | none (heavy, nested, dimension up to $3m$) | outside every class; see §6 |
| drifting chain of dense clusters (route 42 Prop 20.1) | Thm 4.4 (big clusters) if each $\mathcal K_i$ is a post-R5 common-support family; otherwise none | on the layer each dense cluster is paid linearly by mass |

The 32/31 row is worth recording: $\pi_j=1-2^{-5}$ there, so Corollary 2.3 returns exactly the true value $\tfrac{32}{31}MF$. Corollary 2.3 is therefore sharp, including the constant, on the one known family where $\mathrm{cap}_M>MF$.

## 6. Part (b): what the layer buys in the multi-cluster case

### 6.1 Structure of any family that beats the conjecture (Proved)

**Theorem 6.1 (anatomy of a sub-linear capturer). Proved.** Let $\mathrm{cap}(\mathcal S)\ge1-\delta^2$ with $M\le(1-\delta^2)\binom nk/(8\rho_k)$. Call $j$ heavy if more than half of $B_j$ lies in other supports. Then:
1. the heavy supports cover at least $\tfrac14(1-\delta^2)\binom nk$ points of $\Lambda_k$;
2. some heavy piece has dimension $m\ge\frac nk\big(\frac{1-\delta^2}{4M}\big)^{1/k}-1$; more precisely, heavy pieces of dimension $\ge D_\ast$ cover $\ge\tfrac18(1-\delta^2)\binom nk$ layer points, where $D_\ast$ is the least $D$ with $M\binom{k(D+1)}k\ge\tfrac18(1-\delta^2)\binom nk$;
3. every heavy piece $j$ has a partner $l$ with $\dim(B_j\cap B_l)\ge m_j-1-\log_2M$;
4. the heavy part is not a union of weakly exposed, well-conditioned blocks, nor of bounded-radical common-support clusters meeting in dimension $O(\log n)$ (Thm 4.1, Cor 4.5).

*Proof.* (1) Theorem 2.2 with $\eta=\tfrac12$: $4M_LF\le(1-\delta^2)/2$, so $2\lvert\Lambda\cap R\rvert/N\ge(1-\delta^2)/2$. (2) Heavy pieces of dimension $<D_\ast$ cover $<\tfrac18(1-\delta^2)N$ points by Lemma 1.1; the explicit bound uses $\binom nk/\binom{k(m+1)}k\ge(n/(k(m+1)))^k$. (3) $B_j\cap I$ is a union of $\le M-1$ flats $B_j\cap B_l$ of total size $>2^{m_j-1}$. (4) Those theorems would otherwise give $\mathrm{cap}<1-\delta^2$ for suitable constants. $\square$

**At the record threshold $M=n^{2+\epsilon}$:** $k=3$ forces heavy pieces of dimension $\ge c\,n^{1/3-\epsilon/3}$ covering a constant fraction of $\Lambda_3$; $k=5$ forces dimension $\ge c\,n^{3/5-\epsilon/5}$. In the paper the corresponding threshold was $\Theta(\log n)$.

So a counterexample to $a<3/2$ at $k=3$ (or $a<5/2$ at $k=5$) must be a **heavy near-duplicate web**: polynomially-high-dimensional pieces, each at least half covered by others, each with a partner agreeing up to codimension $\log_2M+1$, not decomposable into conditioned clusters. This is the round-21 residual ("components of the large-intersection graph with distinct supports and unbounded branching", route 42 §30), now forced to live at dimension $n^{\Omega(1)}$ rather than $O(\log n)$.

### 6.2 Intermediate codimension is harmless: the Kraft criterion (answer to route 04's request (b))

Route 04 (§5–6) isolates drifting chains, flats meeting in *intermediate* codimension, and asks for a multi-scale decoupling with additive losses. The private-mass inequality is already such a decoupling: Lemma 2.1 is a single PSD inequality, there is no angle and nothing compounds across scales. What decides heaviness is only a Kraft sum.

**Corollary 6.2 (Kraft criterion). Proved.** Let $\kappa_j=\sum_{l\ne j}\lvert B_j\cap B_l\rvert2^{-m_j}=\sum_{l\ne j}2^{-\operatorname{codim}_{B_j}(B_j\cap B_l)}$ (empty intersections contribute $0$). Then $\pi_j\ge1-\kappa_j$. Hence:
- if $\kappa_j\le1-\eta$ for all $j$: $\mathrm{Gram}\succeq\eta I$ and $\mathrm{cap}\le MF/\eta$ (any target with $\lvert a_j\rvert^2\le F$);
- in general $\mathrm{cap}\le2MF/\eta+2\lvert\Lambda\cap\bigcup_{\kappa_j>1-\eta}B_j\rvert/N$.

*Proof.* $\lvert B_j\cap I\rvert\le\sum_{l\ne j}\lvert B_j\cap B_l\rvert$; then Lemma 2.1 / Theorem 2.2. $\square$

**Consequences.**
- A drifting chain (or tree, or any web) in which each piece meets at most $\Delta$ others, each in codimension $\ge\log_2(2\Delta)$, has $\kappa_j\le\tfrac12$: **capture $\le2MF$, at every scale simultaneously, any dimensions, any phases, any conditioning.** Intermediate codimension is therefore not the obstruction; only codimension $<\log_2(2\Delta)$ is.
- Route 04's Lemma 5.4 (two far clusters decouple) and my Theorem 3.1 are special cases up to constants.
- A piece can be heavy only if its partners' intersections are Kraft-full: $\sum_l2^{-\operatorname{codim}}\ge\tfrac12$. So it has a partner in codimension $\le1+\log_2M$ (near-duplicate), or $\gtrsim2^{c}$ partners in codimension $c$ (hub-like). This is Theorem 6.1(3) again.

### 6.3 Only agreeing overlaps can cancel (sharpening heaviness)

**Lemma 6.3 (agreement lemma). Proved.** Let $W=B_j\cap B_l\ne\emptyset$ and suppose the relative phase $\bar\omega_j\omega_l$ is *not* constant on $W$. Then for all $c_j,c_l\in\mathbb C$,
$$\sum_{x\in W}\lvert c_j\tau_j(x)+c_l\tau_l(x)\rvert^2\ \ge\ (1-2^{-1/2})\big(\lvert c_j\rvert^22^{-m_j}+\lvert c_l\rvert^22^{-m_l}\big)\lvert W\rvert .$$
*Proof.* Expand: the cross term is $2\mathrm{Re}\big(\bar c_jc_l2^{-(m_j+m_l)/2}\sum_W\bar\omega_j\omega_l\big)$. The relative phase restricted to the flat $W$ is a stabilizer phase on $W$ (the class $i^{q}$, $q$ a $\mathbb Z_4$-valued quadratic, is closed under products, conjugates and restriction to subflats). $\lvert W\rvert^{-1}\lvert\sum_W\bar\omega_j\omega_l\rvert$ is the overlap of the uniform state on $W$ with a different stabilizer ray on $W$, hence $\le2^{-1/2}$. AM–GM finishes. $\square$

Call a pair $(j,l)$ **clean** if $W_{jl}=B_j\cap B_l$ meets no third support and the relative phase is non-constant on $W_{jl}$. Let $Q$ be the union of all non-clean nonempty $W_{jl}$, and define the **clean fraction** $\pi'_j=\lvert B_j\setminus Q\rvert2^{-m_j}\ge\pi_j$.

**Theorem 6.4 (private-mass theorem, clean form). Proved.** For every family and $\eta\in(0,1]$, with light meaning $\pi'_j\ge\eta$ and $R'=\bigcup_{\pi'_j<\eta}B_j$,
$$\mathrm{cap}(\mathcal S)\ \le\ \Big(\sqrt{\lvert\Lambda\cap R'\rvert/N}+\sqrt{M_LF/((1-2^{-1/2})\eta)}\Big)^2 .$$
*Proof.* Points off $Q$ lie in one support, or in exactly two supports forming a clean pair (a point of $W_{jl}$ in a third support makes $(j,l)$ non-clean, so the point is in $Q$). A clean $W_{jl}$ is disjoint from $Q$: a point of $W_{jl}\cap W_{ab}$ with $\{a,b\}\ne\{j,l\}$ lies in three supports. So $Q^c$ is partitioned into single-cover regions $P'_j$ and whole clean flats $W_{jl}$, and by Lemma 6.3
$$\lVert v\rVert^2\ge\lVert\Pi_{Q^c}v\rVert^2\ge\sum_j\lvert c_j\rvert^22^{-m_j}\Big(\lvert P'_j\rvert+(1-2^{-1/2})\sum_{l\,\mathrm{clean}}\lvert W_{jl}\rvert\Big)\ge(1-2^{-1/2})\sum_j\lvert c_j\rvert^2\pi'_j .$$
Now repeat the proof of Theorem 2.2 with $\pi'_j$ in place of $\pi_j$. $\square$

**Corollary 6.5 (multiplicity-two families). Proved.** If no point lies in three supports and no two pieces have constant relative phase on their (nonempty) intersection, then $\mathrm{Gram}\succeq(1-2^{-1/2})I$ and $\mathrm{cap}\le MF/(1-2^{-1/2})\approx3.41\,MF$. This contains the paper's Cor cluster(ii) in its support form (components of size $2$) and allows arbitrary chains, cycles and grids of pairwise overlaps. The path basis (multiplicity $2$, agreeing $+$ phases, $\lambda_{\min}=\Theta(d^{-2})$) shows the agreement hypothesis cannot be dropped.

**The residual, sharpest form (Proved reduction).** By Theorem 6.4 with $\eta=\tfrac12$, a family with $M\le c(1-\delta^2)/F$ and $\mathrm{cap}\ge1-\delta^2$ must have pieces, of dimension $\ge c_k n M^{-1/k}$ and covering a constant fraction of $\Lambda_k$, each of which has more than half its support inside **triple-cover regions or intersections with phase-agreeing partners**. Cancellation of junk between two pieces can only happen where their phases agree up to a constant; everywhere else overlaps behave like private mass. (Pairs meeting in a single point always "agree", so point overlaps, e.g. the 32/31 family and stars, go into $Q$; they are cheap anyway by Cor 2.3.)

## 7. Route 04's Conjecture 3.2 (common-support Nikolskii), request (a)

Conj 3.2 (route 04): for every set of $N$ full-support stabilizer phases $\omega_j$ on $A=\mathbb F_2^d$ and $V=\mathrm{span}$, the point capture $c_V(x)=\lVert P_V\delta_x\rVert^2\le CN^22^{-d}$.

**Proposition 7.1 (Conj 3.2 is the round-21 CCP in the Fourier frame). Proved.** Let $H=H^{\otimes d}$ on $A$. Then $c_V(x)=\lVert P_{HV}\,\hat\chi_x\rVert^2$, where $\hat\chi_x=H\delta_x=2^{-d/2}(-1)^{x\cdot y}$ is the flat state on $A$ with a linear phase, and $HV$ is spanned by the stabilizer states $Hs_j$. The state $Hs_j$ is supported on an affine subflat of $A$ of dimension $d-\dim\mathrm{rad}(\omega_j)$, and its phase is nondegenerate on its support. Conversely every stabilizer state inside $A$ with nondegenerate phase on its support (points included) is some $Hs_j$. So **Conj 3.2 is equivalent to: $N$ stabilizer states inside a $d$-flat, each nondegenerate on its own support, capture the flat state by $\le CN^22^{-d}$** — round 21's CCP (route 42 Conj 19.2 / REPORT UPDATE 52) for relatively nondegenerate pieces, but **without the post-R5 hypothesis**.
*Proof.* $H$ is unitary and Clifford. $H$ of a full-support $\mathbb Z_4$-quadratic phase with radical $K$ is a Gauss sum, supported on a coset of $K^\perp$, of dimension $d-\dim K$; applying $H^{-1}$ to a state on $a+W$ ($\dim W=s$) whose phase has radical $K'\subseteq W$ gives support dimension $(d-s)+(s-\dim K')$, which is $d$ iff $K'=0$. $\square$

So request (a) is exactly the open core of round 21, and harder than its post-R5 version. I did not prove it. What I can add:

**Proposition 7.2 (proved cases of Conj 3.2). Proved.**
1. *Bounded relative radical* (non-orthogonal pairs have $\lvert\langle s_i,s_j\rangle\rvert\le2^{-(d-r)/2}$): $c_V\le4\cdot2^rN^22^{-d}$. Post-R5 is $r=0$, recovering route 42 Thm 18.2's point form. *Proof:* Gershgorin if $N\le2^{(d-r)/2}/2$ gives $c\le2N2^{-d}$; otherwise $4\cdot2^rN^22^{-d}>1\ge c$.
2. *Subsets of a phase group $\Gamma$*: $c_V\le\lvert\Gamma\rvert^22^{-d}$ (route 04 Lemma 3.1 and monotonicity). So Conj 3.2 holds with exponent $2a$ whenever the phases generate a group of order $\le N^a$.
3. *Few phases*: $c_V\le2^{3(N-1)-d}$. *Proof:* multiplying all phases by $\bar\omega_1$ changes nothing; the $N-1$ ratios generate a group of exponent $4$ whose fibre equations have degree sum $\le3(N-1)$ (route 04 Lemma 3.1 step 3), so Warning applies.
4. *Characters on a common isotropic subspace family* (new; the hypothesis is strong and I know no general way to verify it): if there is a probability measure on subspaces $H\ni0$ of dimension $h\ge1+\log_2N$, on each of which every $\omega_j$ is a constant times a $\pm1$ character of $H$, with $\Pr[y\in H]\le C'2^{h-d}$ for every $y\ne0$, then $c_V(0)\le2C'N2^{-d}$ (**linear**). *Proof:* on each $H$, $w\vert_H$ is a sum of $\le N$ characters, so $\lvert w(0)\rvert^2\le N\,\mathbb E_{y\in H}\lvert w(y)\rvert^2$; average over $H$ and absorb the $y=0$ term using $N2^{-h}\le\tfrac12$. The Kerdock family misses this by exactly the factor $2$ ($h=d/2$, $N=2^{d/2}$), consistent with its $N^2$ saturation.

**What the layer actually needs (Proved reduction).** By route 04 Lemma 4.1, a cluster on a $\sigma$-flat with point capture $\gamma$ captures $\le\min(D(\sigma),\gamma D(\sigma)^2)/N_{\rm layer}$ with $D(\sigma)=\binom\sigma{\le k}$. So *any* bound $\gamma\le C N^a2^{-\epsilon\sigma}$ ($a,\epsilon>0$ fixed) gives polylog amplification: $\sigma\ge(a\log_2N+2k\log_2\sigma+\log_2C)/\epsilon$ makes the second term $<1$, and below that $D(\sigma)=O_{k,a,\epsilon}(\log^kN)$. Item 3 gives this with $\epsilon=\tfrac12$ whenever $N\le\sigma/6$. **The open regime is $N\ge\sigma/6$ with large relative radicals** (ill-conditioned near-duplicates on a common flat). For the layer I also do not need Conj 3.2 at all for clusters whose relative radicals are $O(\log N)$: in Lemma 4.3 the big branch has $\sigma<r+2+2\log_2p$, so with route 04's rigidity it pays $D(r+2+2\log_2p)=O_k((r+\log p)^k)$ layer points, and the cluster captures $\le\max\big(2pF,\ D(r+2+2\log_2p)/\binom nk\big)$, polylog in $p$ for $r=O(\log p)$. So the minimal open statement for common-support clusters is:

> **Conjecture 7.3 (weak Nikolskii).** There are $a,\epsilon>0$ with $c_V(x)\le N^a2^{-\epsilon d}$ for every set of $N$ full-support stabilizer phases on $\mathbb F_2^d$.

It is strictly weaker than Conj 3.2 and than CCP. It is still implied by neither of the proved items when $N\ge d/6$ and radicals are large. Warning: it is not free. By Prop 7.1 it says that $N$ nondegenerate pieces inside a $d$-flat capture $\le N^a2^{-\epsilon d}$ of the flat state, a CCP with exponent loss. I see no route to it that avoids the round-21 core.

## Hand-back

**Main results** (all for the flat target $u=\binom nk^{-1/2}\mathbf 1_{\Lambda_k}$; constants explicit in the sections).
1. **Proved, Thm 2.2 (private-mass theorem).** For *every* family and every $\eta\in(0,1]$: $\mathrm{cap}\le\big(\sqrt{\lvert\Lambda\cap R\rvert/N}+\sqrt{M_LF/\eta}\big)^2$, where light pieces keep a fraction $\ge\eta$ of their support outside all other supports and $R$ is the union of the heavy supports. It is one-shot: no angles, no conditioning, no compounding across scales. It is the hub-set lemma of round 21 (route 42 Lemma 28.1) combined with the observation that restrictions of a piece to parts of its support still have overlap $\le\sqrt F$ with a flat target.
2. **Proved, Cor 2.3 (private-fraction class).** $\pi_j\ge\eta$ for all $j$ gives $\mathrm{cap}\le MF/\eta$. This **strictly contains the paper's multiplicity class** (Cor multiplicity), without its equal-dimension hypothesis. It is **sharp, constant included**, on the 32/31 family.
3. **Proved, Thm 3.1 (bounded pairwise intersections).** If supports pairwise meet in dimension $\le t$, then $\mathrm{cap}\le M\big(4F+2\binom{k(t+2+\log_2M)}k/N\big)$; route 04's $\binom d{\le k}$ improves the binomial. So $\chi_\delta=\Omega_k((1-\delta^2)n^k/(t+\log n)^k)$ on the class: **$a=1+o(1)$ for $t=\mathrm{polylog}$; superquadratic for $t\le n^{1/3-\epsilon}$ ($k=3$) and $t\le n^{3/5-\epsilon}$ ($k=5$)**. The class strictly contains the disjoint and bounded-dimension classes and allows pieces of any dimension (up to $n$), any phases and any overlap graph.
4. **Proved, Lemma 4.3, Thm 4.4, Cor 4.5 (clusters).** On the layer a common-support cluster with relative radical $\le r$ captures $\le2^{1+r/2}pF$, i.e. **linear, versus the sharp $p^2$ on flat targets**. Big (Kerdock-scale) clusters are paid by mass, which on $\Lambda_k$ is $\sqrt\rho2^{\sigma/2}\approx p$ points. Cluster families meeting in dimension $\le t$ get $\mathrm{cap}\le M((8+2^{2+r/2})F+2\binom{k(t+3+2\log_2M)}k/N)$. This overlaps route 04 Thm 4.2 (which is sharper for large $\sigma$) but covers multi-cluster families with overlaps.
5. **Proved, Cor 6.2 (Kraft criterion), answer to route 04 (b).** If every piece has $\sum_{l\ne j}2^{-\operatorname{codim}_{B_j}(B_j\cap B_l)}\le1-\eta$, then $\mathrm{Gram}\succeq\eta I$ and $\mathrm{cap}\le MF/\eta$. **Drifting chains and webs with degree $\Delta$ and all intersections of codimension $\ge\log_2(2\Delta)$ capture $\le2MF$ at every scale simultaneously.** Intermediate codimension is not the obstruction; the multi-scale decoupling with additive losses that route 04 asked for is Lemma 2.1.
6. **Proved, Lemma 6.3, Thm 6.4, Cor 6.5 (agreement).** Two pieces can cancel on their intersection only if their relative phase is constant there. Overlaps in multiplicity-2 regions with non-constant relative phase count as private mass (loss factor $1-2^{-1/2}$). Families with no triple points and no agreeing pairs have $\mathrm{Gram}\succeq(1-2^{-1/2})I$, so $\mathrm{cap}\le3.41\,MF$. The path basis shows the agreement hypothesis is needed.
7. **Proved, Thm 6.1 plus §6.3 (anatomy of a counterexample).** A family with $\mathrm{cap}\ge1-\delta^2$ and $M\le c(1-\delta^2)/F$ must contain pieces that (i) have dimension $\ge c_knM^{-1/k}$ ($n^{1/3}$ at $k=3$, $n^{3/5}$ at $k=5$, for $M\approx n^2$), (ii) together cover a constant fraction of $\Lambda_k$, and (iii) each have more than half their support in triple-cover regions or in intersections with **phase-agreeing** partners (so each has a partner in codimension $\le1+\log_2M$, or is Kraft-covered by many).
8. **Proved, Prop 7.1.** Route 04's Conj 3.2 (common-support Nikolskii) is, under $H^{\otimes d}$, exactly round 21's CCP for relatively nondegenerate pieces *without* R5. Proved cases (Prop 7.2): bounded relative radical ($4\cdot2^rN^22^{-d}$), subsets of groups, $N\le d/6$ (Warning, $2^{3N-d}$). For the layer only the weak form **Conj 7.3** ($c_V\le N^a2^{-\epsilon d}$) is needed, and only in the regime $N\ge d/6$ with large radicals. **Request (a) is not proved**: it is the round-21 core.
9. §1 (polynomial rigidity $\binom{k(d+1)}k$) is **superseded** by route 04 Lemma 2.1 ($\binom d{\le k}$), found independently.

**Best exponent.** Unconditional on all approximants: nothing beyond the known. On the classes of items 2–6: $a=1$ or $a=1+o(1)$ (up to $(\log M+t)^k$). The largest class is item 7's complement, which contains every configuration built from low-dimensional pieces, private-mass pieces, clean multiplicity-2 overlaps, post-R5 clusters, and webs of codimension $\ge\log(2\Delta)$.

**Next step.** The residual is now concrete: **high-dimensional ($\ge n^{1-2/k}$) pieces covered, Kraft-fully, by phase-agreeing near-duplicates or triple regions.** Two attacks:
- (i) *Phase-consistent webs.* If all agreeing overlaps glue to one global phase $\Phi$, then the heavy span is $\Phi\cdot\mathrm{span}\{\mathbf 1_{B_j}\}$, and the question becomes phase-free: can $M$ indicators of flats of dimension $\ge n^{1-2/k}$ combine into $f$ with $\lVert f\vert_{\Lambda_k}\rVert_1^2\gg M\rho\lVert f\rVert_2^2$? That is Möbius/inclusion–exclusion on flat arrangements, with no Gauss sums, and it looks tractable. Non-consistent agreement (agreement cocycles with nontrivial holonomy) is the other half.
- (ii) *Bounded multiplicity.* Extend Lemma 6.3 from 2 to $\mu$ pieces. This needs a dimension-free lower bound $\lambda_{\min}\ge f(\mu)$ for $\mu$ pairwise non-proportional stabilizer states on one common flat (route 42 Lemma 25.1 proves a version under pure-$Z$). It would make every non-agreeing region of multiplicity $\le\mu$ private.

**Needs from other routes.**
- **02 (zoo):** any adversary on $\Lambda_3$ or $\Lambda_5$ with high-dimensional pieces whose clean fraction $\pi'_j$ is $<\tfrac12$. Every such adversary must use agreeing overlaps or triple regions; anything else is covered by Thm 6.4.
- **01 (experiment):** for the best capturing sets, report per piece: dimension, private fraction $\pi_j$, clean fraction $\pi'_j$, and Kraft sum $\kappa_j$. If all $\pi'_j\ge\tfrac12$ the measured ratio must be $\le\approx6.8$ (Thm 6.4 with $M_H=0$), so a larger measured $a$ would locate the mechanism exactly.
- **04:** its Theorem 4.3 plus my Thm 6.4 can be merged into one class theorem: blocks = overlap components that are clusters, plus clean overlaps and private mass between blocks (Thm 4.1 is the block form).
