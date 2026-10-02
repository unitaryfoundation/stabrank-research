# Route 63: consolidated proof of the conditional bound $\chi(D^n_2)\ge(\tfrac12+c/\log n)\,n-O(\log n)$

Refereed by routes 56, 62, 68, 69 (2026-09-26); conditional only on hypothesis (T) (§6), which is implied by the earlier (SL$_\kappa$).

Assembled from `21-slope.md` (Parts III–VI), `23-hybrid.md` (§1, §3, §9), `33-referee-phase2.md` §7, `56-referee-pairblock.md` and `39-referee-slope.md` §6, taking the shortest correct path. Pure reasoning.

**Status marks.**
- **[ref]**: refereed correct (route 56 or 33).
- **[new]**: new write-up of a refereed argument (checked by route 68).
- (Theorem 6.1, formerly [62], was refereed correct by route 62 and is now marked [ref].)

**Main Theorem.** Assume hypothesis (T) (§6); it is implied by the split lemma (SL$_\kappa$). Then there are constants $c,C>0$ with
$$\chi(D^n_2)\ \ge\ \Big(\tfrac12+\frac{c}{\log_2n}\Big)n-C\log_2n\qquad\text{for all }n\ge2 .$$
Hypothesis (T) is used only when a move-free stage (case (i) of §7) has a huge block of middle size, $c_1m/\log_2m<b<m-c_3m/\log_2m$. Every other case is proved unconditionally.

## 1. Setting and basic facts

**Notation.**
- $\psi_{m,\gamma}=D^m_2+\gamma\delta_0$ on $\mathbb F_2^m$ ($\gamma\in\mathbb C$), and $N=\binom m2$.
- A decomposition is $\psi=\sum_{k\le r}c_k\hat s_k$ with $\hat s_k=2^{-d_k/2}\omega_k\mathbf 1_{A_k}$, $A_k=v_k+U_k$, $d_k=\dim U_k$.
- For each term, $u\sim_kv\iff e_u+e_v\in U_k$ is an equivalence relation on $[m]$. Its nontrivial classes are the term's **classes**, and $C_k(u)$ denotes the class of $u$.

**(E) Even terms [ref].** $\tfrac12(1+Z^{\otimes m})$ fixes $\psi_{m,\gamma}$ and maps stabilizer states to stabilizer states or $0$. So optimal decompositions may be taken with all $U_k$ even codes, and then $\mathrm{Even}(C)\subseteq U_k$ for every class $C$.

**(L4.4) Edges on a flat [ref] (`21` Lemma 4.4, `23` Lemma 3.1).** The weight-2 points of $p+U$ are one of:
- all within-class pairs (iff $p\in U$);
- a disjoint union of complete bipartite blocks $A\times B$ over a **matching** of parts, the parts being classes and singletons.

**(Fid) Fidelity [ref] (`23` Cor 3.2).** For every edge set $E'\subseteq\Lambda_2$ and stabilizer state $\hat s$: $\lvert\langle\mathbf 1_{E'}|\hat s\rangle\rvert\le15/\sqrt{32}$.

## 2. Moves and rates

