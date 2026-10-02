# Route 02: the adversary zoo on $\Lambda_3$ and $\Lambda_5$

**Status:** DONE (2026-09-27). Best exponent found $a=1$ at $k=3$ and $k=5$ (constants $16/15$ and $1$); no Kerdock-type amplification on the layer in any tested class; residual = drifting covers. See Hand-back. Pure reasoning; Read/Write/Edit only. Route 04 (`04-fourier.md`) finished meanwhile. Its Lemma 2.1 ($\lvert A\cap\Lambda_k\rvert\le\binom d{\le k}$) is sharper than my Lemma 2.1 below, and its Thm 4.2 covers single-flat clusters. So my §2/§5 are kept short, and the new work focuses on multi-flat families and on 04's Conj 7.3.

Labels: **Proved** (full proof here), **Sketch**, **Conjecture**, **Refuted**.

## 0. Normalisation

- $D=D^n_k=\binom nk^{-1/2}\mathbf 1_{\Lambda_k}$. For a nonzero vector $w$ put
$$\gamma(w):=\frac{\lvert\sum_{x\in\Lambda_k}w(x)\rvert^2}{\lVert w\rVert^2},\qquad\text{so}\qquad \frac{\lvert\langle w,D\rangle\rvert^2}{\lVert w\rVert^2}=\frac{\gamma(w)}{\binom nk}.$$
- $\mathrm{cap}_M=\binom nk^{-1}\max\{\gamma(w):w\in\mathrm{span}(s_1,\dots,s_M)\}$. A single stabilizer state has $\gamma\le\rho(\Lambda_k)$, and $MF=M\rho(\Lambda_k)/\binom nk$.
- **Amplification ratio** of a family: $R:=\gamma/(M\rho)=\mathrm{cap}/(MF)$. Exponent $a$ means $R\asymp M^{a-1}$ along the family.
- Reference values (parity subcube $A_m=\{x\subseteq[m]:\lvert x\rvert\text{ odd}\}$, $\dim=m-1$, $\lvert A_m\cap\Lambda_k\rvert=\binom mk$):
  - $k=3$: $\binom m3^2/2^{m-1}$ is maximal at $m=10$: $\rho_3^{\rm par}=120^2/512=28.125$.
  - $k=5$: maximal at $m=17$: $\rho_5^{\rm par}=6188^2/65536\approx584.3$ ($m=16$: $582.3$).
  - Whether $\rho(\Lambda_3)=28.125$ for large $n$ is not known (brief: parity subcubes are extremal for $n\le8$). **Conjecture 0.1:** $\rho(\Lambda_3)=28.125$ and $\rho(\Lambda_5)=6188^2/2^{16}$. Ratios below are quoted against $\rho^{\rm par}$; against the true $\rho$ they can only be smaller.

## 1. Summary of findings (details in §2–§8)

1. **Thin-flat lemma (Proved, §2).** $\lvert A\cap\Lambda_k\rvert\le\binom{k(\dim A+1)}{k}\le(e(\dim A+1))^k$. Polynomial in $\dim A$, not $2^{\dim A/2}$ as in the paper's rigidity bound. Consequences:
   - **Polynomial dimension–coverage (Proved):** $\sum_l\binom{k(d_l+1)}k\ge(1-\delta^2)\binom nk$. So an approximant of rank $M\le n^{\beta}$ ($\beta<k$) has a term of dimension $\ge c_k\,n^{1-\beta/k}$. At $k=3,\beta=2.4$: dimension $\ge c\,n^{0.2}$; at $k=5,\beta=2.5$: $\ge c\,n^{1/2}$. (The paper has only $\Omega(\log n)$.)
   - **Any amplification needs polynomial dimension (Proved):** $R\le\max_l\lvert A_l\cap\Lambda_k\rvert/\rho$. So $R\ge M^{a-1}$ forces a term with $(e(d+1))^k\ge M^{a-1}\rho$, i.e. $d\gtrsim M^{(a-1)/k}$. Such a term has layer-mass fraction $\le(e(d+1))^k2^{-d}$, exponentially small.
2. **No Kerdock transplant inside one flat (Proved/conditional, §5).** Kerdock amplification on a flat target needs $\sim2^{d/2}$ terms of dimension $d$ against a target with $2^d$ points in the flat. On the layer a $d$-flat holds only $\mathrm{poly}(d)$ target points. Hence:
   - Fourier clusters ($\sum_{q\in S}(-1)^q$) have $\gamma\le\min(\rho N^2,(e(d+1))^k)$ and give $R\ge N^{a-1}$ ($a>1$) only for $N\le N_0(k,a)=O_k(1)$.
   - Pairwise near-orthogonal (Kerdock-type) families of dimension $\ge D$ have $R\le(e(D+1))^{2k}2^{-D}/((1-\theta)\rho)$.
   - Common-support clusters obeying round 21's point-capture bound $Cp^22^{-d}$ have $R\le\sqrt C(e(d+1))^{3k/2}2^{-d/2}/\rho=O_k(1)$, and $R\to0$ as $d\to\infty$.
   - So **Kerdock-type quadratic amplification, even where it exists, is harmless on the layer**: amplification relative to the per-dimension fidelity $f_d\approx\mathrm{poly}(d)2^{-d}$ never reaches the global $F$.
3. **Best families found (§4, §6, table §7).** $a=1$ everywhere: no family has growing $R$.
   - $k=3$: best constant $R=16/15$, from the mod-4 sieve pair on a 10-set parity subcube ($M=2$, $\gamma=60$) and its packings. This **refutes $\mathrm{cap}_M\le MF$ at $k=3$** by an odd-$k$ mechanism (Proved, modulo Conjecture 0.1 for the comparison with the true $F$).
   - $k=5$: best $R=1$ (disjoint extremisers); the sieve pair gives $R=0.9965$. The Gershgorin-type gains are $1/(1-\lvert g\rvert)$ with $\lvert g\rvert\le2^{1-m/2}$, and vanish exponentially in the extremal dimension.
