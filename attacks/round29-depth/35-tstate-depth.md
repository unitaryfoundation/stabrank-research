# Route 35: pi-adic depth of T-state decompositions (round 29)

Status: DONE (2026-10-10). The pi-adic depth of the T state is twice the cat-pair varpi-depth minus a parity bit (Proved). Ground truth: $e^{\min}_\pi(t_n)=0,0,3,0$ for $n\le4$ (complete lists), $\le2$ for $n=5,6$, $5$ on the rank-9 spans of $T^{\otimes7}$. The round-24 closure mechanism forces no depth for $t_n$ (Proved). So a direct T-state exchange route has nothing to stand on, and the route has to go through the layers.

## 0. Conventions and definition

$K=\mathbb Q(\omega)$, $\omega=\zeta_8=e^{i\pi/4}$, $\mathcal O=\mathbb Z[\omega]$, $\pi=1-\omega$, $v=v_\pi$ with $v(\pi)=1$. Since $2$ is totally ramified, $(\pi)$ is the only prime above $2$, $N_{K/\mathbb Q}(\pi)=\Phi_8(1)=2$, so $v_\pi(x)=v_2(N_{K/\mathbb Q}(x))$ for $x\in K^\times$; $v_\pi(2)=4$, $v_\pi(1+i)=2$, and $v_\pi|_{\mathbb Q(i)}=2v_\varpi$ (S0100's $v$). $\mathcal O_{(\pi)}=R\oplus R\omega$ is free over $R=\mathbb Z[i]_{(\varpi)}$.

**Definition 0.1 (pi-adic depth of a T-state decomposition).** $t_n=\sum_{x}\omega^{|x|}e_x\in\mathcal O^{2^n}$ (so $T^{\otimes n}=2^{-n/2}t_n$). A stabilizer state is written unnormalised $s=\tau\mathbf 1_A$ with $\tau$ a $\mu_4$-valued Clifford phase, as in S0100 (any other representative with entries in $\{0\}\cup\mathcal O^\times$ differs by a unit of $\mathcal O$, so valuations below do not depend on the choice). For linearly independent stabilizer states $B$ with $t_n=\sum_{s\in B}c_ss$, $c_s\in K$: $d_\pi(B)=\max(0,-\min_sv_\pi(c_s))$; for a stabilizer-spanned $\mathbb Q(i)$-space $V$ with $t_n\in V\otimes K$, $e^{\min}_\pi(V,t_n)=\min_Bd_\pi(B)$ over stabilizer bases of $V$, and $e^{\min}_\pi(t_n)$ = min over $V$ with $\dim V=\chi(T^{\otimes n})$. Scaling $t_n$ by $2^{n/2}$ is the only normalisation choice; with the normalised $T^{\otimes n}$ every depth shifts by $2n$ in $\pi$-units, so the unnormalised convention is the meaningful one (it is the one of S0100 for $\mathbf 1_{\Lambda_k}$).

## 1. Relation to the R-depth and to the layers (S0221)

Write $t=t_n=t^++\omega t^-$ with $t^+=\sum_{|x|\,\mathrm{even}}i^{|x|/2}e_x$ (the unnormalised $\mathrm{cat}_n$, S0002) and $t^-=\sum_{|x|\,\mathrm{odd}}i^{(|x|-1)/2}e_x$; both lie in $\mathbb Z[i]^{2^n}$.

**Lemma 1.1 (Proved).** $t^-=C_1t^+$ with $C_1=X_1S_1^\dagger$ (a monomial Clifford with $\mu_4$ entries). *Proof.* $CT=\omega^{-1}T$ for $C=XS^\dagger$ ($S^\dagger(|0\rangle+\omega|1\rangle)=|0\rangle+\omega^{-1}|1\rangle$, then $X$), so $C_1t=\omega^{-1}t$; $C_1$ anticommutes with $Z^{\otimes n}$, so it maps $t^+=\Pi_+t$ to $\Pi_-C_1t=\omega^{-1}\Pi_-t=\omega^{-1}\cdot\omega t^-$. $\square$

**Proposition 1.2 (Proved).** Let $V\subseteq\mathbb Q(i)^{2^n}$ be stabilizer-spanned. (a) $t\in V\otimes K$ iff $t^+\in V$ and $t^-\in V$; so every rank-attaining span for $T^{\otimes n}$ contains $\mathrm{cat}_n$ and $C_1\mathrm{cat}_n$, and the coefficients of a decomposition of $\mathrm{cat}_n$ lie in $\mathbb Q(i)$. (b) For a stabilizer basis $B$ of $V$, $c_s(t)=a_s+\omega b_s$ with $a_s=c_s(t^+)$, $b_s=c_s(t^-)\in\mathbb Q(i)$, and
$$v_\pi(c_s)=2\min(v_\varpi(a_s),v_\varpi(b_s))+[v_\varpi(a_s)=v_\varpi(b_s)].$$
Hence with $e=\max(e(B,t^+),e(B,t^-))$ ($\varpi$-depths, S0100): $d_\pi(B)=2e-\delta$, $\delta\in\{0,1\}$, $\delta=1$ iff $e>0$ and every $s$ with $\min(v(a_s),v(b_s))=-e$ has $v(a_s)=v(b_s)$. (c) $L_V\otimes\mathcal O_{(\pi)}/L_S(V)\otimes\mathcal O_{(\pi)}\cong\bigoplus_i\mathcal O/\pi^{2a_i(V)}$: the $\pi$-adic Smith exponents of a span are twice the $R$-exponents, and $e^{\min}_\pi(V,t)=\min\{d:\pi^dt\in L_S(V)\otimes\mathcal O_{(\pi)}\}$ (S0101 over the DVR $\mathcal O_{(\pi)}$; a lattice-maximal $R$-basis stays lattice-maximal after base change). *Proof.* (a) $\{1,\omega\}$ is a basis of $K/\mathbb Q(i)$ and $V\otimes K=V\oplus\omega V$. (b) If $v(a)\ne v(b)$ the two terms have different (even) $\pi$-valuations. If $v(a)=v(b)=m$, write $a=\varpi^ma'$, $b=\varpi^mb'$ with $a',b'\in R^\times$; $a'+\omega b'=(a'+b')+(\omega-1)b'$ with $v_\pi(a'+b')\ge2$ (both $\equiv1\bmod\varpi$) and $v_\pi((\omega-1)b')=1$, so $v_\pi=2m+1$. (c) $\mathcal O_{(\pi)}$ is free over $R$, so $-\otimes_R\mathcal O_{(\pi)}$ preserves saturation and Smith forms; $\varpi=\pi^2\cdot$unit. $\square$