All moves act on an optimal even decomposition of $\psi_{m,\gamma}$, each gives $\chi(\psi_{m,\gamma})\ge k+\chi(\psi_{m-j,\gamma'})$, and the table records $k$ kills for $j$ vertices.

| move | condition | $(k,j)$ | $\lvert\gamma'-\gamma\rvert$ | source |
|---|---|---|---|---|
| R1 | some $A_k\subseteq\{x_i=1\}$; restrict $x_i=0$ | $(1,1)$ | $0$ | `23` 6.4, 9.1 [ref] |
| R5 | a Hermitian Pauli $g$ with $X$-part $a\ne0$ has $g\hat s_k=\sigma\hat s_k$ for $\ge2$ terms, same $\sigma$; apply $\Pi_{-\sigma g}$, then restrict 3 coordinates of $\mathrm{supp}\,a$ ($\lvert a\rvert\ge4$) or $x_a=x_b=0$ ($a=e_a+e_b$) | $(\ge2,3)$ / $(\ge2,2)$ | $0$ / $1$ | `23` 16.1, `46` [ref] |
| cross kill | $C_k(u)\ne C_l(u)$, both nontrivial, for some terms $k\ne l$ and vertex $u$ | $(2,3)$ | $\le3$ | `21` Thm 10.2, `56` §2 [ref] |
| block double kill | two terms active on a class $B$ ($\lvert B\rvert\ge3$) with $a^{\mathsf T}M_{kl}a'=0$ for some $a,a'\in\mathrm{Even}(B)$ of weight 2 sharing one vertex | $(2,3)$ | $\le3$ | `21` Lemma 15.1, `56` §6–7 [ref] |

R5 contains (R2) and (R2$'$) of route 23 (non-orthogonal pairs sharing a stabilizer).

**Rates.** Every move has $k/j\ge\tfrac23$, and $\gamma$ drifts by at most 1 per deleted vertex.

**(Fact) What move-freeness gives [ref] (`23` Lemma 9.2, `56` §5).** If no R5 move applies, every non-orthogonal pair is pure-$Z$, with
$$\lvert\langle\hat s_k|\hat s_l\rangle\rvert=2^{-\dim(U_k+U_l)/2}\le2^{-\max(d_k,d_l)/2}.$$
In particular, with $D_0=2\log_2(2r)$ and $\theta=1/(2r)$, every term with $d_k>D_0$ overlaps every other term by $<\theta$.

**(BC) Block-coherence [ref] (`21` Cor 10.3).** If no cross kill applies, nontrivial classes of different terms are equal or disjoint. So all classes are blocks of one disjoint family $\mathcal B$. A block is **active** in term $k$ if it is a class of $k$.

## 3. The reset

**(Reset) [ref].** $\chi(\psi_{m,\gamma})\ge\chi(D^m_2)-1$, since $D^m_2=\psi_{m,\gamma}-\gamma\delta_0$.

**Runs [new; this reorganises `56` §1].** Start from $(m,0)$ with an optimal decomposition. Apply moves while the current size $m'$ satisfies $m'\ge m/2$. By the drift bound, $\lvert\gamma'\rvert\le m-m'\le m'$ throughout. A run ends in one of three ways:
- (i) at a move-free stage with $m'\ge m/2$ and $\lvert\gamma'\rvert\le m'$;
- (ii) at the first stage with $m'<m/2$ (then $m'\ge m/2-3$), where we use (Reset): $\chi(\psi_{m',\gamma'})\ge\chi(D^{m'}_2)-1$;
- (iii) at a small $m'<m_0$ (absorbed into constants).

All structural theorems below are applied only in case (i), i.e. with $\lvert\gamma\rvert\le m$.

## 4. Pair-blocks and moderate blocks: Theorems 4.2 and 4.4

**Lemma 4.1 (coverage) [ref] (`21` Prop 12.2(a), Lemma 16.1; `56` §4, §8).** Take a move-free block-coherent decomposition. Let $c_k$ be the number of active pair-blocks of term $k$, and let the blocks of size $\ge3$ have size $\le s_0$ and total size $m_L\le m$. Then
$$e_k\le c_k+\tfrac m2+x_k,\qquad\sum_kx_k\le2s_0m_L\le2s_0m .$$
Here $e_k$ is the number of edges in $A_k$ (route 21 has $3s_0m_L$; $2$ suffices).

*Proof.* Use (L4.4) with charges:
- 2 per active pair-block, $\tfrac12$ per singleton;
- a type-(ii) piece $A\times B'$ with $A$ a large active block costs $\le s_0\lvert A\rvert$;
- type (i) costs $\le s_0\lvert A\rvert/2$ per active large block.

Each large block is active in $\le2$ terms (Lemma 5.1 below). $\square$

**Theorem 4.2 (pair-blocks) [ref] (`21` Thm 14.1 with `56` §5, improvement $\delta=\tfrac14$).** For $m\ge m_0$, every move-free block-coherent decomposition of $\psi_{m,\gamma}$ with $\lvert\gamma\rvert\le m$ and all blocks of size $\le2$ has
$$r\ \ge\ \Big(\tfrac12+\frac{0.02}{\ln m}\Big)m .$$

*Proof.* Suppose $r\le(\tfrac12+\epsilon)m$ with $\epsilon=0.02/\ln m$. Put $g=\lceil2\log_2r\rceil+6$.
1. **Structure.** Every edge lies in some support, so $\sum_ke_k\ge N$, and Lemma 4.1 (with $x_k=0$) gives $\sum_kc_k\ge N-\tfrac m2r\ge(\tfrac14-\tfrac\epsilon2)m^2-\tfrac m2$. Let $h=\#\{k:c_k\ge m/4\}$. Since $c_k\le m/2$, $\sum c_k\le h\tfrac m2+(r-h)\tfrac m4$, hence $h\ge(\tfrac12-3\epsilon)m-2$. So the **others** (terms with $c_k<m/4$) number $\le4\epsilon m+2$. Every non-other has $d_k\ge c_k\ge m/4$, since disjoint active blocks give independent directions.
2. **Empty window.** The intervals $I_j=(D_0+jg,D_0+(j+1)g]$ with $D_0+(j+1)g<m/4$ number $J\ge(m/4-D_0)/g-1\ge m/(8\log_2m+30)$ for large $m$. Only others can have dimension in $\bigcup I_j$, and $4\epsilon m+2<J$ for large $m$, since $0.02/\ln m<\ln2/(32\ln m)$. So some $I_j$ is empty. Put $T_0=D_0+jg$, $L=\{d_k\le T_0\}$, $H=\{d_k>T_0+g\}$. These partition the terms, and $L\subseteq$ others.
3. **$H$ is well-conditioned.** By (Fact), each row of $G_{HH}$ has off-diagonal sum $<r\theta=\tfrac12$, so $\lambda_{\min}(G_{HH})\ge\tfrac12$.
4. **Little mass on $L$'s supports.** With $U_L=\bigcup_LA_l$: $\mu_H=\sum_{k\in H}\lVert\Pi_{U_L}\hat s_k\rVert^2\le\lvert H\rvert\lvert L\rvert2^{T_0}2^{-T_0-g}\le r^22^{-g}\le2^{-6}$.
5. **Coefficient bound.** Write $f_H=\sum_Hc_k\hat s_k$. Since $f_L=0$ off $U_L$: $\tfrac12\lVert c_H\rVert^2\le\lVert f_H\rVert^2\le\lVert\psi\rVert^2+\mu_H\lVert c_H\rVert^2$. So $\lVert c_H\rVert^2\le2.07(N+\lvert\gamma\rvert^2)\le2.07(N+m^2)$.
6. **Many edges avoid $U_L$.** Each term covers $\le m$ edges (Lemma 4.1), so $E'=\Lambda_2\setminus U_L$ has $\lvert E'\rvert\ge N-(4\epsilon m+2)m\ge N/2$.
7. **Fidelity.** On $E'$, $f_H=\psi=1$, so $\lvert E'\rvert\le\lVert c_H\rVert\big(\tfrac{225}{32}\lvert H\rvert\big)^{1/2}$ by (Fid). Hence $\lvert H\rvert\ge\dfrac{N^2/4}{2.07\cdot\tfrac{225}{32}(N+m^2)}\ge m^2/350>r$ for $m>350$. Contradiction. $\square$

**Lemma 5.1 is used in Lemma 4.1; it is stated in §5.**

**Theorem 4.4 (moderate blocks) [ref] (`21` Thm 16.2 with `56` §9).** There are $c_1,c_2>0$ such that for $m\ge m_0$: every move-free block-coherent decomposition of $\psi_{m,\gamma}$ with $\lvert\gamma\rvert\le m$ and all blocks of size $\le s_0:=c_1m/\log_2m$ has
$$r\ \ge\ \Big(\tfrac12+\frac{c_2}{\log_2m}\Big)m .$$

*Proof.* As Theorem 4.2, with Lemma 4.1 in full.
- Step 1: $\sum c_k\ge N-\tfrac m2r-2s_0m$, so the others number $\le4(\epsilon+2s_0/m)m+2$. This is $<J$ for $\epsilon=c_2/\log_2m$ and $s_0=c_1m/\log_2m$ with $c_1,c_2\le1/300$, say.
- Step 6: $\sum_{k\in L}e_k\le\lvert L\rvert m+2s_0m\le N/2$.
- Steps 2–5 and 7 use only dimensions, supports, (Fact) and (Fid). $\square$

## 5. Large blocks carry at most two terms

**Lemma 5.1 [ref] (`21` Lemma 15.1, `56` §7).** In a decomposition admitting no block double kill, every block $B$ with $\lvert B\rvert\ge3$ is active in at most two terms.

If it is active in exactly two terms $k,l$, their relative Hessian restricted to $\mathrm{Even}(B)$ is the dot product. That is exactly the relative Hessian of the sieve pair $\tfrac12(\mathbf 1\pm(-1)^{e_2})$ on $\mathrm{Even}(B)$. The two terms may differ arbitrarily outside $\mathrm{Even}(B)$ (`56` caveat 5).

*Proof.* For $a\in\mathrm{Even}(B)\subseteq U_k$, the killers of $k$ with $X$-part $a$ are $(a,b_k(a)+c)$ with $c\in U_k^\perp$. The form $B_k(a,a')=a'\cdot b_k(a)$ is well defined and symmetric. Killers of $k,l$ with $X$-parts $a,a'$ commute iff $a^{\mathsf T}M_{kl}a'=0$, where $M_{kl}=B_k+B_l$. These forms satisfy $M_{kl}+M_{lj}=M_{kj}$.
- For three active terms and $a=e_u+e_v$, $a'=e_u+e_w$, the three values cannot all be 1. A zero value is a block double kill (via `21` Lemma 1.1).
- For two terms, "$=1$ whenever $\lvert a\cap a'\rvert=1$" forces $\beta(e_{12},e_{12})=0$ (from $e_{23}=e_{12}+e_{13}$). Then $\beta$ agrees with the dot product on the basis $\{e_{1j}\}$. $\square$

Call a block **huge** if $\lvert B\rvert>s_0=c_1m/\log_2m$. There are fewer than $\log_2m/c_1$ huge blocks, each carried by 1 or 2 terms (the **carriers**) of dimension $\ge\lvert B\rvert-1$.

## 6. Near-global blocks, and the split hypothesis

**Theorem 6.1 (G1) [ref] (`21` Thm 19.3, refereed in `62`).** There are $c_3,c_4>0$ such that for $m\ge m_0$: if a move-free optimal decomposition of $\psi_{m,\gamma}$ ($\lvert\gamma\rvert\le m$) has a block $B$ with $b=\lvert B\rvert\ge m-c_3m/\log_2m$, then
$$r\ \ge\ \Big(\tfrac12+\frac{c_4}{\log_2m}\Big)m .$$

*Proof sketch (route 21 §19). The items formerly marked "(check)" were all verified in route 62.*
- **Slice.** For $T\subseteq B$ with $\lvert T\rvert=4$, let $F_T=\{x_T=1_T,\ x_{[m]\setminus B}=0\}$. Every point of $F_T$ has weight $\ge4$, so $\psi\vert_{F_T}=0$. So the non-carriers (**correctors**) sum on $F_T$ to minus the carriers' contribution $h$.
- **Correctors are matchings on the slice.** A non-carrier's classes on $B$ are singletons, and restriction only shrinks the direction space. By (L4.4), in $y=x-1_T$ its weight-2 points in $B\setminus T$ form a matching: $\le(b-4)/2$ of them. Covering $p$ of them forces dimension $\ge p-1$.
- **What the carriers leave (Lemma 19.2).**
  - If the carriers restrict to an odd coset, then $r\ge b-1$.
  - With one carrier on the even coset, two carriers on different cosets (the odd one vanishes there), two carriers of different moduli, or two carriers of equal modulus whose ratio is not $\pm1$: $h\ne0$ on all of $V_{\rm even}(B)$. So all $y$-edges must be covered, and $r-2\ge b-5$ (route 62 fix (i)).
  - With two carriers of equal modulus, $h(x)=0$ iff $e_2(x)+\ell(x)=c_0$ ($\ell$ affine; Lemma 5.1). Since $e_2(1_T+y)\equiv e_2(y)$ for $\lvert T\rvert=4$ **(check)**, a $y$-edge must be covered iff $\ell(y)=c_0+\ell(1_T)$.
    - If $\ell\vert_B$ is non-constant, $T$ can be chosen so that the larger class, of size $\ge\tfrac12\binom{b-4}2$, must be covered **(check: choice of parity of $\ell(1_T)$)**.
    - If $\ell\vert_B$ is constant, $r\ge b-5$.
- **Tightness (bichromatic case).** Suppose $r\le(\tfrac12+\epsilon)m$. Summing corrector deficits,
$$\sum_j\big(\tfrac{b-4}2-\mathrm{cov}_j\big)\le(b-4)\big(\tfrac{m-b}4+\tfrac{\epsilon m}2+\tfrac14\big).$$
  So all but $(m-b)+2\epsilon m+1$ correctors cover $\ge(b-4)/4$ slice edges, hence have dimension $\ge m/5$ **(check)**.
- **Window + fidelity.** Now apply Theorem 4.2 steps 2–7 with "others" meaning dimension $<m/5$ (at most $(c_3+2c_4)m/\log_2m+1$ of them). In step 6, each $L$-term covers $\le b/2$ edges inside $B$, and at most $(m-b)m$ edges touch $[m]\setminus B$ **(check)**. Contradiction for small $c_3,c_4$. $\square$

**Hypothesis (T) (middle huge blocks; open, route 56's (G2) in its weakest needed form).** There are $c_T,C_T>0$ such that for $m\ge m_0$ the following holds. If a move-free optimal decomposition of $\psi_{m,\gamma}$ ($\lvert\gamma\rvert\le m$) has a huge block $B$, $b=\lvert B\rvert$, with $c_1m/\log_2m<b<m-c_3m/\log_2m$, then
$$r\ \ge\ \Big(\tfrac12+\frac{c_T}{\log_2m}\Big)m-C_T .$$

**The earlier form (SL$_\kappa$) implies (T).** (SL$_\kappa$) is the split lemma $r\ge\chi(D^b_2)+\chi(D^{m-b}_2)-\kappa$. Together with the induction below and the split arithmetic of `56` §13, it gives (T). Route 69 showed that (T) is all the induction uses.

**Status (route 69).** (T) is proved in these cases:
- no term has a product piece and all large blocks have size $\le(\tfrac12-C'/\log m)m$ (route 64);
- a single-carrier or monochromatic block of size $\ge(\tfrac12+c/\log m)m+4$ (route 57);
- an empty dimension window in $[D_0,\sqrt s-2-g]$ (route 66);
- $\ge\Delta$ pure terms (route 57).

**Status line: open only for thick product pieces (route 71).** A thick product piece is a type-(ii) term matching two blocks, both of size $>c'm/\log m$. Every other configuration is proved by route 64 §1–5, refereed in route 71.

## 7. The induction

Let $\varphi(x)=\tfrac x2+\tfrac{cx}{\log_2x}$ and $h(m)=\varphi(m)-C_1-C_2\log_2m$, with $c=\min(c_2,c_4,c_T,\tfrac1{12})/2$, $C_2=1$, and $C_1\ge C_T$ large.

**Theorem 7.1 [new arithmetic, based on `21` §18 and `56` §13].** Assume (T), and Theorem 6.1. Then $\chi(D^m_2)\ge h(m)$ for all $m$. This is the Main Theorem.

*Proof.* Strong induction on $m\ge2$. For $2\le m<2m_0$ choose $C_1$ so that $h(m)\le0$. This base range also covers end case (iii) of §3, which can occur only when $m<2m_0$. For $m\ge2m_0$, run from $(m,0)$ (§3), and let $(m',\gamma')$ be the end stage.

**Moves along the run.** A move deleting $j$ vertices at size $x$ kills $k$ terms, and
$$\varphi(x)-\varphi(x-j)\le j\Big(\tfrac12+\tfrac c{\log_2(x-j)}\Big)\le k,$$
since $k\ge1,2,2$ for $j=1,2,3$ and $c/\log_2x\le\tfrac16$. Hence $\chi(D^m_2)\ge\varphi(m)-\varphi(m')+\chi(\psi_{m',\gamma'})$.

**End case (ii).** Here $m'<m/2$, and by (Reset) and induction $\chi(\psi_{m',\gamma'})\ge h(m')-1$. So
$$\chi(D^m_2)\ge\varphi(m)-C_1-C_2\log_2m'-1\ge h(m),$$
because $\log_2m'\le\log_2m-1$ and $C_2=1$.

**End case (i): move-free, $m'\ge m/2\ge m_0$, $\lvert\gamma'\rvert\le m'$.** The decomposition is block-coherent by (BC).
- *No huge block:* Theorem 4.4 gives $\chi(\psi_{m',\gamma'})\ge(\tfrac12+\tfrac{c_2}{\log_2m'})m'\ge\varphi(m')$.
- *A huge block with $b\ge m'-c_3m'/\log_2m'$:* Theorem 6.1 gives $\ge\varphi(m')$.
- *Otherwise (middle huge block):* (T) gives $\chi(\psi_{m',\gamma'})\ge(\tfrac12+\tfrac{c_T}{\log_2m'})m'-C_T\ge\varphi(m')-C_1\ge h(m')$, since $c\le c_T/2$ and $C_1\ge C_T$.
  - (If one instead assumes (SL$_\kappa$): induction gives $h(b)+h(m'-b)-\kappa$. With $s=\min(b,m'-b)\ge\min(c_1,c_3)m'/\log_2m'$, the surplus $\varphi(b)+\varphi(m'-b)-\varphi(m')\ge cs/(\log_2s\log_2m')\ge c\min(c_1,c_3)m'/\log_2^3m'$ exceeds $C_1+C_2\log_2m'+\kappa$. So again $\ge h(m')$.)

In every sub-case $\chi(\psi_{m',\gamma'})\ge h(m')$, so $\chi(D^m_2)\ge\varphi(m)-\varphi(m')+h(m')\ge h(m)$. $\square$

**Remarks.**
- **Where the hypothesis enters.** (T) is used only in case (i) when the move-free stage has a huge block of middle size. All other cases use only refereed results: Thms 4.2, 4.4, 6.1 and Lemma 5.1.
- **What remains.** Only (T) for thick product pieces (route 71).
- **Small cases.** The optimal decompositions of $D^5_2$ and $D^6_2$ are global sieves ($B=[m]$). The theorem is asymptotic, and $m_0$ is in the thousands (`56` §5).
- **Points to check [new].**
  - The run formulation of the reset (§3). It replaces `56` §1's schedule and needs only the drift bound $\le1$ per vertex.
  - The split arithmetic of case (i). The $\log^3$ margin absorbs $C_2\log m$; it needs $s\gtrsim m/\log m$, which the huge/near-global thresholds provide.