4. **Exact tiles (§3).** $R=\mathrm{eff}_k/\rho$. A new two-block tile gives $\mathrm{eff}_3=14$ (Proved; paper had $12$), so $c^\ast_3\le1/14$ and $c^\ast_5\le c^\ast_2/14$. Still $R\approx0.50$ at $k=3$ and $\approx0.15$ at $k=5$: exact tiles are far below the fidelity baseline. Exact tiles give $a>1$ iff $c^\ast_k=0$, i.e. iff the conjecture fails for the exact rank. They are the exact problem itself, not a separate adversary.
5. **Verdict on the central question.** Coherent (Kerdock-type) amplification does **not** occur within any single flat, cluster or symmetric block on $\Lambda_k$ (Proved for the classes listed). Every surviving adversary must cancel the high-weight mass of **polynomial-dimension** terms **across different flats**. I found no such family and no candidate with $a>1$, let alone $a\ge3/2$ ($k=3$) or $a\ge5/2$ ($k=5$).

## 2. The thin-flat lemma and its consequences

**Lemma 2.1 (thin flats; Proved).** Let $A\subseteq\mathbb F_2^n$ be affine of dimension $d$, and $w\ge0$. Then all points of $A$ of weight $\le w$ are supported on a set $U$ of at most $w(d+1)$ coordinates. Hence
$$\lvert A\cap\Lambda_k\rvert\le\binom{k(d+1)}{k}\le(e(d+1))^k,\qquad \lvert A\cap\{\lvert x\rvert\le w\}\rvert\le\sum_{j\le w}\binom{w(d+1)}{j}.$$
*Proof.* Let $T=A\cap\{\lvert x\rvert\le w\}$, assume it is nonempty and fix $a\in T$. The vectors $t-a$ ($t\in T$) lie in the direction space of $A$, so their span has dimension $e\le d$; choose a basis $t_1-a,\dots,t_e-a$ from among them. Every $t\in T$ is $a+\sum_ic_i(t_i+a)$, so $\mathrm{supp}\,t\subseteq\mathrm{supp}\,a\cup\bigcup_i\mathrm{supp}\,t_i$. That union has at most $w(e+1)\le w(d+1)$ coordinates. For the layer, $T\cap\Lambda_k$ is a set of $k$-subsets of $U$ with $\lvert U\rvert\le k(d+1)$; also $\binom{km}{k}\le(em)^k$. $\square$

- Near-tight: the parity subcube $A_m$ has $d=m-1$ and $\binom{d+1}k$ layer points. The loss is at most $k^k$.
- **Route 04 Lemma 2.1 is sharper:** $\lvert A\cap\Lambda_k\rvert\le\binom d{\le k}$, by projecting onto an information set. Use that one. Below, $D(d):=\binom d{\le k}$. My version is kept only for its ball form, which gives the "high-dimensional states live at high weight" statement. Projection gives that too: $\lvert A\cap\{\lvert x\rvert\le w\}\rvert\le\binom d{\le w}$.
- Compare the paper's rigidity $\lvert A\cap\Lambda_k\rvert\le\sqrt{\rho_k}2^{d/2}$ (`eq:rigid`). Lemma 2.1 is stronger once $d\gtrsim2k\log_2k$, and exponentially stronger for large $d$.

**Corollary 2.2 (polynomial dimension–coverage; Proved).** Every $\delta$-approximant $\sum_{l\le M}c_ls_l$ of $D^n_k$ with $d_l=\dim\mathrm{supp}\,s_l$ satisfies
$$\sum_{l\le M}\binom{k(d_l+1)}{k}\ \ge\ (1-\delta^2)\binom nk .$$
In particular $\max_ld_l+1\ge\frac1e\big((1-\delta^2)\binom nk/M\big)^{1/k}\ge\frac{(1-\delta^2)^{1/k}\,n}{e\,k\,M^{1/k}}(1-o(1))$.
*Proof.* The paper's coverage lemma (`lem:coverage`) gives $\sum_l\lvert A_l\cap\Lambda_k\rvert\ge(1-\delta^2)\binom nk$; apply Lemma 2.1 termwise. The second form bounds each term by $(e(d_{\max}+1))^k$ and uses $\binom nk\ge(n-k)^k/k!$ with $(k!)^{1/k}\le k$. $\square$

Numbers for this round. Rank $M=n^\beta$ forces a term of dimension $\ge c_kn^{1-\beta/k}$:
- $k=3$, $\beta=2+\epsilon$: $d\ge c\,n^{(1-\epsilon)/3}$;
- $k=5$, $\beta=5/2$: $d\ge c\,n^{1/2}$;
- $k=2$, $\beta=2-\eta$: $d\ge c\,n^{\eta/2}$, against $2\eta\log_2n$ in the paper's Cor `cor:subquadratic`.

**Corollary 2.3 (amplification needs polynomial dimension; Proved).** For $w\in\mathrm{span}(s_1,\dots,s_M)$ with supports $A_l$,
$$\gamma(w)\ \le\ \lvert\mathrm{supp}\,w\cap\Lambda_k\rvert\ \le\ \sum_l\lvert A_l\cap\Lambda_k\rvert,\qquad\text{hence}\qquad R\le\frac{\max_l\lvert A_l\cap\Lambda_k\rvert}{\rho}\le\frac{(e(d_{\max}+1))^k}{\rho}.$$
*Proof.* Cauchy–Schwarz: $\lvert\sum_{\Lambda_k}w\rvert^2\le\lvert\mathrm{supp}\,w\cap\Lambda_k\rvert\cdot\lVert w\rVert^2$. $\square$

So a family with $R\ge M^{a-1}$ contains a term of dimension $d\ge\frac1e(M^{a-1}\rho)^{1/k}-1$. Such a term puts a fraction $\le(e(d+1))^k2^{-d}$ of its own mass on the layer, and a fraction $\le\sum_{j\le w}\binom{w(d+1)}j2^{-d}$ on the whole ball of radius $w$. **High-dimensional stabilizer states live at high weight**, and an amplifying family must cancel that mass almost exactly.

- At $k=3$, $a=3/2$ with $M\approx n^2$: $d\gtrsim(28M^{1/2})^{1/3}/e\approx1.1\,n^{1/3}$.
- Every bounded-dimension adversary is dead by Corollary 2.3, whatever its conditioning. This includes the plane chain / Fibonacci family of round 21 route 40 (dimension $\le2$, so $R\le4/\rho$) and the path basis ($R\le2/\rho$).

