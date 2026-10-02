# Route 70: referee of route 40 Parts 10–11 and route 42 Parts 5–6

Read/Write/Edit only; pure reasoning. Verdicts: **Correct** / **Gap-fixable** (with fix) / **Wrong** (with counterexample). Notation:
- pieces $\tau_i$ on flats $B_i\subseteq F$, with direction $L'_i=L_i\cap L_F$ and dimension $m_i$;
- $e_0=\hat s_F$ (after twisting by $\omega_F$);
- $g_i=\langle\tau_i|e_0\rangle$, with $\lvert g_i\rvert^2\in\{0,2^{-d}\}$ (route 58).

**Naming warning, first.** Three different statements are circulating under the name "32.2\*\*":
- the coordinator's unified target in `REPORT.md` / `61-slope-target.md`: capture $\le Kr2^{-d}$;
- route 42's Conj 19.2: $\le Kr^22^{-d}$;
- route 40's: $\le Cr^22^{\beta}2^{-d}$ with $\beta=O(\log r)$ independent of $\ell$.

The **first is false** (see Thm 17.1 below, and route 40's Prop 37.1). The third is the right target. Below, "32.2$^\sharp$" means route 40's form. **`61-slope-target.md` §2 must be updated accordingly.**

## Route 42 Part 5–6

**Thm 17.1 (32.2\* false): Correct, and unconditional.**
- Fibre formula. Nontrivial characters of $K=\mathbb F_{2^t}$ span the zero-sum functions of $c\in K$. Maximising $\lvert g(0)\rvert^2/\sum_cN_c\lvert g(c)\rvert^2$ by Lagrange multipliers gives $1/(N_0+1/H)$. ✓
- Fibre sizes: $N_0=2^k$ because $f$ is anisotropic, and $N_c=2^k(2^t+1)$ because a norm form is $(q+1)$-to-1 onto $K^\ast$. This gives capture $2^{-k-1}(1-2^{-t})$. ✓
- Position picture. Each piece is the Fourier transform of a nondegenerate quadratic phase on $V$, tensored with $\delta_0^{V'}$, so its support is $V^\ast\oplus0$ ($m=2t$) and its phase is nondegenerate. ✓
- Pairs: the Fourier-side overlap is $2^{-d}2^k\lvert\sum_V(-1)^{\mathrm{Tr}((a+a')f)}\rvert=2^{-t}\ne0$. The common stabilizers are $Z$-type, since Hadamard maps $V'$-translations to $Z^{V'}$. So pairs are pure-$Z$ and post-R5. ✓
- The ranges $\ell\ge2t$ and $\ell<d\le\ell+2\log_2r+3$ are checked. ✓
- This independently confirms route 40's Prop 37.1, which is conditional on route 52's post-R5 check.

**Lemma 18.1 and Thm 18.2 (per-cluster charge $4p^2$): Correct.**
- 18.1(a): same-support pieces have overlap $2^{-\sigma/2}$ (pure-$Z$) or $0$ (twisted); radical $\ge2$ is R5-excluded. ✓
- 18.1(b): $\langle\phi_j|\hat s_b\rangle=\langle\phi_j|\Pi_{T_b}\hat s_b\rangle$, with modulus $2^{-(\sigma+d_b-\tau_b)/2}$ or $0$. Dividing by $\lVert\Pi_{T_b}\hat s_b\rVert=2^{(\tau_b-d_b)/2}$ gives $2^{-\sigma/2}$. ✓
- The theorem:
  - $\lVert P_{\mathcal C}\hat s_b\rVert^2=2^{\tau_b-d_b}c_b$;
  - $c_b\le2p2^{-\sigma}$ by Gershgorin when $p\le2^{\sigma/2}/2$, and $c_b\le1\le4p^22^{-\sigma}$ otherwise;
  - $\tau_b\le\sigma$;
  - sum over $b$ via Frobenius. ✓
- **Minor constant slip in "Tightness".** The Kerdock cluster captures $2^{-k-1}(1-2^{-t})\approx\tfrac12p^22^{-d}$, not $\tfrac18p^22^{-d}$ ($p^22^{-d}\approx2^{2t-2t-k}$). So the charge is sharp up to a factor $8$, not $32$. Harmless.

**Cor 19.1 (disjoint supports): Correct.**
- Orthogonal spans give $P_{lo}=\sum_iP_{\mathcal C_i}$.
- $\sum_ip_i^2\le r^2$ and $d_b\ge\ell+1$ give $\le4nr^22^{-\ell-1}\le2r^32^{-\ell}$, which is $\le\tfrac14$ for $\ell\ge3\log_2r+3$. ✓
- The hypothesis is that the **whole** low family is a disjoint union of single-support clusters.

(Prop 19.3 is honestly labelled conditional on the angle hypothesis. I agree with that label.)

## Route 40 Part 10

**Prop 36.1 (threshold $\min(1,4N^22^{-s})$): Correct.**
- Full-support pieces on $S$ have overlaps $2^{-s/2}$ (nondegenerate) or $0$ (twisted), and $\lvert g_i\rvert\le2^{-s/2}$.
- When $N2^{-s/2}\le\tfrac12$, Gershgorin gives $\le2N2^{-s}\le4N^22^{-s}$. Otherwise the bound is trivial. ✓

**Prop 36.2 (one coset, codimension $\le a$, radical $\le\rho$): Correct.**
- In-coset overlaps are $\le2^{-(\max m-\rho)/2}\le2^{-(s-a-\rho)/2}$, and the overlap with $e_0^C$ is $2^{-s/2}$.
- The span lies in $\ell^2(C)$, so $\lVert Pe_0\rVert^2=2^{s-d}\lVert Pe_0^C\rVert^2$. ✓

**Prop 37.1 (32.2\* false): Correct** as a conditional statement, and now unconditional via route 42's Thm 17.1. The point piece is admissible: it has a trivially nondegenerate relative phase, and it meets each full phase in one point, so the pair is pure-$Z$.

**Prop 37.2 (chain with the raised split $\ell\ge3\log_2r+\beta+\log_2(8C)$): Correct**, provided **$\beta$ is independent of $\ell$**.
- Route 23 Thm 22.1 allows any $\ell\ge2\log_2r+1$.
- Prop 24.2 needs high-pair overlaps $\le2^{-(\ell+1)/2}\le1/(2r)$. ✓
- Prop 24.1's exponent $\kappa$ grows linearly in $\ell/\log r$ but stays $O(1)$. ✓
- $e(D)=O(\log^2m)$. ✓
- Flats above the band are handled by mass, with total $\le r^22^{\ell-d}$. ✓
- **Remark (checked; this matters):** for heavy pieces ($m_i\ge d-\log_2(4n)$ with $d>\ell\ge d_i$), the stick-out $d_i-m_i<\log_2(4n)$. So $\rho\le1+2\log_2(4n)$ and $a\le\log_2(4n)$ are indeed independent of $\ell$. For light pieces this fails ($\rho$ can reach about $2\ell$), so $\beta$ can be $\ell$-independent only for heavy families. See the last section.

**Lemma 38.1 (energy inequality): Correct.**
- $\lvert G_{ij}\rvert^2\le2^\rho\lvert B_i\cap B_j\rvert2^{-m_i-m_j}$ for intersecting pairs, $0$ otherwise.
- $\sum_{i,j}\lvert B_i\cap B_j\rvert2^{-m_i-m_j}=\sum_x\mu(x)^2$, with diagonal $\sum_i2^{-m_i}$. ✓
- (It is an inequality, not an identity.)

**Cor 38.2: Correct** in its main claim: energy $\le2^{-\rho-2}$ gives $\lVert G-I\rVert\le\tfrac12$ and capture $\le2N2^{-d}$.
- The interpretive sentence "some point has weight $\Omega(2^{-\rho/2})$" does not follow. From $\sum\mu^2\le\max\mu\cdot\sum\mu=N\max\mu$ one gets only $\max_x\mu(x)\ge2^{-\rho-2}/N$. Wording fix.

## Route 40 Part 11

**Thm 39.1 (coset-class structures, capture $\le30n^22^{a+\rho}2^{-d}$): Correct in its conclusion; one intermediate estimate is wrong, and a hypothesis must be read globally.**

Checked:
- *Big classes.* $N_c>2^{(s_c-a-\rho)/2}/2$ gives $2^{s_c}<4N_c^22^{a+\rho}$, so $\lvert U_{\rm big}\rvert\le4n^22^{a+\rho}$, and $\lVert P_{\rm big}e_0\rVert^2\le\lvert U_{\rm big}\rvert2^{-d}$. ✓
- *Orthogonal splitting.* $\mathrm{span}=\mathrm{span}(\text{big})\oplus\mathrm{span}(w)$, so the two projections add. ✓
- *$G_{\rm small}$.*
  - In-class Gershgorin gives $\succeq\tfrac12$ per block.
  - A cross pair $i\in c$, $j\notin c$ has $\dim(B_i\cap B_j)\le\dim(B_j\cap C_c)\le m_j-\tau$. So $\dim(L'_i+L'_j)\ge m_i+\tau$ and $\lvert G_{ij}\rvert\le2^{-(\tau-\rho)/2}\le1/(8n)$.
  - Row sums give $\le\tfrac18$, hence $G_{\rm small}\succeq\tfrac38I$. ✓
  - **Hypothesis fix:** this uses $\mathrm{rad}_{ij}\le\rho$ for **cross-class** pairs too, while the definition states $\rho$ only in-class. Read $\rho$ as the global in-flat radical bound (as in Lemma 38.1).
- *$\mathrm{Gram}(P_{\rm big}\tau)$.* Its norm is at most its trace, $\le\sum_j\sum_{c\ \rm big}\lvert B_j\cap C_c\rvert2^{-m_j}\le n^22^{-\tau}\le\tfrac1{64}$. So $\mathrm{Gram}(w)\succeq\tfrac15I$. ✓
- **The overlap step is wrong as written.** $\lvert\langle w_j|e_0\rangle\rvert\le2^{-d/2}+\sqrt{n2^{-\tau}}\cdot2n2^{(a+\rho)/2}2^{-d/2}$. The second term equals $2n^{3/2}2^{(a+\rho-\tau)/2}2^{-d/2}$. Under $\tau\ge\rho+2\log_2(8n)$ it is $\tfrac14n^{1/2}2^{a/2}\cdot2^{-d/2}$, which is **not** $\le2^{-d/2}$ unless $a+\log_2n\le4$.
- **Fix (no new hypothesis needed).** Sum squares directly:
$$\sum_j\lvert\langle w_j|e_0\rangle\rvert^2\le2n2^{-d}+8n^42^{a+\rho-\tau}2^{-d}\le\big(2n+\tfrac18n^22^{a}\big)2^{-d}.$$
  Hence the small part is $\le5(2n+\tfrac18n^22^a)2^{-d}$, and the total is $\le(4n^22^{a+\rho}+10n+\tfrac58n^22^a)2^{-d}\le15n^22^{a+\rho}2^{-d}$.
- **The theorem stands (with $C=15$).** Alternatively require $\tau\ge a+\rho+3\log_2n+2$ to keep the original chain of inequalities.

**Lemma 40.1 (bounded-degree webs): Correct.** Overlaps are $\le2^{-(\mu-\rho)/2}$, then Gershgorin, then capture $\le2n2^{-d}$.

**Conj 40.2 for $\tau=1$ (claimed via the classical theorem): Plausible.** For $m$-spaces pairwise meeting in dimension $m-1$: either all contain a common $(m-1)$-space (a star) or all lie in a common $(m+1)$-space. This is the standard dichotomy. The "$O(1)$ loss" then follows via Thm 39.1 or the fat case.

## Does the chain now need only Conj 40.2? **Not as stated.** Here is what it needs.

**What is proved.** Route 23's Thms 22.1, 23.1, Props 24.1/24.2, 31.1 (refereed 58), plus Prop 37.2 (this file). So $\chi(D^n_2)\ge\tfrac23n-O(\log n)$ follows from:

> **32.2$^\sharp$.** There are $C$ and $c_0$ such that in every residual, for every band flat $F$ ($d>\ell$) and the post-R5 restricted pieces inside it, $\lVert P\hat s_F\rVert^2\le C\,r^2\,2^{\beta}\,2^{-d}$ with $\beta\le c_0\log_2r$, **with $\beta$ not depending on $\ell$**. The split is raised to $\ell=3\log_2r+\beta+\log_2(8C)$.

32.2$^\sharp$ is proved for:
- single-coset clusters (Props 36.1/36.2);
- coset-class structures (Thm 39.1);
- bounded-degree families (Lemma 40.1);
- low-energy families (Cor 38.2);
- single and disjoint clusters (route 42 Thm 18.2 / Cor 19.1).

**Why "only Conj 40.2" is not yet a proof.** Conj 40.2 covers families in which **every** piece has high near-parallel degree. To reach 32.2$^\sharp$ one also needs:
1. **Mixtures.** A general family can be partly bounded-degree, partly dense web, partly coset-classed. The existing results are proved for each pure type. Combining them needs a block-Schur **decomposition lemma**, like Thm 39.1's big/small split: parts that are mutually transverse ($\tau\ge\rho+2\log_2(8n)$), each part handled by its own bound.
2. **Light pieces.** Pieces of dimension $<d-\log_2(4n)$ are harmless alone (Prop 30.1), but mixed with heavy pieces they can enter the span. Their $\rho$ (stick-out up to $\ell$) is not $\ell$-independent. So the heavy/light split needs a **dimension gap** (as in route 42 Thm 5.2) or a separate argument. Staircases, which occupy every dimension window, are exactly what defeats the naive split.
3. **The fat alternative at Kerdock scale.** Conj 40.2's second alternative (a common fat direction) is handled by route 23 Thm 40.1 only at small multiplicity. At Kerdock-scale multiplicity it should follow from route 42 Thm 12.1 (averaged coset bound) plus Prop 36.1 applied locally on $W$-cosets. The local radicals are $\le(m-w)+\rho=O(\tau+\rho)$, and the result is capture $\le4\,\mathbb E_C[q_C^2]2^{-w}\cdot2^{O(\tau+\rho)}\lesssim n^22^{O(\tau+\rho)}2^{-d}$. I checked this outline; it is **not written out** in any route.

**Precise statement of what remains (my formulation).**

> **Conj 40.2$'$ (decomposition).** For every post-R5 family of $n\le r$ pieces inside a band flat $F$, there is a partition into parts $\mathcal P_1,\dots,\mathcal P_k$ such that:
> - (i) pieces in different parts are $\tau$-transverse, with $\tau\ge\rho+2\log_2(8n)$;
> - (ii) each part is one of: a single-coset class of codimension $\le a$; a fat class (common direction $W$ with $\dim L'_i-w\le a$); a bounded-degree family (Lemma 40.1); or a family of total support $\le n^22^{a}$;
> - (iii) $a,\rho=O(\log r)$, independent of $\ell$.

Conj 40.2$'$ ⇒ 32.2$^\sharp$ by the block-Schur argument of Thm 39.1 together with items 1–3. Conj 40.2 is the combinatorial core of (ii), namely the dense-web case. But items 1–3, and especially the light/heavy mixing (item 2), are **additional unproved steps**.

## Verdict

- **Correct:**
  - route 42 **Thm 17.1** (32.2\* false, unconditional), **Lemma 18.1, Thm 18.2** (charge $4p^2$; sharp up to $8$, not $32$), **Cor 19.1**;
  - route 40 **Prop 36.1, Prop 36.2, Prop 37.1** (now unconditional via 42 Thm 17.1), **Prop 37.2** (needs $\beta$ independent of $\ell$, which holds for heavy families), **Lemma 38.1** (an inequality), **Cor 38.2** (main claim), **Lemma 40.1**.
- **Gap-fixable:**
  - **Thm 39.1:** the overlap estimate "$\le2\cdot2^{-d/2}$" is false under the stated $\tau$. Summing squares directly gives capture $\le15n^22^{a+\rho}2^{-d}$, so the theorem holds. $\rho$ must bound cross-class radicals too.
  - Cor 38.2's interpretive sentence.
  - Route 42's tightness constant.
- **Wrong:** none of the proved statements. **The coordinator's unified "32.2\*\*" ($Kr2^{-d}$, in `REPORT.md` and `61` §2) is false.** Replace it by 32.2$^\sharp$ ($Cr^22^{\beta}2^{-d}$, $\beta=O(\log r)$ independent of $\ell$, split $\ell\ge3\log_2r+\beta+O(1)$).
- **"The whole chain needs only Conj 40.2": not established.** What is needed is 32.2$^\sharp$. It is proved for coset-class, single- and disjoint-cluster, bounded-degree and low-energy families. The remaining step is the decomposition statement Conj 40.2$'$, whose dense-web core is Conj 40.2. It must also handle mixtures, light/heavy pieces without a dimension gap, and Kerdock-scale fat classes (outlined above, not written).