So the $\pi$-depth of a $T$-state decomposition is, up to the parity bit $\delta$, twice the simultaneous $\varpi$-depth of the pair $(\mathrm{cat}_n,C_1\mathrm{cat}_n)$; it is odd exactly when cancellation between the two cat parts occurs at the deepest coefficient. A cat-adapted decomposition (every term supported in one weight-parity class) has $\delta=0$.

**Proposition 1.3 (Proved; the layer relation).** (i) (S0221 direction) If $\mathbf 1_{\Lambda_k}$ has decompositions of $\varpi$-depth $e_k$, then $t$ has one with $\le\sum_k\chi(D^n_k)$ terms and $\pi$-depth $\le2\max_ke_k$. (ii) (converse) Let $L_j=\sum_{k\equiv j\ (8)}\mathbf 1_{\Lambda_k}$ and $p_c=(|0\rangle+i^c|1\rangle)^{\otimes n}$. Then
$$L_j=\tfrac18\Big(\sum_{b\ \mathrm{odd}}\omega^{-bj}\,(S^{(b-1)/2})^{\otimes n}t+\sum_{c=0}^{3}\omega^{-2cj}p_c\Big),$$
since $(S^{(b-1)/2})^{\otimes n}t=\sum_x\omega^{b|x|}e_x$. So a decomposition of $t$ with $M$ terms and $\pi$-depth $d$ in a span $V$ gives the span $V'=\sum_aS^{\otimes a}V+\langle p_c\rangle$ of dimension $\le4M+4$ with $L_j\in\pi^{-(d+12)}L_S(V')$, i.e. $e^{\min}(V',L_j)\le\lfloor d/2\rfloor+6$ ($\varpi$-units; $v_\pi(1/8)=-12$; S0101 for the passage from a generating set to a lattice-maximal basis). For $n\le7$, $L_j=\mathbf 1_{\Lambda_j}$.

The converse is lossy in both rank (factor 4) and depth (additive 6): depth information flows cleanly from layers to $T$, not back. The exact invariant attached to $T$ itself is the pair $(t^+,t^-)$ of Prop 1.2.

## 2. Computations: T^2..T^7

**Table 2.0.** $\pi$-units for depths; exponents of $L_V/L_S(V)$ over $R$ (the $\pi$-adic ones are twice these, S1301(d)); "decs" = decompositions examined (bases inside the spans).

| target | rank | spans / decs examined | rays | $R$-exponents | depth distribution ($d_\pi$) | $e^{\min}_\pi(V,t)$ | min over spans |
|---|---|---|---|---|---|---|---|
| $t_1$ | 2 | 1 / 1 (trivial) | 2 | $[0,0]$ | $0$ | 0 | 0 |
| $t_2$ | 2 | 1 / 1 (complete) | 2 | $[0,0]$ | $0$ | 0 | 0 |
| $t_3$ | 3 | 16 / 16 (complete) | 3 | $[0,0,2]$ | $3^{16}$ | 3 | **3** |
| $t_4$ | 4 | 225 / 449 (complete) | 4 (209 spans), 8 (16) | $[0^4]$ (121 spans), $[0^3,2]$ (88), $[0,0,2,2]$ (16) | $0^{121}2^{232}4^{64}6^{32}$ | 0 (121 spans), 2 (104) | **0** |
| $t_5$ | 6 | 3 span types / 3375+15+16 | 18; 10; 6 | $[0^4,2,2]$ | $2$; $2$; $3$ | 2; 2; 3 | $\le2$ |
| $t_6$ | 6 | 2 constructions / 2 (QPG, recursion) | 6 | $[0^4,2,2]$ | $2$ | 2 | $\le2$ |
| $t_7$ | 9 ($\chi\in[7,9]$) | SA 1/1; recursion 16/16 | 9; 9 | $[0^5,1,2,2,3]$; $[0^4,2^4,4]$ | $5$; $5$ | 5; 5 | ($\le5$ at rank 9) |
| $\mathrm{cat}_6$ | 3 | 1 / 1 (QPG) | 3 | $[0,0,2]$ | $\varpi$: 1 | $\varpi$: 1 | $\le1$ |
| $\mathrm{cat}_7$ | 6 | 1 / 1 | 6 | $[0^4,2,2]$ | $\varpi$: 1 | $\varpi$: 1 | $\le1$ |

(The two $n=6$ constructions give spans with identical invariants; whether they are the same span was not checked.)

Library `scripts/r29_35_lib.py` (exact: Gaussian rationals for the two cat parts, Prop 1.2(b) for $v_\pi$, every $v_\pi$ cross-checked against $v_2(N_{K/\mathbb Q})$ computed on $\mathbb Z[\zeta_8]$ 4-vectors; rays and $R$-Smith exponents by `sigma_and_amax` of `scripts/r26_04_amax.py`; $e^{\min}_\pi(V,t)$ = min over **all** stabilizer bases inside $\Sigma(V)$, and separately over the lattice-maximal ones).

**Computed 2.1 (self-tests).** `uv run --with numpy python scripts/r29_35_small.py`: stabilizer counts $6,60,1080$; Lemma 1.1 checked for $n=1,2,3,5$; formula of Prop 1.2(b) agrees with the norm on 3000 random pairs; $v_\pi(2)=4$, $v_\pi(1+i)=2$, $v_\pi(1-\omega)=1$.

**Computed 2.2 ($n=2$).** The unique decomposition $t_2=(|00\rangle+i|11\rangle)+\omega(|01\rangle+|10\rangle)$: 2 rays, exponents $[0,0]$, $d_\pi=e^{\min}_\pi=0$.

**Computed 2.3 ($n=3$, complete).** `uv run --with numpy python scripts/r29_35_enum3.py`: exhaustive float search over all $1080$ states finds $16$ triples, all exactly verified (round 10's count). The 16 spans are distinct, each has exactly $3$ rays (so one basis), $R$-exponents $[0,0,2]$ ($\pi$-exponents $[0,0,4]$), and $d_\pi=e^{\min}_\pi(V,t_3)=3$ in every case, with $\varpi$-depths $(e(t^+),e(t^-))=(2,2)$: the parity bit $\delta=1$ fires (Prop 1.2(b)), so the depth is **odd**. Hence $e^{\min}_\pi(t_3)=3$.

**Computed 2.8 ($n=4$, complete).** `scripts/r29_35_enum4.py` under the watchdog (log `attacks/round29-depth/logs/r29_35_enum4.log`, 103 min, peak 0.21 GiB) reproduces round 10 exactly: $225$ four-dimensional stabilizer spans containing $t_4$, $9$ orbits of sizes $3,6,16,16,24,32,32,48,48$ under $\langle C_i,S_4,S^{\otimes4}\circ\mathrm{conj}\rangle$, $209$ spans with $4$ rays and $16$ with $8$, $449$ optimal decompositions. Exact data per orbit (orbits listed by size; the group preserves all invariants, and the log confirms constancy on orbits up to the swap $t^+\leftrightarrow t^-$):

| orbit size | rays | $R$-exponents | $e^{\min}_\pi(V,t_4)$ | $(e(t^+),e(t^-))$ min | decompositions: $d_\pi$ |
|---|---|---|---|---|---|
| 3, 6, 32, 32, 48 (121 spans) | 4 | $[0,0,0,0]$ | **0** | $(0,0)$ | $0$ (121) |
| 16 | 4 | $[0,0,2,2]$ | 2 | $(1,1)$ | $2$ (16) |
| 24, 48 | 4 | $[0,0,0,2]$ | 2 | $(1,0)$ or $(0,1)$ | $2$ (72) |
| 16 (the 8-ray spans) | 8 | $[0,0,0,2]$ | 2 | $(1,0)$ or $(0,1)$ | $2$ (144), $4$ (64), $6$ (32) |

So $e^{\min}_\pi(t_4)=0$: $121$ of the $225$ rank-attaining spans have $L_S(V)=L_V$ and contain $t_4$ with unit-integral coefficients (among them the three products of the $n=2$ decomposition). The depth distribution over the 449 decompositions is $\{0:121,\,2:232,\,4:64,\,6:32\}$; the only basis-dependence occurs in the 8-ray spans, where one span carries bases of depth $2,4,6$ (the deep-chain phenomenon of S0055: presented depth is meaningless, $e^{\min}$ is $2$). All depths at $n=4$ are even ($\delta=0$ throughout; for these spans the deepest coefficient always comes from only one cat part).

**Computed 2.4 ($n=5$, rank $6=\chi$; 21 constructions, 3 span types).** `uv run --with numpy python scripts/r29_35_big.py t5`. (a) The contraction recursion S0014 with $m=1$, $\langle\mathrm{cat}_2|(T\otimes\mathrm{cat}_6)$, and the restrictions $x_1=0$, $x_1=1$ of the QPG decomposition of $t_6$ (below): a span with $18$ rays, $3375$ stabilizer bases, $R$-exponents $[0^4,2,2]$; $d_\pi=2$ in **every** one of the $3375$ bases, $(e(t^+),e(t^-))=(1,1)$, so $\delta=0$. (b) Restrictions $x_2=0$, $x_2=1$: a span with $10$ rays, $15$ bases, exponents $[0^4,2,2]$, all depths $2$. (c) The $16$ products $T^{\otimes3}$-decomposition $\otimes$ $T^{\otimes2}$-decomposition: $6$ rays, exponents $[0^4,2,2]$, $d_\pi=3$. Hence $e^{\min}_\pi(t_5)\le2$; over the known spans the minimum is $2$.

**Computed 2.5 ($n=6$, rank $6=\chi$).** `uv run --with numpy python scripts/r29_35_big.py t6`. The QPG decomposition in cat-adapted form $t_6=\mathrm{cat}_6+\omega C_1\mathrm{cat}_6$ (terms $s_j$, $C_1s_j$, $s_j$ the three QPG terms of Section 3) and the recursion $\langle\mathrm{cat}_2|(T^{\otimes2}\otimes\mathrm{cat}_6)$: each $6$ rays, one basis, exponents $[0^4,2,2]$, $d_\pi=e^{\min}_\pi=2$, $\varpi$-depths $(1,1)$; also confirmed by the lattice formula of Prop 1.2(c) (`lattice_emin`: an $R$-basis of $L_S$ by valuation-pivoted elimination). Prop 5.1 explains the value $2$ (Section 5). The SA-found mixed-lift decompositions of round 11 were not stored and are not covered.

**Computed 2.6 ($n=7$, rank $9$, the round-11 SA decomposition).** On the box: `python3 -u scripts/r29_35_big.py t7sa` (data module `scripts/r29_35_t7data.py` written from `attacks/round11-fibre-sa/n7/T7_rank9_exact.json` by `uv run --with numpy python scripts/r29_35_big.py mkt7`), log `~/stabrank-research/logs/r29_35_t7sa.log`. The span has exactly $9$ rays (one basis), $R$-exponents $[0^5,1,2,2,3]$ ($a_{\max}=3$, and an odd exponent: the span is not real, S0763(b)), $d_\pi=e^{\min}_\pi(V,t_7)=5$ (lattice formula agrees), $\varpi$-depths $(3,3)$, parity bit $\delta=1$.

## 3. cat_6, cat_7

**Computed 3.1.** `uv run --with numpy python scripts/r29_35_big.py cat`. In the unnormalised convention ($t^+_6=\sum_{|x|\ \mathrm{even}}i^{|x|/2}e_x$) QPG's identity reads $t^+_6=2(|0^6\rangle-i|1^6\rangle)+\frac{i-1}2\mathbf 1_{\mathrm{ev}}-\frac{1+i}2(-1)^{e_2(x)}\mathbf 1_{\mathrm{ev}}$ (coefficient valuations $2,-1,-1$; checked exactly). Its span has $3$ rays, $R$-exponents $[0,0,2]$, and $e^{\min}(V,\mathrm{cat}_6)=1$ ($\varpi$-units; $\pi$-depth $2$). $\mathrm{cat}_7=\mathrm{cat}_6\otimes|0\rangle+i\,(C_1\mathrm{cat}_6)\otimes|1\rangle$ (Lemma 1.1; the new qubit last) gives an optimal ($\chi(\mathrm{cat}_7)=6$, S0012) decomposition with $6$ rays, exponents $[0^4,2,2]$, $e^{\min}(V,\mathrm{cat}_7)=1$. Note the odd value $1$: the QPG span is not real ($|0^6\rangle-i|1^6\rangle$), so S0763(c) does not apply, unlike the 18 layer witnesses of S0726 (values $0$ or $2$ only). Only these decompositions of $\mathrm{cat}_6$, $\mathrm{cat}_7$ are known in the repository; no complete list exists.

**Computed 2.7 ($n=7$, rank $9$, the recursion S0014).** Box: `python3 -u scripts/r29_35_big.py t7rec`, log `~/stabrank-research/logs/r29_35_t7rec.log`: $\langle\mathrm{cat}_2|(T^{\otimes3}[k]\otimes\mathrm{cat}_6)$ for the 16 optimal decompositions $T^{\otimes3}[k]$ of Computed 2.3. Each span: $9$ rays, one basis, $R$-exponents $[0^4,2^4,4]$ ($a_{\max}=4$), $d_\pi=e^{\min}_\pi=5=3+2$, $\varpi$-depths $(3,3)$. (Values for all 16 in the log; see the table.) Caveat: $7\le\chi(T^{\otimes7})\le9$, so these spans are not known to be rank-attaining.

## 4. Comparison with demo D (forced depth n/4)

**Proposition 4.1 (Proved; depth along the QPG recursion).** $t_{m+4}=\langle\mathrm{cat}_2|_{(m,1)}(t_m\otimes t^+_6)$ holds exactly in the unnormalised convention ($\langle\mathrm{cat}_2|=\langle00|-i\langle11|$ on the last qubit of $t_m$ and the first of $t^+_6$). Hence if $t_m$ has a decomposition with $M$ terms and $\pi$-depth $d$, then $t_{m+4}$ lies in a stabilizer span $V'$ of dimension $\le3M$ with $e^{\min}_\pi(V',t_{m+4})\le d+2$. Starting from $t_1$ ($d=0$, rank 2), $t_2$ ($0$, rank 2), $t_3$ ($3$, rank 3): $t_{4l+r}$ has spans of dimension $\le\chi(T^{\otimes r})3^l$ with $\pi$-depth $\le d_r+2l$, i.e. $\pi$-depth $\le\frac n2+O(1)=2\log_3(\mathrm{rank})+O(1)$.
*Proof.* Entry at $(y,z)$: $t_m(y0)t^+_6(0z)-i\,t_m(y1)t^+_6(1z)=\omega^{|y|+|z|}$ for $|z|$ even (first term) and $-i\,\omega^{|y|+1}i^{(|z|+1)/2}=\omega^{|y|+|z|}$ for $|z|$ odd. With $t_m=\sum_kd_ku_k$ and the QPG decomposition $t^+_6=\sum_ja_js_j$ ($\min v_\pi(a_j)=-2$, Computed 3.1), $t_{m+4}=\sum_{j,k}d_ka_j\lambda_{kj}\tilde u_{kj}$ where $\langle\mathrm{cat}_2|(u_k\otimes s_j)=\lambda_{kj}\tilde u_{kj}$, $\tilde u_{kj}$ a unit-entry stabilizer state (contraction with a stabilizer bra) and $\lambda_{kj}\in\mathbb Z[i]$ (an entry of a $\mathbb Z[i]$-vector over a unit). So $\pi^{d+2}t_{m+4}$ lies in the $\mathcal O$-span of the $\tilde u_{kj}$, inside $L_S(V')\otimes\mathcal O$; apply S1301(d). $\square$

Computed 2.7 shows the bound $d+2$ is attained at $m=3$, and Computed 2.4(a) at $m=1$.

**Comparison.** Demo D (S0157 Description) is Prop 5.1 for full-support pieces: forced $\pi$-depth $\ge n$ ($v_2$-depth $n/4$). No known optimal decomposition is full-support (round 10's orbit tables: every decomposition of $T^{\otimes3}$ has a two-point GHZ piece, every one of $T^{\otimes4}$ has a piece of support $\le8$; the QPG pieces $|0^6\rangle-i|1^6\rangle$ and their $C_1$-images are two-point states), and their depth is far below $n$:

(table in Section 2)

So: the depth of the known optimal decompositions is **not** growing like $n$ (or $n/4$ in $v_2$-units); it is small and non-monotone ($e^{\min}_\pi(t_n)=0,0,3,0$ for $n=1,\dots,4$ from complete lists, $\le2,\le2$ for $n=5,6$), and along the only infinite family with exponential rank (the QPG recursion) it is at most $n/2+O(1)$, logarithmic in the rank and attained. Demo D's "forced $n/4$" is a statement about a class of decompositions (full support) that rank-attaining decompositions avoid; Prop 5.1 shows small pieces are exactly what removes the forcing.

## 5. A direct T-state exchange route: analogue of S0620 / 04 Thm 4.2

Setting: $t=t_n=\sum_lc_l\tau_l\mathbf 1_{A_l}$, $d_l=\dim A_l$, $d=\max(0,-\min v_\pi(c_l))$. Lemma 4.1 of `attacks/round24-k5/04-slack.md` (refereed through S0052/S0620) in $\pi$-units: a Clifford Gauss sum over a $g$-flat has $v_\pi\ge2g$; with a degree-$\le k$ twist $(-1)^P$, $v_\pi\ge4g/k$.

**Lemma 5.0 (Proved; T-Gauss sums).** For an affine $f$-flat $F$ and a Clifford phase $\sigma$ on $F$, $v_\pi\big(\sum_{x\in F}t(x)\overline{\sigma(x)}\big)\ge f$; with an extra twist $(-1)^{P}$, $\deg P\le k$, $k\ge4$: $\ge4f/k$. For $F=\mathbb F_2^n$, $\sigma=1$ the sum is $(1+\omega)^n$, of valuation exactly $n$ ($N(1+\omega)=\Phi_8(-1)=2$).
*Proof.* $t(x)=\prod_j(1+(\omega-1)x_j)=\sum_R(\omega-1)^{|R|}\mathbf 1[x_R=1]$ with $x_j$ the $0/1$ coordinate functions. $\{x\in F:x_R=1\}$ is empty or a sub-flat of dimension $\ge f-|R|$, on which $\bar\sigma$ (times the twist) is again a Clifford phase (twisted). So the $R$-term has valuation $\ge|R|+2\max(0,f-|R|)\ge f$, resp. $\ge|R|+\frac4k\max(0,f-|R|)\ge\frac{4f}k$ for $k\ge4$. $\square$

**Proposition 5.1 (Proved; covering bound, the exact form of demo D).** For every affine flat $F$ and Clifford phase $\sigma$ on $F$,
$$d\ \ge\ 2\min\{\dim(A_l\cap F):\ A_l\cap F\ne\emptyset\}\ -\ v_\pi\Big(\sum_{x\in F}t(x)\overline{\sigma(x)}\Big).$$
In particular $d\ge2\min_ld_l-n$, so a decomposition into full-support states has $\pi$-depth $\ge n$, i.e. $2$-adic denominators $\ge2^{n/4}$: this is the user's demo D (S0157 Description), with "$n/4$" in $v_2$-units. Conversely, by Lemma 5.0 the right side is at most $\dim F\le n$: **no test of this kind forces $\pi$-depth above $n$**, and it forces nothing unless every piece meeting $F$ meets it in more than half of $\dim F$ (plus the excess valuation of the target sum).
*Proof.* Pair the decomposition with $\bar\sigma\mathbf 1_F$: $\sum_Ft\bar\sigma=\sum_lc_l\sum_{A_l\cap F}\tau_l\bar\sigma$, each inner sum a Clifford Gauss sum on $A_l\cap F$; take valuations. $\square$

Example: for the QPG decomposition of $t_6$ (Section 3) take $F=\{x_2=1,x_3=0\}$, which misses both two-point pieces; the four parity pieces meet it in dimension $3$ and $\sum_Ft=\omega(1+\omega)^4$ has valuation $4$, so $d\ge2$: Prop 5.1 is **tight** there (computed $d=e^{\min}_\pi=2$).

**Proposition 5.2 (Proved; the closure mechanism of 04 Thm 4.2 forces nothing for $t_n$).** Run the proof of 04 Thm 4.2 with any test $p=p_1p_2$, $p_1$ of degree $\le k$ ($k\ge4$) vanishing on the union $U$ of the low pieces, $p_2$ a product of $a$ affine forms, and the Lemma 4.1 estimate for the high pieces ($d_l>T$): the right side has valuation $\ge-e+\frac4k(T+1-a)-4$ after scaling by $\pi^e$, the left side is $\pi^e\sum_xp(x)t(x)$. By Lemma 5.0 applied on the flat $\{p_2=1\}$ (dimension $\ge n-a$) and $p=\frac12(1-(-1)^{p_1})$ there, $v_\pi(\sum_xp\,t)\ge\frac4k(n-a)-4$. A contradiction needs $e+v_\pi(\sum p\,t)<\frac4k(T+1-a)-4$, hence $e<\frac4k(T+1-n)\le0$: impossible for every $T\le n-1$, every $U$, every $p$. $\square$

*Why.* For the layer, $p_2$ isolates a point $y$ of $\Lambda_k\setminus U$ with only $a=\lceil\log_2\binom nk\rceil$ affine forms, and the target side is the unit $\mathbf 1_{\Lambda_k}(y)$: the holes of the target make the left side shallow. The $T$ state has no holes ($N=2^n$, $a_N=n$): isolating a point costs $a=n$ forms (then the high pieces restrict to points and Lemma 4.1 gives nothing), and any test supported on a large flat sees a $T$-Gauss sum that is exactly as divisible as the Gauss sum of a full-dimensional piece (Lemma 5.0). In the language of S0620: the count $N=\binom nk$ is replaced by $2^n$, $a_N=n$, and the threshold $T\ge a_N-1+\frac k2(e+3)$ exceeds the largest possible piece dimension $n$ for every $e\ge0$; the inequality $M\,D_k(\cdot)\ge N$ is vacuous. For $k\le3$ (per-variable valuation $\min(1,4/k)=1$ on the target side) the same computation forces only $d\gtrsim2T-n$ from pieces of dimension $T>n/2$, which is Prop 5.1 again.

**Consequence (Proved, as a statement about the method).** A direct $T$-state version of the exchange route needs a depth-forcing theorem of the form "$\dim V\le f(n)\Rightarrow e^{\min}_\pi(V,t_n)\ge g(n)$" with $g\to\infty$; the Gauss-sum/closure toolbox gives none (Props 5.1, 5.2: forced depth comes only from large pieces and is capped at $n$). Any such theorem must use the cancellation between weight classes, i.e. pass through the layers: by Prop 1.3(ii) the layer classes $L_j$ inherit $\varpi$-depth $\le\lfloor d/2\rfloor+6$ in a span of dimension $\le4M+4$, and the layer engine S0620 then applies to $L_j$ (for $n\le7$, $L_j=\mathbf 1_{\Lambda_j}$; for $n\ge8$ $L_j$ is a sum of $\lceil(n+1-j)/8\rceil$ layers, and whether the proof of S0620 extends to such class sums is a **Question**: the isolating step needs $a=\lceil\log_2|\mathrm{supp}L_j|\rceil$, which is about $n-3$, so probably not). The working version is the existing route through the exact transfer S0302/S0303 (a single layer inside $T^{\otimes m}$, $m\approx4n$), so the orthogonal route collapses onto it.

## 6. Commands

All from the repo root; scripts import `scripts/r26_04_amax.py` (unchanged).
- `uv run --with numpy python scripts/r29_35_small.py` (self-tests, $n=2$; 2 s)
- `uv run --with numpy python scripts/r29_35_enum3.py` ($n=3$ complete; 10 s)
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_35_enum4.py > attacks/round29-depth/logs/r29_35_enum4.log 2>&1 &` ($n=4$ complete: port of round 10's `t4_step1.py`, `t4_complete.py`, `t4_close.py` with a self-generated list of the 36720 states, then exact data on every span and decomposition)
- `uv run --with numpy python scripts/r29_35_big.py cat` / `t6` (seconds) / `t5` (about 20 min: 3375 bases enumerated exactly per 18-ray span)
- `uv run --with numpy python scripts/r29_35_big.py mkt7` (writes `scripts/r29_35_t7data.py` from the round-11 JSON), then `rsync -a scripts/r29_35_lib.py scripts/r29_35_big.py scripts/r29_35_enum3.py scripts/r29_35_t7data.py scripts/r26_04_amax.py stabrank-r28:~/stabrank-research/scripts/` and on the box `python3 -u scripts/r29_35_big.py t7sa` / `t7rec` (logs `~/stabrank-research/logs/r29_35_t7sa.log`, `r29_35_t7rec.log`; minutes).

## 7. Proposed cards (cards-35/, ids S1300-S1319; S1310-S1319 unused)

- S1300 definition: $d_\pi$, $e^{\min}_\pi$ for $t_n$ over $\mathbb Z[\zeta_8]$.
- S1301 proposition (proved): cat-pair formula, parity bit, $\pi$-exponents $=2\times$ $R$-exponents.
- S1302 proposition (proved): layers to $T$ (depth $\le2e$) and back (mod-8 classes, $4M+4$, $\lfloor d/2\rfloor+6$).
- S1303 proposition (proved): covering bound, the exact demo D; capped at $n$.
- S1304 computation: $n=2,3,5,6,7$. S1305 computation: $n=4$ complete. S1306 computation: $\mathrm{cat}_6$, $\mathrm{cat}_7$.
- S1307 proposition (proved): the closure mechanism forces no depth for $t_n$.
- S1308 proposition (proved): the QPG recursion adds at most $2$ (attained).
- S1309 question: growth of $e^{\min}_\pi(t_n)$.
No old card changes status (S0157 is already refuted; S1303 is the exact form of the demo D remark in its Description), so there is no SETTLES.md.

## Hand-back

Results (all depths in $\pi$-units, $v_\pi(2)=4$; exact arithmetic):
1. **Proved (S1301).** $t_n=\mathrm{cat}_n+\omega C_1\mathrm{cat}_n$ with $C_1=X_1S_1^\dagger$. A span contains $T^{\otimes n}$ iff it contains both cat parts. $d_\pi=2e-\delta$, where $e$ is the simultaneous $\varpi$-depth of the pair and $\delta\in\{0,1\}$ a parity bit. Smith exponents over $\mathcal O_{(\pi)}$ are twice those over $R$, so everything reduces to $\mathbb Z[i]$; no twist is needed.
2. **Proved (S1302).** Layers give $T$-depth $\le2\max_ke_k$. Conversely, a $T$-decomposition gives the mod-8 layer classes in a span of dimension $\le4M+4$ with $\varpi$-depth $\le\lfloor d/2\rfloor+6$. The relation is lossy in that direction only.
3. **Computed (S1304, S1305, S1306).** $e^{\min}_\pi(t_n)=0,0,3,0$ for $n=1,2,3,4$ (complete: 1, 16, 449 decompositions; the 225/9/449 count of round 10 reproduced). Values are $\le2$ for $n=5,6$ (21 rank-6 constructions of $T^{\otimes5}$, including one 18-ray span where all 3375 bases have depth 2; QPG and recursion for $T^{\otimes6}$). The rank-9 spans of $T^{\otimes7}$ (SA, and 16 recursions) give $5$, with $a_{\max}=3$ resp. $4$. $\mathrm{cat}_6$, $\mathrm{cat}_7$: $e^{\min}=1$ ($\varpi$), an odd value, possible because the QPG span is not real. Every known span has $a_{\max}\le4$ and $\le18$ rays.
4. **Comparison with demo D.** Proved (S1303): full-support decompositions have $d_\pi\ge n$, which is demo D's $n/4$ in $v_2$-units. No test of this kind forces more than $n$, and small pieces defeat it; the bound is tight on QPG $T^{\otimes6}$ ($d=2$). The optimal decompositions are never full-support, and their depth does not grow like $n$: it is $0$ or $\le3$ up to $n=6$. Along the QPG recursion it is $\le n/2+O(1)=2\log_3(\mathrm{rank})+O(1)$ and attained (S1308, Proved).
5. **Proved (S1307).** The analogue of 04 Thm 4.2 / S0620 fails for full-support unit targets. Every degree-$k$ test ($k\ge4$) has a target-side $T$-Gauss sum of valuation $\ge\frac4k(n-a)-4$, which is never below the high-side bound. The threshold $a_N-1+\frac k2(e+3)$ with $a_N=n$ exceeds every piece dimension. The layer engine works because of the holes; $T$ has none.

What this says about the dichotomy: nothing new against it. The target-specific lever must be applied to layers (or to a single layer inside $T^{\otimes m}$ via S0302/S0303), not to $T^{\otimes n}$. On $T^{\otimes n}$ itself there is essentially no depth (S1309 asks whether it stays bounded).

Next steps: (a) store and measure the round-11 mixed-lift rank-6 decompositions of $T^{\otimes5}$, $T^{\otimes6}$ (rerun the fibre annealer and save the terms) to turn the $\le2$ into values over more spans; (b) Question: does S0620's proof extend to the mod-8 class sums $L_j$ of S1302 (probably not: isolating a point costs about $n-3$ forms)?

Needs from other routes: none. Route 06/08 data (layers $e^{\min}\in\{0,2\}$) is consistent with S1302(i): the layer-sum spans give $T$-depth $\le4$.