**Lemma 2.4 (junk dump; Proved).** Let $w=\sum_{l\le M}c_ls_l$ with $\lVert D-w\rVert\le\delta$, and fix a threshold $t$. Split the terms into low ($d_l\le t$) and high, $w=w_L+w_H$, and let $U=\bigcup_{\text{low}}A_l$. Then:
- $\lvert U\cap\Lambda_k\rvert\le M\binom{k(t+1)}k$ and $\lvert U\rvert\le M2^t$;
- $\lVert(D-w_H)\mathbf 1_{U^c}\rVert\le\delta$.

So off a union of $\le M$ flats of dimension $\le t$, the high part **alone** is a $\delta$-approximant. It must carry layer mass $\ge\big(1-M\binom{k(t+1)}k/\binom nk\big)^{1/2}-\delta$, and its off-layer mass outside $U$ is $\le\delta$.
*Proof.* On $U^c$ every low term vanishes, so $w=w_H$ there. $\square$

**Reading.** With $t$ chosen so that $M\binom{k(t+1)}k\le\frac14\binom nk$, i.e. $t\approx c(\binom nk/M)^{1/k}$ (polynomial), the problem becomes this: combinations of $\le M$ stabilizer states of polynomial dimension that approximate $D$ outside a "dump" $U$ made of $\le M$ lower-dimensional flats. The high terms cancel their high-weight mass either among themselves or on the dump. This is round 21's band/window structure (routes 40/42/66), but with the scales now **polynomial** instead of logarithmic. That may help, because a dimension gap of $O(\log M)$ is negligible against $t$ (§8).

## 3. Exact tiles versus approximate coherence (task item 1)

**3.1 Exact tiles (Proved).** Let $T\subseteq\Lambda_k$ with $\chi(\mathbf 1_T)=M$. Then $\mathrm{cap}_M\ge\lvert T\rvert/\binom nk$, so $R=\lvert T\rvert/(M\rho)=\mathrm{eff}_k(T)/\rho$. A packing of disjoint copies keeps $R$ fixed, so:
- exact tiles give $a>1$ iff $\mathrm{eff}_k$ is unbounded, i.e. iff $c^\ast_k=0$ (paper `prop:hypertiling`);
- that is the negation of Conjecture H for the **exact** rank on the layer.

So exact tiles are not an independent adversary. They are the exact problem, and a capture bound with $a<k/2$ would in particular prove $c^\ast_k>0$.

**3.2 A better $k=3$ tile: $\mathrm{eff}_3=14$ (Proved).** Let $B,B'\subseteq[n]$ be 7-sets with $\lvert B\cap B'\rvert\le2$, and $A_B=\{x:\mathrm{supp}\,x\subseteq B,\ \lvert x\rvert\text{ odd}\}$ (a 6-flat). By the mod-4 sieve (`lem:sieve`),
$$\tfrac12\big(\mathbf 1_{A_B}-(-1)^{e_2}\mathbf 1_{A_B}\big)=\mathbf 1[x\subseteq B,\ \lvert x\rvert\equiv3\ (4)]=\mathbf 1_{\Lambda_3(B)}+\delta_{1_B},$$
since the weights $\equiv3\pmod4$ in $[0,7]$ are $3,7$. The same holds for $B'$. The two-point set $\{1_B,1_{B'}\}$ is an affine line, so $\delta_{1_B}+\delta_{1_{B'}}$ is a stabilizer state. Hence
$$\mathbf 1_{\Lambda_3(B)}+\mathbf 1_{\Lambda_3(B')}=\text{(2 terms)}+\text{(2 terms)}-(\delta_{1_B}+\delta_{1_{B'}}),$$
and the triples of $B$ and $B'$ are distinct because $\lvert B\cap B'\rvert\le2$. This is a 70-edge 3-uniform tile of rank $\le5$, so $\mathrm{eff}_3\ge14>12$ (paper `thm:layerrecords`). Consequences:
- $c^\ast_3\le1/14$;
- $c^\ast_5\le c^\ast_2c^\ast_3$: $\le\frac3{16}\cdot\frac1{14}=\frac3{224}$ with the paper's $c^\ast_2$, or $\le\frac{19}{120}\cdot\frac1{14}=\frac{19}{1680}$ with round 21's verified $120/19$ record, i.e. $\mathrm{eff}_5\ge88.4$.

Remarks:
- Pairing junk points by lines costs $\tfrac12$ term per block. The T3 tile instead spends a full line per block, turning the junk into a fresh triple: $36/3=12$ against $35/2.5=14$.
- Cancelling more junk per term would need a 2-flat through $\ge3$ junk points $1_{B_i}$. **Lemma 3.4 (Proved):** with pairwise $\lvert B_i\cap B_j\rvert\le2$, no four junk points sum to $0$, and no three junk points plus a fresh triple or two fresh triples form a 2-flat.
  - Four 7-sets with $\sum1_{B_i}=0$ need every vertex covered an even number of times. Then $\sum_{i<j}\lvert B_i\cap B_j\rvert\ge14>6\cdot2$.
  - $\lvert B_1\triangle B_2\triangle B_3\rvert=21-2\sum\lvert B_i\cap B_j\rvert+4\lvert\cap\rvert\ge21-12=9>3$.
  - $\lvert B_1\triangle B_2\rvert\ge10>6\ge\lvert f+g\rvert$.
  
  So 14 is the ceiling of this sieve-plus-junk family with $\le2$-intersecting 7-blocks. Round 21's E-piece technology (junk on quadric zero sets) is the natural next step, but it is irrelevant to capture, since $14<\rho_3^{\rm par}=28.125$.
- **Ratios:** exact tiles give $R\le14/28.125=0.498$ at $k=3$, and $R\le88.4/584.3=0.151$ at $k=5$. The best exact constructions are **far below** the trivial capture baseline $MF$.

**3.3 When approximate clusters beat exact tiles (Proved statements plus reading).**
- For any $w$: $\gamma(w)\le\lvert\mathrm{supp}\,w\cap\Lambda_k\rvert\cdot\lVert w\mathbf 1_{\Lambda_k}\rVert^2/\lVert w\rVert^2$ (Cauchy–Schwarz on the layer). So an approximant trades layer coverage against its **on-layer mass fraction** $\mu(w)=\lVert w\mathbf 1_\Lambda\rVert^2/\lVert w\rVert^2$. It is not required to be exact.
- Already at $M=1$ this wins: an exact rank-1 tile has $\le2^k$ points (flats inside a layer are boxes, `lem:flatlayer`), while a single state reaches $\gamma=\rho_k$ ($28.1>8$ at $k=3$; $584>32$ at $k=5$). The gain factor is $\rho_k/2^k=2^{\Theta(k)}$, a **constant**.
- Approximation beats exact tiles by constant factors, through junk tolerance and non-uniform values. It beats them by a **growing** factor only if $\gamma(w)/(M\,\mathrm{eff})\to\infty$.
  - By Cor 2.3 that needs terms whose layer coverage $\lvert A\cap\Lambda\rvert$ grows, hence growing dimension, hence on-layer fraction $\le\mathrm{poly}(d)2^{-d}\to0$ per term.
  - So $\mu(w)$ stays bounded below only if the terms' off-layer masses cancel coherently. That is exactly the Kerdock phenomenon: on flats, $\sum_{q\in S}(-1)^q=2^\sigma\mathbf 1_{Z_S}$ cancels everything off $Z_S$.
- **Saturation (Proved).** A vector $w$ with on-layer fraction $\mu(w)$ has $\lvert\langle w,D\rangle\rvert^2/\lVert w\rVert^2\le\mu(w)$. So a $\delta$-approximant has $\mu\ge(1-\delta)^2$-ish: near-full capture needs **near-exact** (junk-light) approximants. Junk-tolerant families saturate. The sieve vectors of §4 have $\mu=1/2$, so the packing of §6.1 captures $\le\frac12$ through them. Its full span can add only the $O(2^{-9})$ cross-overlaps at weight-1 points.

## 4. Symmetric single-block families: the exact optimum, and a $16/15$ gain at $k=3$

**4.1 Setting.** Fix an $m$-set $B$. Consider stabilizer states supported on $\mathbb F_2^B\times0$ whose ray is $S_B$-invariant.
- For $m\ge3$ the character must be trivial: a transposition fixing $x$ forces $s(x)=-s(x)$ otherwise.
- So $s(x)=f(\lvert x\rvert)$ on an $S_B$-invariant flat. The invariant flats are $\{0\}$, $\{1_B\}$, $\{0,1_B\}$, the even and odd subcubes, and $\mathbb F_2^B$.
- An invariant quadratic phase on such a flat depends only on $\lvert x\rvert\bmod4$: it is generated by $i^{\lvert x\rvert}$ and $(-1)^{e_2}$, by Lucas (round 15; 04 §7.2).

Hence the span of all such states is $\mathrm{span}\{\mathbf 1_{\{\lvert x\rvert\equiv r\ (4)\}}\ (r=0..3),\ \delta_0,\ \delta_{1_B}\}$ (padded).

**Proposition 4.2 (exact symmetric capture; Proved).** The best $\gamma$ achievable by $S_B$-invariant stabilizer states is
$$\gamma_{\rm sym}(m)=\frac{\binom mk^2}{S_k(m)-[m\equiv k\ (4)]},\qquad S_r(m)=\sum_{j\equiv r\ (4)}\binom mj=2^{m-2}+2^{m/2-1}\cos\frac{\pi(m-2r)}4 .$$
*Proof.* Project $\mathbf 1_{\Lambda_k(B)}$ onto the span above. The four classes are orthogonal, and only class $r\equiv k$ meets $\Lambda_k$. The point $1_B$ can be removed when it lies in that class; $0$ never does for $k\ge1$. The formula for $S_r$ is the roots-of-unity filter with $(1+i)^m=2^{m/2}e^{i\pi m/4}$. $\square$

Values:
- **$k=3$** ($S_3$): $m=8$: $49$; $m=9$: $58.8$; **$m=10$: $120^2/240=60$**; $m=11$: $165^2/495=55$; $m=12$: $47.3$.
- **$k=5$** ($S_1$): $m=15$: $1109.5$; $m=16$: $4368^2/16384=1164.5$; $m=17$: $6188^2/32895\approx1164.1$; $m=18$: $1115.8$.

**Corollary 4.3 (the sieve-pair gain; Proved).** At $m=10$, $k=3$, the optimum is attained by the two states $s_\pm=2^{-9/2}(\pm1)^{e_2}\mathbf 1_{A_{10}}$, the mod-4 sieve pair on the parity subcube.
- Each has $\gamma=\rho_3^{\rm par}=28.125$: it is fidelity-extremal among parity subcubes.
- Their overlap is $g=2^{-9}\sum_{w\text{ odd}}(-1)^{\binom w2}\binom{10}w=(10-120+252-120+10)/512=1/16$.
- The target overlaps are $v=(a,-a)$, since $(-1)^{e_2}=-1$ on weight 3.
- Hence $\gamma=2a^2/(1-g)=2\rho/(15/16)=60$.

So $\mathrm{cap}_2(D^n_3)\ge\frac{16}{15}\cdot2\cdot\frac{\rho_3^{\rm par}}{\binom n3}$ for $n\ge10$, i.e. **$\mathrm{cap}_2>2F$ at $k=3$ if Conjecture 0.1 holds.**

Packings: take 10-sets pairwise sharing $\le2$ points. The sieve vectors $\mathbf 1[x\subseteq B,\lvert x\rvert\equiv3\ (4)]$ then have disjoint supports (weights 3 and 7 only), so
$$\mathrm{cap}_M(D^n_3)\ \ge\ \tfrac{16}{15}\,M\,\rho_3^{\rm par}\big/\tbinom n3\qquad(M\le2P,\ P=\text{packing size}).$$
This saturates at capture $\frac12$ (§3.3).

**Remark 4.4 (why $k=3$ gets a gain and $k=5$ does not; Proved).** For the pair $\{\mathbf 1_{A_m},(-1)^{e_2}\mathbf 1_{A_m}\}$ the overlap is $g=2^{1-m}\,\mathrm{Im}(1+i)^m=2^{1-m/2}\sin(\pi m/4)$.
- The target-overlap vector is $(a,\mp a)$, with sign $(-1)^{e_2(k)}$: $-$ for $k\equiv3$, $+$ for $k\equiv1\pmod4$.
- Capture is $2a^2/(1\mp g)$, a gain iff $\pm g>0$.
- At $k=3$ the fidelity optimum $m=10$ has $\sin(10\pi/4)=1$: maximal gain $1/(1-2^{-4})$.
- At $k=5$ the optimum $m\in\{16,17\}$ has $g=0$ or $g>0$ with the wrong sign. The best sign-compatible $m\equiv5,6,7\ (8)$ lose more fidelity than they gain: $\le1109.5<2\rho_5^{\rm par}=1168.6$.
- **In general the gain is $\le1/(1-2^{1-m_k/2})$, with $m_k=\Theta(k)$ the extremal size.** It is exponentially small in $k$: a Gershgorin-scale constant, never a growing factor.

At $k=5$ the best $R$ from symmetric blocks is $1164.5/1168.6=0.9965$. The trivial family (single extremisers, packed) gives $R=1$, with extra overlaps only at weight-1 points. At odd $k$ those overlaps cannot be sign-flipped relative to the layer, since weight $1$ and weight $5$ lie in the same class mod 4. This matches fact 1 of the brief. So **$k=5$: best constant found $R=1$.**

## 5. Single-flat coherent clusters: the Kerdock transplant (task item 2)

Route 04 Thm 4.2 settles this: a common-flat cluster of $N$ states has $\binom nk\,\mathrm{cap}\le g_k(N)=O_k(\log^kN)$. This is proved for phase groups, and for post-R5 clusters via route 42 Thm 18.2. In ratio form $R\le g_k(N)/(N\rho)\to0$: clusters are **sub-linear**, not merely polylog-amplified. Two complements:

**5.1 Fourier clusters, direct (Proved).** $w=\sum_{q\in S}(-1)^q=2^\sigma\mathbf 1_{Z}$, $N=2^\sigma$. Let $A'=\mathrm{aff}(Z)$ with $\dim A'=d'$. Warning's second theorem gives $\lvert Z\rvert\ge2^{d'-2\sigma}$, and $\lvert Z\cap\Lambda_k\rvert\le\lvert A'\cap\Lambda_k\rvert$. So
$$\gamma(w)=\frac{\lvert Z\cap\Lambda_k\rvert^2}{\lvert Z\rvert}\le\min\Big(\rho\,N^2,\ D(d'),\ D(d')^2N^22^{-d'}\Big).$$
- The first bound is the sharp Kerdock-type $N^2$ bound with the **fidelity constant $\rho$**: $\gamma\le\rho N^2$ exactly.
- The last two force $d'=O(k\log k)$ once $\gamma\ge N^a\rho$ with $a>1$, and then $N\le N_0(k,a)$. At $k=3$, $a=3/2$, a crude count gives $d'\le42$ and $N_0\approx1.5\cdot10^3$. So **$a>1$ from Fourier clusters exists only at bounded scale.**
- Example at the bottom of the scale: $N=2$ (the sieve pair of §4), $\gamma=60=2.13\rho\le4\rho$.

**5.2 Kerdock sets on a layer piece (Proved upper bound; Sketch for the typical value).** Put a Kerdock set of $N$ phases on a parity subcube $A_m$ ($d=m-1$ even). Pairwise overlaps are $2^{-d/2}$, so for $N<2^{d/2}$ Gershgorin gives
$$\gamma\le\frac{N\max_q\lvert\sum_{t\in L}(-1)^{q(t)}\rvert^22^{-d}}{1-(N-1)2^{-d/2}} .$$
- Restricted to triples, a quadratic phase is a two-graph times a linear character. Generic members give $\lvert\sum_L\rvert^2\approx\lvert L\rvert$ (Sketch), hence $\gamma\approx N\lvert L\rvert2^{-d}$ and $R\approx\lvert L\rvert2^{-d}/\rho\ll1$.
- At $N=2^{d/2}$ the span reaches spikes (Kerdock identity), but then $\gamma\le\lvert L\rvert\le D(d)$ against $N\rho=2^{d/2}\rho$.

**The Kerdock dual does not transplant because its target is Fourier-simple.** The flat target $\mathbf 1_H$ has $2^d$ points in its flat, and a spike is one point in $2^d$. The layer piece is $\mathrm{poly}(d)$ points in $2^d$ with no quadric structure: the symmetric quadrics see only $\lvert x\rvert\bmod4$.

**5.3 A clarification the round needs (Proved).** Round 21's "$N^2$ amplification is sharp on flats" is amplification relative to the **per-piece** fidelity $2^{-d}$ of dimension-$d$ pieces, not relative to the global $F$: the flat target is itself a stabilizer state, with $F=1$. On the layer the analogue is harmless even where it occurs. Suppose any family of $N$ states in one $d$-flat obeyed $\mathrm{cap}\le CN^2f_d$, with $f_d=\max_{\dim A=d}\lvert A\cap\Lambda\rvert^22^{-d}/\binom nk$. Combined with $\mathrm{cap}\le D(d)/\binom nk$,
$$R\le\min\Big(\frac{CNf_d\binom nk}{\rho},\frac{D(d)}{N\rho}\Big)\le\frac{\sqrt{C\,D(d)^3\,2^{-d}}}{\rho}=O_k(1),$$
which tends to $0$ for $d\gg k\log k$. So **Kerdock-type amplification at every dimension together still gives $a=1$**; the $N^2$ never reaches $F$.

## 6. Multi-flat families (the coordinator's focus: drifting chains, general position)

**Lemma 6.1 (private mass; Proved).** Let $s_1,\dots,s_M$ be unit stabilizer states on flats $A_j$. Let $P_j=A_j\setminus\bigcup_{l\ne j}A_l$ be the private part and $\pi_j=\lvert P_j\rvert/\lvert A_j\rvert$. Then for $w=\sum c_js_j$,
$$\lVert w\rVert^2\ge\sum_j\pi_j\lvert c_j\rvert^2,\qquad\text{so}\qquad \mathrm{cap}\le\sum_j\frac{\lvert\langle s_j,D\rangle\rvert^2}{\pi_j}\le\frac{MF}{\min_j\pi_j}.$$
*Proof.* The $P_j$ are disjoint and only $s_j$ lives on $P_j$, where it has mass $\pi_j$. So $\lVert w\rVert^2\ge\sum_j\lVert w\mathbf 1_{P_j}\rVert^2=\sum_j\lvert c_j\rvert^2\pi_j$. Then $\lvert\langle w,D\rangle\rvert^2=\lvert\sum_jc_jv_j\rvert^2\le(\sum_j\pi_j\lvert c_j\rvert^2)(\sum_j\lvert v_j\rvert^2/\pi_j)$. $\square$

Also $\pi_j\ge1-\sum_{l\ne j}2^{-c_{jl}}$, where $c_{jl}=\mathrm{codim}_{A_j}(A_j\cap A_l)$ (union bound).

**Corollary 6.2 (what an amplifier must look like; Proved).** If $R\ge K$, then some term has $\pi_j\le1/K$, hence $\sum_{l\ne j}2^{-c_{jl}}\ge1-1/K$. In particular:
- some neighbour meets $A_j$ in codimension $\le\log_2M+O(1)$;
- **every** term carrying a fraction $\ge\eta$ of the capture $\sum_jv_j^2/\pi_j$ is covered by its neighbours up to $1/(\eta K)$.

**6.3 Families closed by Lemma 6.1 (Proved).**
- **Sliding windows.** $A_j=\mathrm{span}(e_{j+1},\dots,e_{j+d})$ with arbitrary phases (the prototype drifting chain: codimension 1 per step, hull growing linearly). Here $A_j$ is covered only by $A_{j-1}$ (the half $x_{j+d}=0$) and $A_{j+1}$ (the half $x_{j+1}=0$), since farther windows meet $A_j$ inside these. So $\pi_j=\tfrac14$ and $R\le4$, whatever the phases.
- **Drifting chains with steps of codimension $c\ge2$** (non-consecutive flats meeting inside consecutive intersections): $\pi_j\ge1-2^{1-c}\ge\tfrac12$, so $R\le2$.
- **Any family whose overlap structure has each flat meeting at most $r$ others in codimension $\ge c$**: $R\le1/(1-r2^{-c})$.
- **Fat paths** ($A_j=I_{j-1}\sqcup I_j$, consecutive halves; the path basis tensored with a flat). Here $\pi_j=0$, but the refinement principle (04 Lemma 5.1) splits the span over the disjoint pieces $I_j$. Each piece carries a 2-state cluster, so $R\le2/(1-2^{-1/2})$ by the paper's size-2 bound. If non-consecutive flats also meet, refine further; the pieces stay flats as long as the intersection pattern is nested.

**6.4 Hull reduction (Proved, conditional on 04 Conj 3.2).** Let a component live in a hull flat $H$ ($\dim h$), with every support of codimension $\le s$ in $H$.
- A quadratic phase on a subflat extends to $H$, and $\mathbf 1_A=2^{-s}\sum_{\chi}\pm\chi$ over the $2^s$ characters of $H/\vec A$.
- So every term is a combination of $2^s$ full-support stabilizer states on $H$, and the component lies in the span of a common-support cluster of $N\le2^sM$ phases on $H$.
- Under 04's Conj 3.2 (Nikolskii with exponent 2 for arbitrary phase sets), 04 Lemma 4.1 gives $\binom nk\mathrm{cap}\le\min(D(h),C4^sM^2D(h)^22^{-h})=O_k((s+\log M)^k)$, i.e. **polylog if $s=O(\log M)$.**
- This covers hyperplane arrangements: $M$ quadratic-phase states on hyperplanes of one hull in general position. They are not covered by 04 Prop 5.5 once $M\gtrsim h/5$, and they have $\pi_j\approx2^{1-M}$, so Lemma 6.1 is useless there.

So, granting Conj 3.2, a counterexample to 04's Conj 7.3 needs a component whose terms have codimension $\gg\log M$ in the component's hull. By Cor 6.2, each amplifying term must still be nearly covered by neighbours, some at codimension $\le\log_2M+O(1)$. **The residual is a drifting cover:** chains or networks of polynomial-dimensional flats, each covered in the Kraft sense by $\gtrsim2^c$ neighbours at codimension $c\approx\log M$, with the hull drifting by $\gg\log M$ across the component. This agrees with 04's residual.

**6.5 Layer-adapted designs (Sketch).** The natural high-dimensional terms for the layer are coordinate and parity subcubes $A_S$ ($S$ a $d$-set) with block-symmetric phases, i.e. sieve vectors $F_S=\mathbf 1[x\subseteq S,\ \lvert x\rvert\equiv k\ (4)]$ and relatives. Their junk sits at weights $k+4,k+8,\dots$, up to $\lvert S\rvert$.
- A combination $\sum_S\alpha_SF_S$ has value $\sum_{S\supseteq x}\alpha_S$ at $x$. Cancelling the weight-$(k+4)$ junk **exactly** means $\sum_{S\supseteq y}\alpha_S=0$ for every $(k+4)$-set $y$ in the union of blocks, while the layer values stay nonzero.
- With uniform block weights per size class, this is a signed combination of $(k+4)$-designs: $\ge\binom n{k+4}/\binom d{k+4}$ blocks, far more than $\binom nk$ when $d\ll n$.
- With non-uniform weights, the condition is a system on the $(k+4)$-shadow. I found no sparse solution. The only solutions I can build are inclusion–exclusion over all subsets of a small set: the $(d+1)$-set identity of the next item, which reproduces $D^{d+1}_k$ exactly with $2(d+2)$ terms.
- Example (Proved): for a 9-set $T$, the blocks $T$ and $T\setminus\{a\}$ with $\alpha_{T\setminus a}=1$, $\alpha_T=-2$ kill all weight-7 junk. They give $4\cdot\mathbf 1_{\Lambda_3(T)}$ with 20 terms: efficiency $84/20$, useless.
- Random (approximate) designs pay the variance of the junk weights, i.e. they behave like sparsification (6.6).

**6.6 Sparsification and extent (Proved from known results).** The only generic approximate construction is Bravyi–Gosset sparsification: rank $\le\xi(\psi)/\delta^2$ capturing $\ge1-O(\delta^2)$. Since $\xi\ge1/F$, it gives $\mathrm{cap}\approx1$ at $M\approx\xi/\delta^2\ge1/(\delta^2F)$, i.e. $R\le\delta^2$-ish. **Random mechanisms give $a=1$ at best.** Any $a>1$ must come from exact algebraic cancellation, which is why the zoo searches for identities.

**6.7 Testing 04's Conj 7.3 ($\mathrm{cap}_M\le C_kM\log^k(M+1)F$).**
- Every family in this file satisfies it with room. The best constants are $R=16/15$ ($k=3$) and $R=1$ ($k=5$).
- In the proved classes (04 Thm 4.2 clusters, Lemma 6.1 low-coverage families, nested chains) the bound is in fact $R=O(1)$, and clusters are even sub-linear ($R\le g_k(N)/(N\rho)$). The $\log^k$ in Conj 7.3 is an artefact of summing cluster bounds.
- **I propose the sharper Conjecture 6.8:** $\mathrm{cap}_M(D^n_k)\le C_kMF(D^n_k)$ for all $M$, with $C_3\ge16/15$ (Cor 4.3) and $C_k\to1$ plausible for large $k$ (Remark 4.4). This is Conjecture H on the layer, capture form, at constant $\delta$.
- **No counterexample to either found.** The unexamined configuration is the drifting cover of 6.4. I tried to build one from sieve blocks (6.5), from Kerdock sets on parity subcubes (5.2) and from sliding windows (6.3); each fails for an identified reason (design strength, Fourier-simplicity, private mass).

## 7. The zoo table

$\rho=\rho^{\rm par}_k$ ($28.125$ at $k=3$, $584.3$ at $k=5$). $R=\mathrm{cap}/(MF)$. "Scale" is the range of $M$ over which the family exists.

| # | family | $M$ | $\gamma=\binom nk\mathrm{cap}$ | $R$ | $a$ | status |
|---|---|---|---|---|---|---|
| Z1 | packed fidelity extremisers (parity subcubes $m=10$ / $17$) | any $\le\binom nk/\binom mk$ | $M\rho$ | $1$ | 1 | Proved |
| Z2 | sieve pair on 10-set, $k=3$ (Cor 4.3), packed | $2P$ | $30M$ | $16/15$ | 1 | Proved (saturates at cap $\tfrac12$) |
| Z3 | sieve pair, $k=5$, $m=16$ | $2P$ | $582.3M$ | $0.9965$ | 1 | Proved |
| Z4 | best symmetric single block (Prop 4.2) | $\le4$ | $60$ / $1164.5$ | $\le16/15$ | — | Proved |
| Z5 | exact tile $2\times K^{(3)}_7$ + line (§3.2) | $5$ per 70 edges | $14M$ | $0.498$ | 1 | Proved |
| Z6 | exact tiles $k=5$ (products) | — | $88.4M$ | $0.151$ | 1 | Proved |
| Z7 | Fourier cluster on one flat (5.1) | $N=2^\sigma$ | $\le\min(\rho N^2,D(d))$ | $N^{a-1}$ only for $N\le N_0(k,a)$ | 1 | Proved |
| Z8 | Kerdock set on parity subcube (5.2) | $N<2^{d/2}$ | $\approx N\lvert L\rvert2^{-d}$ | $\ll1$ | $<1$ | Proved bound / Sketch value |
| Z9 | any common-flat cluster (04 Thm 4.2) | $N$ | $\le O(\log^kN)$ | $\to0$ | $<1$ | Proved (groups / post-R5) |
| Z10 | bounded-dimension families incl. plane chain, path basis | any | $\le M\,D(d_{\max})$ | $\le D(d_{\max})/\rho$ | 1 | Proved |
| Z11 | sliding windows / codim-$\ge2$ drifting chains / fat paths (6.3) | any | $\le$ const$\cdot M\rho$ | $\le4$, $\le2$, $\le6.9$ | 1 | Proved |
| Z12 | hyperplane arrangements in one hull (6.4) | $M$ | polylog | $\to0$ | $<1$ | conditional on 04 Conj 3.2 |
| Z13 | layer-adapted sieve designs cancelling junk (6.5) | $\gg\binom nk$ | exact | $\ll1$ | $<1$ | Sketch |
| Z14 | sparsification (6.6) | $\xi/\delta^2$ | $\approx\binom nk$ | $\le\delta^2$ | 1 | Proved (cited) |
| Z15 | products across disjoint blocks | $M_1M_2$ | multiplicative | $R_1R_2\rho_{k_1}\rho_{k_2}/\rho_k\le R_1R_2$ | preserved | Proved |

For Z15: $\mathrm{cap}(\psi_1\otimes\psi_2)$ is multiplicative for product spans, and $\rho$ is supermultiplicative, so products never create amplification. They only transport it, with a loss.

**Best exponent found: $a=1$ at both $k=3$ and $k=5$.** Best constants: $R=16/15$ ($k=3$), $R=1$ ($k=5$). So there is nothing near $a\ge3/2$ ($k=3$) or $a\ge5/2$ ($k=5$): **the zoo does not kill the capture route at either layer.**

## 8. Notes for the other routes, and the $k=1$ test bed

**8.1 For 03 (cluster bounds).**
- Lemma 6.1 (private mass) is a conditioning-free Gershgorin replacement: $\lambda_{\min}(G)\ge\min_j\pi_j$. It is sharp for sliding windows. It pairs with 04's refinement lemma: private regions are handled by 6.1, shared regions by refinement.
- The residual structure is Kraft-tight covers with drifting hulls (6.4).
- §5.3: a CCP-type statement is needed only **per dimension** and only up to $N\lesssim2^{d/2}$. Beyond that, rigidity caps everything.

**8.2 For 04 (Fourier).** Conj 7.3 is consistent with the whole zoo, and the $\log^k$ can probably be dropped (Conj 6.8). The hull reduction 6.4 shows that Conj 3.2 (Nikolskii for arbitrary phase sets) would also close all small-codimension multi-flat components, including hyperplane arrangements. So Conj 3.2 is worth more than its single-flat statement suggests.

**8.3 For 05 ($k=5$).**
- Gershgorin-type gains vanish at $k=5$: the sieve pair loses, $R=0.9965$. The known small-scale mechanisms that beat $MF$ at $k=2$ (32/31) and $k=3$ (16/15) are absent, so $C_5=1$ is plausible.
- Exact $k=5$ tiles are at $R\le0.151$.
- Cor 2.2 with 04's $D(d)$: $k=5$ approximants of rank $n^{2.5}$ need terms of dimension $\ge c\,n^{1/2}$.

**8.4 For 01 (experiment).** Predictions:
- at $k=3$, $n\ge10$: $\mathrm{cap}_2/F=32/15=2.133$ (Z2/Z4), if parity subcubes are optimal at $n=10$; this is a good sanity check for the search code;
- at $k=5$, $n\le12$: no configuration beats $MF$ by more than Gershgorin-scale factors.

If the search finds $R$ growing with $M$, report the private fractions $\pi_j$ (Lemma 6.1): growth forces $\pi_j\to0$ on the carrying terms.

**8.5 The $k=1$ test bed (Conjecture/remark).** Everything here specialises to $W_n$ ($D(d)=d+1$, $\rho_1=9/4$). The capture program at $k=1$ asks for $\mathrm{cap}_M(W_n)\le CMF$, i.e. $\chi_\delta(W_n)=\Omega(n)$ at constant $\delta$. As far as I can see this is **open** too: the paper proves it only on the disjoint and size-2-component classes, while the exact $\chi(W_n)=\lceil n/2\rceil$ is known. A proof of the capture bound for $W_n$ would contain the whole cross-flat difficulty, drifting covers included, with the simplest possible layer. Any proposed argument for $k=3,5$ should be run at $k=1$ first. Conversely, an amplifying adversary would most likely show up first at $k=1$, as $\chi_\delta(W_n)=o(n)$.

## Hand-back

**Main results.**
1. **Proved** — thin flats and polynomial dimension–coverage (§2). The bound $\lvert A\cap\Lambda_k\rvert\le\binom{k(d+1)}k$ is superseded by 04's sharper $\binom d{\le k}$. Consequences:
   - rank $n^\beta$ forces terms of dimension $\ge c_kn^{1-\beta/k}$;
   - $R\le\max_l\lvert A_l\cap\Lambda_k\rvert/\rho$, so amplification needs polynomial-dimensional terms;
   - junk-dump Lemma 2.4: off the union $U$ of the low flats, the high-dimensional part alone is a $\delta$-approximant.
2. **Proved** — new exact tile, $\mathrm{eff}_3=14$: two 7-blocks sharing $\le2$ points, two sieve pairs, and one line cancelling both junk points. So $c^\ast_3\le1/14$ (paper: $1/12$) and $c^\ast_5\le19/1680$. Exact tiles still sit at $R\approx0.50$ ($k=3$) and $0.15$ ($k=5$); they give $a>1$ iff $c^\ast_k=0$ (§3).
3. **Proved** — exact capture by symmetric single-block families (Prop 4.2). At $k=3$ the mod-4 sieve pair on a 10-set parity subcube gives $\gamma=60$ with $M=2$, i.e. **$R=16/15$**: $\mathrm{cap}_M\le MF$ fails at odd $k$ too, via a new mechanism (same-support pair with overlap $+1/16$). The comparison with the true $F$ assumes Conjecture 0.1, $\rho_3=28.125$. At $k=5$ no gain ($R\le0.9965$). Gains are $1/(1-2^{1-m_k/2})$, exponentially small in $k$.
4. **Proved** — Fourier clusters: $\gamma\le\min(\rho N^2,D(d),D(d)^2N^22^{-d})$, so $a>1$ occurs only for $N\le N_0(k,a)$. §5.3: Kerdock-type amplification relative to the per-dimension fidelity, even at every dimension simultaneously, gives $R=O_k(1)$ on the layer. The Kerdock dual does not transplant: the layer is not Fourier-simple inside any flat.
5. **Proved** — Lemma 6.1 (private mass): $\mathrm{cap}\le\sum_jF_j/\pi_j$, so $\lambda_{\min}(G)\ge\min\pi_j$ with no conditioning hypothesis. It closes sliding windows ($R\le4$), drifting chains with codimension-$\ge2$ steps ($R\le2$) and fat paths ($R\le6.9$, via 04's refinement). Cor 6.2: an amplifier needs Kraft-tight covers of its terms by neighbours.
6. **Proved conditional on 04 Conj 3.2** — hull reduction (6.4): components whose supports have codimension $\le s$ in a common hull are clusters of $2^sM$ phases, hence polylog. This includes hyperplane arrangements.
7. **Sketch** — layer-adapted sieve designs cancel junk only through designs of strength $k+4$, costing $\gg\binom nk$ terms (6.5). Sparsification gives $a=1$ (6.6).
8. **Conjecture 6.8** — $\mathrm{cap}_M(D^n_k)\le C_kMF$, i.e. 04's Conj 7.3 without the $\log^k$, with $C_3\ge16/15$.

**Best exponent found.** $a=1$ for every family, at both $k=3$ and $k=5$. Best constants: $16/15$ ($k=3$) and $1$ ($k=5$). Nothing reaches $a\ge3/2$ at $k=3$ or $a\ge5/2$ at $k=5$, so the zoo does **not** kill the capture route. The central question, whether Kerdock-type coherent amplification occurs on $\Lambda_k$: **no** within any single flat, common-flat cluster, symmetric block, small-codimension hull component (conditionally), or low-overlap multi-flat family (Proved). **Open** only for drifting covers: chains or networks of polynomial-dimensional flats, each Kraft-covered by $\gtrsim2^c$ neighbours at codimension $c\approx\log M$, with the hull drifting by $\gg\log M$. No construction of this type is known to me with any gain.

**Next step.**
- (a) Prove Conj 3.2 (Nikolskii for arbitrary phase sets). By 6.4 it closes every small-codimension component, not just single flats.
- (b) Attack the drifting cover with Lemma 6.1 plus refinement: refine each term's support by its $\le\log M$-codimension neighbours, and bound the capture of the atoms.
- (c) Run everything at $k=1$ first (§8.5): $\chi_\delta(W_n)=\Omega(n)$ is the same problem with the simplest layer, and is apparently open.

**Needs from other routes.**
- From 01: whether any measured $R$ grows with $M$, and if so the private fractions $\pi_j$ and hull codimensions of the capturing components. Check the prediction $\mathrm{cap}_2/F=32/15$ at $k=3$, $n=10$.
- From 03/04: a proof or counterexample for Conj 3.2. Also any drifting-cover family they can bound or build.
- Anyone: the true $\rho(\Lambda_3)$ (Conjecture 0.1). It decides whether the $16/15$ gain is real against $F$.
 For the program this means the relevant regime is $\mathrm{cap}=\Theta(1)$ with $\mu=\Theta(1)$, i.e. approximately exact tiles made of high-dimensional terms.
