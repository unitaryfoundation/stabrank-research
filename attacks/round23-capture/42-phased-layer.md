# Route 42: phased layers and the phase-blind barrier (Q 6.2 of route 37)

**Status (2026-09-27): DONE; see Hand-back.** No cheap phased layer was found, so there is **no barrier flag**.
- **New phase-sensitive tool (Proved, Thm 2.3, squaring):** $\chi_{\delta'}(D)\le\chi_\delta(\psi_\sigma)^2$ at $\delta\le\eta N^{-1/4}$.
  - At $k=5$, a phased layer of rank $\le n^{2+\epsilon}$ would force $\chi(D^n_5)\le n^{4+2\epsilon}$. So the barrier is harmless at $k=5$ under any bound $\beta_D(5)>4$.
  - At $k=3$ only $\beta_{\rm pb}\ge3/2$ follows, so Q 6.2 stays open there.
- **All natural non-Clifford phases are within a constant of $D$ (Proved, §3):** $T$-type product phases, one-block phases and $b$-block phases.
- **Kerdock-type alignment gains nothing from the target phase (Proved, §4).**

Pure reasoning; Read/Write/Edit only.

Labels: **Proved** (full proof here), **Sketch**, **Conjecture**, **Refuted**. Notation as in 37:
- $N=\binom nk$, $\Lambda=\Lambda_k$, $D=D^n_k=N^{-1/2}\mathbf 1_\Lambda$, $D(d)=\binom d{\le k}$.
- $\psi_\sigma=N^{-1/2}\sigma\mathbf 1_\Lambda$ with $\lvert\sigma\rvert=1$ on $\Lambda$ (a **phased layer**); $u_\sigma$ is the same with $\lvert\sigma\rvert\le1$ (a sub-target).
- $\kappa(W)=\kappa_\emptyset(W)=\sup_{0\ne f\in W}\lVert f\rVert_{1,\Lambda}^2/\lVert f\rVert^2$.
- $K_n(M)=\sup\{\kappa(\mathrm{span}\,S):S$ a set of $M$ stabilizer states on $n$ qubits$\}$.
- A **Clifford phase function** is $\tau(x)=i^{\ell(x)}(-1)^{q(x)}$ on all of $\mathbb F_2^n$ ($\ell$ $\mathbb Z_4$-linear, $q$ quadratic). Multiplication by $\tau$ is a diagonal Clifford.

## 1. What Q 6.2 is, exactly

**Proposition 1.1 (Q 6.2 is a statement about $K(M)$). Proved.**
- (a) $\sup_{\lvert\sigma\rvert\le1}\mathrm{cap}_M(u_\sigma)=\sup_{\lvert\sigma\rvert=1}\mathrm{cap}_M(\psi_\sigma)=K_n(M)/N$.
- (b) If $\chi_\delta(\psi_\sigma)\le M$ for some unimodular $\sigma$, then $K_n(M)\ge(1-\delta^2)N$. Conversely, if $K_n(M)\ge cN$, some unimodular $\sigma$ has $\chi_{\sqrt{1-c}}(\psi_\sigma)\le M$.
- (c) (Sub-targets.) If $Y\subseteq\Lambda$ and $\sigma$ is unimodular on $Y$ with $\chi_\delta(\lvert Y\rvert^{-1/2}\sigma\mathbf 1_Y)\le M$, then $K_n(M)\ge(1-\delta^2)\lvert Y\rvert$.
- (d) (Superadditivity.) $K_{n}(M_1+M_2)\ge K_{n_1}(M_1)+K_{n_2}(M_2)$ whenever $n\ge n_1+n_2$.
- (e) (Subcube embedding.) $K_n(\chi_\delta(\psi^{(d)}_\sigma))\ge(1-\delta^2)\binom dk$ for every $d\le n$ and every phased layer $\psi^{(d)}_\sigma$ on $d$ qubits.

*Proof.*
- (a) Route 37 Prop 1.1 with $U=\emptyset$ gives $\sup_{\lvert\sigma\rvert\le1}\mathrm{cap}(W;u_\sigma)=\kappa(W)/N$; take the sup over $W$. The maximising $\sigma$ is $f/\lvert f\rvert$ on $\mathrm{supp}f\cap\Lambda$ and may be set to any unimodular value where $f=0$, since those values do not enter $\langle f,u_\sigma\rangle$. So unimodular $\sigma$ suffice.
- (b) $\chi_\delta\le M$ means $\mathrm{cap}_M(\psi_\sigma)\ge1-\delta^2$ (`thm:capture`); apply (a). Conversely (a) gives a unimodular $\sigma$ with $\mathrm{cap}_M(\psi_\sigma)\ge c$ (the sup over the finitely many $M$-sets of stabilizer states is attained).
- (c) The approximant $f$ has $\lVert f\rVert_{1,\Lambda}\ge\lvert\langle f,\sigma\mathbf 1_Y\rangle\rvert\ge\sqrt{(1-\delta^2)\lvert Y\rvert}\,\lVert f\rVert$ (after rescaling $f$ to the projection of the target).
- (d) Take optimisers $f_1\in V_1$ on coordinates $[n_1]$ and $f_2\in V_2$ on the next $n_2$ coordinates (zero elsewhere), both unit. Their supports meet at most in the point $0\notin\Lambda$. Multiply $f_2$ by a unimodular constant so that $\mathrm{Re}(\overline{f_1(0)}f_2(0))\le0$; this changes neither $\lVert f_2\rVert_{1,\Lambda}$ nor the span. For $f=\alpha f_1+\beta f_2$ ($\alpha,\beta\ge0$), $\lVert f\rVert^2\le\alpha^2+\beta^2$ and $\lVert f\rVert_{1,\Lambda}=\alpha\sqrt{K_1}+\beta\sqrt{K_2}$ (disjoint layer supports). Choosing $(\alpha,\beta)\propto(\sqrt{K_1},\sqrt{K_2})$ gives ratio $\ge K_1+K_2$.
- (e) Embed the $d$-qubit approximant on the first $d$ coordinates; its layer points are layer points of $\Lambda_k(n)$. Apply (c) with $Y=\Lambda_k([d])$. $\square$

**Reading.**
1. The round's phase-blind program at exponent $a$ ("$\mathrm{cap}_M\le CM^aF$" for all targets it covers) is **equivalent** to $K_n(M)\le C\rho_kM^a$. The barrier of Q 6.2 at constant $\delta$ is equivalent to $K_n(n^{2})\ge cN$. The task's "subtlety" is exactly this: Q 6.2 asks whether $\kappa$ of a span of $M\le n^{2+\epsilon}$ stabilizer states can be $\gg M\,\mathrm{polylog}$.
2. By (c), the phase-blind program also claims that **every phased sub-layer** $(Y,\sigma)$ has $\chi_\delta\ge(1-\delta^2)\lvert Y\rvert/(C\rho_kM^{a-1})$. For exact ranks this reads: every phased exact tile $\sigma\mathbf 1_Y$ ($Y\subseteq\Lambda_k$) has $\lvert Y\rvert\le C'\chi(\sigma\mathbf 1_Y)^a$. So a phase-blind proof with $a=1$ would contain Conjecture H **for all phased tiles**, a strictly stronger statement than the paper's Conjecture H.
3. (d)–(e) make $K$ a "scale-free" object: an amplifier at any small scale $d$ (a phased layer on $d$ qubits with $\chi\ll\binom dk$) propagates to all $n\ge d$ with the same ratio. Hence a single computer-found cheap phased layer at, say, $d=12$ would already show that the constant $C$ in any phase-blind bound must exceed that ratio. Growth of the ratio with $d$ is what would kill the exponent.

**Lower bounds on $K$ (Proved, from known constructions).** $K_n(M)\ge\frac{16}{15}\rho_3^{\rm par}M$ at $k=3$ (zoo Z2, all phase-blind by 37 Prop 1.2), and $K_n(\lfloor\binom d3/14\rfloor)\ge\binom d3$ by the exact tile of zoo §3.2 and (e). Both are linear. **No superlinear lower bound on $K$ is known**, at any $k\ge2$.

## 2. The squaring lemma: no phased layer is more than quadratically cheaper than $D$

The one phase-sensitive tool I found is elementary: the modulus squared of a stabilizer combination is again a stabilizer combination.

**Lemma 2.1 (pointwise products). Proved.** If $s,t$ are stabilizer states then the pointwise product $s\cdot\bar t$ is $0$ or a scalar multiple of a stabilizer state.
*Proof.* Write $s=2^{-a/2}i^{\ell_1}(-1)^{q_1}\mathbf 1_{A}$ and $t=2^{-b/2}i^{\ell_2}(-1)^{q_2}\mathbf 1_{B}$. Then $s\bar t=2^{-(a+b)/2}i^{\ell_1-\ell_2}(-1)^{q_1+q_2}\mathbf 1_{A\cap B}$. $A\cap B$ is empty or a flat, and $i^{\ell_1-\ell_2}(-1)^{q_1+q_2}$ restricted to it is again of the form $i^{\ell}(-1)^{q}$ (Clifford phase functions form a group under pointwise multiplication and conjugation, and restrict to Clifford phase functions on flats). $\square$

**Lemma 2.2 (squaring). Proved.** Let $f=\sum_{l\le M}c_ls_l$ with $s_l$ stabilizer states, $f\ne0$. Then $g=\lvert f\rvert^2=\sum_{l,m}c_l\bar c_m\,s_l\bar s_m$ lies in the span of at most $M^2$ stabilizer states, and
$$\mathrm{cap}_{M^2}(D)\ \ge\ \frac{\big(\sum_{x\in\Lambda}\lvert f(x)\rvert^2\big)^2}{N\sum_x\lvert f(x)\rvert^4}=:\frac1{\Phi(f)} .$$
*Proof.* Lemma 2.1 for the span. Then $\langle g,D\rangle=N^{-1/2}\sum_\Lambda\lvert f\rvert^2$ and $\lVert g\rVert^2=\sum\lvert f\rvert^4$. $\square$

$\Phi(f)\ge1$ always, with equality iff $f$ vanishes off $\Lambda$ and $\lvert f\rvert$ is constant on $\Lambda$: $\Phi$ is an $\ell^4$ flatness defect.

**Theorem 2.3 (phased-to-plain transfer). Proved.** Let $\sigma$ be unimodular on $\Lambda$, $\eta>0$, and $\delta\le\eta N^{-1/4}$. Then
$$\chi_{\delta'}(D^n_k)\ \le\ \chi_\delta(\psi_\sigma)^2,\qquad \delta'^2=1-\frac{(1-\delta)^4}{(1+\eta)^4}\ \le\ 4(\delta+\eta).$$
The same holds for sub-targets: $\chi_{\delta'}(\lvert Y\rvert^{-1/2}\mathbf 1_Y)\le\chi_\delta(\lvert Y\rvert^{-1/2}\sigma\mathbf 1_Y)^2$ for $\delta\le\eta\lvert Y\rvert^{-1/4}$. In exact form ($\delta=0$): $\chi(\mathbf 1_Y)\le\chi(\sigma\mathbf 1_Y)^2$ for every $Y\subseteq\mathbb F_2^n$ and every unimodular $\sigma$.
*Proof.* Let $f$ be an $M$-term approximant with $\lVert f-\psi_\sigma\rVert\le\delta$.
- On-layer mass: $\psi_\sigma$ is supported on $\Lambda$, so $\lVert f\mathbf 1_\Lambda-\psi_\sigma\rVert\le\delta$ and $\sum_\Lambda\lvert f\rvert^2\ge(1-\delta)^2$.
- $\ell^4$: $\lVert\psi_\sigma\rVert_4^4=N\cdot N^{-2}=N^{-1}$, and $\lVert h\rVert_4\le\lVert h\rVert_2$ for counting measure. So $\lVert f\rVert_4\le N^{-1/4}+\delta\le N^{-1/4}(1+\eta)$.
- Lemma 2.2: $\mathrm{cap}_{M^2}(D)\ge(1-\delta)^4N^{-1}/(N^{-1}(1+\eta)^4)$, and `thm:capture` converts capture $\ge1-\delta'^2$ into $\chi_{\delta'}\le M^2$.
- Sub-targets: replace $N$ by $\lvert Y\rvert$. Exact: $f=\sigma\mathbf 1_Y$ gives $\lvert f\rvert^2=\mathbf 1_Y$. $\square$

*Remarks.*
- For real $\sigma$ ($\pm1$) one can use $f^2$ instead: $s_ls_m=s_ms_l$, so $M(M+1)/2$ terms suffice (and $f$ may be taken real at the cost $M\to2M$).
- The polynomially small error $\delta\approx n^{-k/4}$ is inside the brief's regime $\delta=n^{-O(1)}$.

**Corollary 2.4 (what the barrier can and cannot be). Proved (conditional where stated).** Write $\beta_D(k)$ for the true exponent of $\chi_{\delta'}(D^n_k)$ at the $\delta'$ of Thm 2.3, and $\beta_{\rm pb}(k)$ for the phase-blind exponent $\min_\sigma$ of $\chi_\delta(\psi_\sigma)$ at $\delta\le\eta N^{-1/4}$. Then
$$\tfrac12\beta_D(k)\ \le\ \beta_{\rm pb}(k)\ \le\ \beta_D(k).$$
- **$k=3$:** a phased layer with $\chi_\delta(\psi_\sigma)\le n^{3/2-\epsilon}$ would give $\chi_{\delta'}(D^n_3)\le n^{3-2\epsilon}$, i.e. a robust failure of Conjecture H. But a phased layer at the barrier level $n^2$ is **not** excluded: $n^4\ge n^3$ is no contradiction. So **at $k=3$ the barrier is not decided by any transfer from $D$**; under Conjecture H one only gets $\beta_{\rm pb}(3)\ge3/2$.
- **$k=5$:** a phased layer with $\chi_\delta(\psi_\sigma)\le n^{2+\epsilon}$ would give $\chi_{\delta'}(D^n_5)\le n^{4+2\epsilon}$. So **if $\beta_D(5)>4$ (e.g. under Conjecture H at $k=5$), then $\beta_{\rm pb}(5)>2$: every phased layer at $k=5$ is superquadratic, and the barrier does not bite at $k=5$** at near-full capture.
- In general the phase-blind statement "$\beta_{\rm pb}(k)>2$" is implied by $\beta_D(k)>4$. It is consistent with Conjecture H for $k\ge5$ and not for $k\le4$.

*Caveat (important for the capture-exponent form of the program).* Thm 2.3 needs near-full capture ($\delta\lesssim N^{-1/4}$), because $\Phi(f)$ is uncontrolled for a constant-capture approximant: off-layer spikes can dominate $\sum\lvert f\rvert^4$. So the corollary constrains a phase-blind proof **of a rank bound at polynomially small $\delta$**, not the stronger phase-blind **capture** bound $\mathrm{cap}_M\le CM^aF$ at all capture levels. A $\sigma$ with $\mathrm{cap}_{n^2}(\psi_\sigma)\ge c$ but no near-full cheap approximant would still kill the capture-exponent form while leaving Cor 2.4 intact. Under a junk-spread condition $\sum_{x\notin\Lambda}\lvert f\rvert^4\le C/N$ and on-layer flatness up to constants, Lemma 2.2 applies at constant capture as well (then $\Phi(f)=O(1)$).

## 3. Low-complexity phases cannot be cheap: the layer Clifford rank

**Definition.** For $\sigma:\Lambda\to\mathbb C$ let $r_\Lambda(\sigma)$ be the least $r$ such that $\sigma=\sum_{j\le r}\alpha_j\tau_j$ **on $\Lambda$** with Clifford phase functions $\tau_j$, and let $A_\Lambda(\sigma)$ be the least $\sum_j\lvert\alpha_j\rvert$ over such representations with $r_\Lambda(\sigma)$ terms.

**Proposition 3.1 (diagonal transfer). Proved.** For unimodular $\sigma$:
- $\chi(\psi_\sigma)\le r_\Lambda(\sigma)\,\chi(D)$ and $\chi(D)\le r_\Lambda(\sigma)\,\chi(\psi_\sigma)$;
- robustly, $\chi_{A\delta}(D)\le r_\Lambda(\sigma)\,\chi_\delta(\psi_\sigma)$ and $\chi_{A\delta}(\psi_\sigma)\le r_\Lambda(\sigma)\,\chi_\delta(D)$, with $A=A_\Lambda(\sigma)$.

*Proof.* $\bar\sigma=\sum\bar\alpha_j\bar\tau_j$ on $\Lambda$, and $r_\Lambda(\bar\sigma)=r_\Lambda(\sigma)$. Let $h=\sum_j\bar\alpha_j\bar\tau_j$ on all of $\mathbb F_2^n$; $\lVert h\rVert_\infty\le A$. If $f=\sum_{l\le M}c_ls_l$ approximates $\psi_\sigma$ within $\delta$, then $hf=\sum_{j,l}\bar\alpha_jc_l\,\bar\tau_js_l$ is a combination of $rM$ stabilizer states ($\bar\tau_j$ acts as a diagonal Clifford), and $h\psi_\sigma=N^{-1/2}\bar\sigma\sigma\mathbf 1_\Lambda=D$ because $h=\bar\sigma$ on $\Lambda$. So $\lVert hf-D\rVert\le\lVert h\rVert_\infty\delta\le A\delta$. The other direction is symmetric. $\square$

So **a phased layer cheaper than $D$ by a factor $Q$ needs $r_\Lambda(\sigma)\ge Q$.** At $k=3$, if $\chi(D^n_3)\approx n^3$, beating $n^2$ needs $r_\Lambda(\sigma)\gtrsim n$ (and $A_\Lambda$ at most polynomial for the robust version).

**Proposition 3.2 (every $\pm1$ or $\mathbb Z_{2^j}$ pattern is a degree-$k$ phase). Proved.** For every $\sigma:\Lambda_k\to\{\omega^a\}$ ($\omega$ a root of unity) there is a polynomial $P$ of degree $k$ with $\sigma(x)=\omega^{P(x)}$ on $\Lambda_k$, namely $P(x)=\sum_{\lvert T\rvert=k}a_Tx^T$ with $\sigma(1_T)=\omega^{a_T}$.
*Proof.* On $x=1_{T_0}\in\Lambda_k$ the monomial $x^T$ with $\lvert T\rvert=k$ is $[T=T_0]$. $\square$

So "cubic phases $(-1)^{c(x)}$" at $k=3$ are **all** $\pm1$ patterns; "low degree" is not a meaningful restriction at degree $k$. The Clifford patterns ($r_\Lambda=1$) at $k=3$ are the $\pm i^{\cdot}$-twisted two-graph patterns $T\mapsto i^{\ell(T)}(-1)^{e_G(T)+a(T)}$, where $e_G(T)$ counts edges of a graph $G$ inside the triple $T$: about $2^{\binom n2+O(n)}$ of the $2^{\binom n3}$ sign patterns.

**Proposition 3.3 (the natural non-Clifford classes have bounded $r_\Lambda$). Proved.**
- (a) *Symmetric $\sigma$* (depending on $\lvert x\rvert$ only) is constant on $\Lambda$: $r_\Lambda=1$, $\psi_\sigma\propto D$.
- (b) *One-block phases* at $k\le3$: $\sigma(x)=\phi(\lvert x\cap S\rvert)$ for any $S\subseteq[n]$ and any $\phi:\{0,\dots,3\}\to\mathbb C$ has $r_\Lambda(\sigma)\le4$ and $A_\Lambda(\sigma)\le4\sqrt2\max\lvert\phi\rvert$.
- (c) *$T$-type product phases* $\sigma(x)=\omega_8^{\sum_ja_jx_j}$ ($a_j\in\mathbb Z_8$), i.e. $\psi_\sigma=(\bigotimes_jT^{a_j})D$ up to Clifford: at $k=3$, $r_\Lambda\le4$. So applying any number of $T$ gates to $D^n_3$ changes $\chi$ and $\chi_\delta$ by a factor at most $4$ (up to $\delta\mapsto O(\delta)$).
- (d) *$b$-block phases* at $k=3$: $\sigma(x)=\phi(\lvert x\cap S_1\rvert,\dots,\lvert x\cap S_b\rvert)$ for a partition $S_1,\dots,S_b$ of $[n]$ has $r_\Lambda\le64\binom{b+2}3$, polynomial in $b$ (and $A_\Lambda\le2^{3/2}\cdot\binom{b+2}3\cdot64\max\lvert\phi\rvert$, crude).

*Proof.*
- (a) Trivial.
- (b) At $k=3$ the four functions of $j=\lvert x\cap S\rvert$ given by $1$, $i^{j}$, $(-1)^{\binom j2}$ and $i^j(-1)^{\binom j2}$ are Clifford phase functions ($i^{\lvert x\cap S\rvert}$ is $\mathbb Z_4$-linear, $(-1)^{e_2(x_S)}$ is quadratic). On $j=0,1,2,3$ their value vectors are $(1,1,1,1)$, $(1,i,-1,-i)$, $(1,1,-1,-1)$, $(1,i,1,i)$. Sums and differences give $2(1,1,0,0)$, $2(1,i,0,0)$, $2(0,0,1,1)$, $2(0,0,1,i)$, which span $\mathbb C^4$. Every $\phi$ on $\{0,1,2,3\}$ is therefore a combination of the four. For example $\mathbf 1_{j=0}=\big(i(1,1,0,0)-(1,i,0,0)\big)/(i-1)$ uses the four functions with coefficients of modulus $1/(2\sqrt2)$; so each point indicator has $A\le\sqrt2$ and $A_\Lambda(\sigma)\le4\sqrt2\max\lvert\phi\rvert$.
- *$k=5$ is different (not proved).* There $j\in\{0,\dots,5\}$, symmetric Clifford phases of $x_S$ see only $j\bmod4$ (round 15), and the pair $(j\bmod4,(5-j)\bmod4)$ does not separate $j=1$ from $j=5$, or $0$ from $4$. So $\omega_8^{\lvert x\cap S\rvert}$ on $\Lambda_5$ may have large $r_\Lambda$. **Open:** is $r_\Lambda(\omega_8^{\lvert x\cap S\rvert})$ bounded on $\Lambda_5$?
- (c) Put $S=\{j:a_j\text{ odd}\}$. Then $\omega_8^{\sum a_jx_j}=i^{\sum_j\lfloor a_j/2\rfloor x_j}\cdot\omega_8^{\lvert x\cap S\rvert}$, the first factor a Clifford phase function. Apply (b) to $\phi(j)=\omega_8^j$.
- (d) On $\Lambda_3$ the vector $(\lvert x\cap S_i\rvert)_i$ is a composition of $3$ into $b$ parts; there are $\binom{b+2}3$ of them. The indicator of one composition is a product of at most $3$ one-block indicators $[\lvert x\cap S_i\rvert=j_i]$ (the remaining blocks are then forced to $0$ on $\Lambda_3$), each of $r_\Lambda\le4$ by (b), and products of Clifford phase functions are Clifford. $\square$

**Reading.** The obvious non-Clifford candidates the task lists (cubic phases of a structured kind, $\omega$-phases of weights, $T$-type product phases, block-symmetric phases) are all within a constant or polynomial-in-$b$ factor of $D$ itself. A cheap phased layer at $k=3$ must have $r_\Lambda(\sigma)\ge n^{1-o(1)}$ (if $\chi(D^n_3)=n^{3-o(1)}$), i.e. be **far from every short sum of Clifford patterns on the layer**, and by Prop 3.3(d) far from every phase that depends on the triple only through a partition into $\le n^{1/3}$ blocks. Typical (random) sign patterns do have $r_\Lambda$ huge; §5 shows they are not cheap either.

## 4. Coherent (Kerdock-type) alignment: the phase buys nothing that the Gram does not already allow

**Proposition 4.1 (alignment is a choice of overlap vector only). Proved.** For a family $s_1,\dots,s_M$ with Gram $G$ and $a_l(\sigma)=\langle s_l,\psi_\sigma\rangle$,
$$\mathrm{cap}(V;\psi_\sigma)=a(\sigma)^\dagger G^{-1}a(\sigma)\le\frac{\lVert a(\sigma)\rVert^2}{\lambda_{\min}(G)}\le\frac{\sum_l\lvert A_l\cap\Lambda\rvert^22^{-d_l}}{N\lambda_{\min}(G)}\le\frac{M\rho_k}{N\lambda_{\min}(G)} .$$
- $G$ does not depend on $\sigma$. The target phase only rotates and rescales the entries of $a$, with $\lvert a_l(\sigma)\rvert\le\lvert A_l\cap\Lambda\rvert2^{-d_l/2}N^{-1/2}$, and "aligning $\sigma$ with every $s_l$ on its layer part" (possible when the layer parts are consistent) attains this entrywise maximum.
- So **amplification beyond $M\rho_k/N$, for any $\sigma$, requires $\lambda_{\min}(G)\to0$, i.e. junk cancellation, which is a property of the family alone.** The phase can only decide whether $a$ points into the small eigenspaces of $G$.

*Proof.* Standard ($P_V$ in the non-orthogonal basis), and $\lvert\langle s_l,\psi_\sigma\rangle\rvert\le2^{-d_l/2}N^{-1/2}\lvert A_l\cap\Lambda\rvert$. $\square$

**Proposition 4.2 (single-flat quadratic clusters, phase-blind). Proved.** Let $A$ be a $d$-flat, $p=\lvert A\cap\Lambda\rvert\le D(d)$, and $V$ the span of the $M=2^r$ states $2^{-d/2}(-1)^q\mathbf 1_A$, $q\in S$, $S$ an $r$-dimensional space of quadratic forms on $A$ (the Fourier / Kerdock-dual clusters of round 21, with arbitrary complex coefficients). Then
$$\kappa(V)\ \le\ \min\big(p,\ p^2M^22^{-d}\big),\qquad\text{so}\qquad \frac{\kappa(V)}{M}\ \le\ p^{3/2}2^{-d/2}\ \le\ D(d)^{3/2}2^{-d/2}=O_k(1).$$
*Proof.* With a basis $q_1,\dots,q_r$ of $S$ and $Q=(q_1,\dots,q_r):A\to\mathbb F_2^r$, every $f\in V$ is $f=H\circ Q$ for an arbitrary $H:\mathbb F_2^r\to\mathbb C$ (the Fourier transform of the coefficient vector). Put $Z_y=Q^{-1}(y)$ and $p_y=\lvert Z_y\cap\Lambda\rvert$. Then
$$\lVert f\rVert_{1,\Lambda}^2=\Big(\sum_y\lvert H(y)\rvert p_y\Big)^2\le\Big(\sum_y\lvert H(y)\rvert^2\lvert Z_y\rvert\Big)\Big(\sum_{y:p_y>0}\frac{p_y^2}{\lvert Z_y\rvert}\Big)=\lVert f\rVert^2\sum_{y:p_y>0}\frac{p_y^2}{\lvert Z_y\rvert}.$$
A nonempty $Z_y$ is the zero set on $A\cong\mathbb F_2^d$ of $r$ polynomials of degree $\le2$, so Warning's second theorem gives $\lvert Z_y\rvert\ge2^{d-2r}=2^dM^{-2}$. Hence $\kappa\le\sum_yp_y^2M^22^{-d}\le p^2M^22^{-d}$. Also $p_y\le\lvert Z_y\rvert$ gives $\kappa\le\sum_yp_y=p$. Finally $\min(p/M,p^2M2^{-d})\le p^{3/2}2^{-d/2}$. $\square$

This is zoo §5.1 upgraded to the worst target phase: **within one flat, Kerdock-type amplification cannot be rescued by choosing $\sigma$**. The reason is visible in the proof: $H$ is already arbitrary, so every such cluster is automatically "phase-blind optimal", and the only obstruction is the fibre size (junk), which is phase-independent.

**Proposition 4.3 (label constructions: phase freedom is free, junk is the obstruction). Proved for vertex labels; Sketch in general.** Take $k=2$ for transparency, the mod-4 filter $F(x)=\mathbf 1[\lvert x\rvert\equiv2\ (4)]$ on an $m$-subcube (a combination of $4$ Clifford phases $i^{t\lvert x\rvert}$), and graphs $G_z=\{e:\langle z,u_e\rangle=1\}$ for an edge labelling $u:E(K_m)\to\mathbb F_2^r$, $z\in\mathbb F_2^r$. Since $(-1)^{q_{G_z}(x)}=(-1)^{\langle z,\sum_{e\subseteq x}u_e\rangle}$, the span of the $4\cdot2^r$ states $F\cdot i^{\cdot}(-1)^{q_{G_z}}$ contains
$$f(x)=F(x)\,H\Big(\sum_{e\subseteq x}u_e\Big)\qquad\text{for every }H:\mathbb F_2^r\to\mathbb C .$$
- On the layer $f(1_e)=H(u_e)$: **any phase pattern that is a function of the label is free.** With $H$ supported on $U=u(E)$, an exact phased layer arises if $U$ avoids all clique sums $\sum_{e\subseteq x}u_e$ with $\lvert x\rvert\equiv2\ (4)$, $\lvert x\rvert\ge6$.
- *Vertex labels* $u_{ij}=a_i+a_j+b$: the clique sum is $\sum_{i\in x}a_i+b$ (as $\lvert x\rvert-1$ and $\binom{\lvert x\rvert}2$ are odd), so the condition is that no even set of $\ge4$ vertex labels sums to $0$. The dependency code of $(a_i)$ has dimension $\ge m-r$, its even subcode dimension $\ge m-r-1$, and a binary code all of whose nonzero words have weight $2$ has dimension $\le2$. So $r\ge m-3$, i.e. $2^{m-1}$ states for $\binom m2$ points. Exponentially bad, whatever $H$.
- *General labels* (Sketch): the junk points are all $x$ with $\lvert x\rvert\equiv2\ (4)$, about $2^{m-2}$ of them, and a structureless labelling hits $U$ at a fraction $\lvert U\rvert2^{-r}$ of them; approximate versions then need $2^r\gtrsim2^m$. Linear structure (vertex labels, subspaces) is killed by Fourier-simplicity as above.

**Reading.** In every coherent construction I could write down, the layer values are an arbitrary function of some label, so the target phase is a free parameter already, and the construction fails (or succeeds) for phase-independent reasons: fibre sizes / junk. This is the mechanism behind Prop 4.1: the target phase enters only through $a$, never through $G$.

## 5. Random phases are never cheap for a fixed family

**Proposition 5.1. Proved.** Let $\sigma$ be i.i.d. uniform on the unit circle (or on $\{\pm1\}$) over $\Lambda$. For every subspace $V$ of dimension $M$,
$$\mathbb E_\sigma\,\mathrm{cap}(V;\psi_\sigma)=\frac{\mathrm{tr}(P_VP_\Lambda)}N=\frac1N\sum_{x\in\Lambda}\lVert P_V\delta_x\rVert^2\le\frac MN .$$
With high probability simultaneously for all $V$ spanned by $M$ stabilizer states, $\mathrm{cap}_M(\psi_\sigma)\le C Mn^2/N$.
*Proof.* $\mathrm{cap}(V;\psi_\sigma)=N^{-1}\sigma^\dagger Q\sigma$ with $Q=P_\Lambda P_VP_\Lambda$, and $\mathbb E\sigma\sigma^\dagger=I$. For the second claim: $Q\succeq0$, $\lVert Q\rVert\le1$, $\lVert Q\rVert_F^2\le\mathrm{tr}Q\le M$, so Hanson–Wright gives $\Pr[\sigma^\dagger Q\sigma\ge M+t]\le\exp(-c\min(t^2/M,t))$. There are at most $2^{M(n^2/2+O(n))}$ choices of $M$ stabilizer states; take $t=CMn^2$ and a union bound. $\square$

So a **fixed** family captures a random phased layer at the orthonormal rate $M/N$ on average: a cheap $\sigma$, if one exists, is a needle, correlated with the family's small Gram eigenvectors (Prop 4.1). The union bound only gives $\chi_\delta(\psi_\sigma)\ge cN/n^2$ for random $\sigma$ (linear at $k=3$), no better than coverage. **Conjecture 5.2:** for random $\sigma$, $\chi_\delta(\psi_\sigma)\ge N/\mathrm{polylog}$ at constant $\delta$.

## 6. The $\kappa$ question, answered as far as I can

The task's reformulation: can $\kappa(V)$ (equivalently $\kappa_U$) be $\gg M\,\mathrm{polylog}$ for a span of $M\le n^{2+\epsilon}$ stabilizer states?

**Proposition 6.1 (flat amplifiers transfer with exponent doubling). Proved.** Suppose $V$ is spanned by $M$ stabilizer states and $f\in V$ is a unit vector with on-layer support $Y=\mathrm{supp}f\cap\Lambda$ and flatness defect $\Phi_Y(f)=\lvert Y\rvert\sum_x\lvert f\rvert^4/(\sum_Y\lvert f\rvert^2)^2$. Then
$$\kappa(V)\ \ge\ \lVert f\rVert_{1,\Lambda}^2\qquad\text{and}\qquad \mathrm{cap}_{M^2}\big(\lvert Y\rvert^{-1/2}\mathbf 1_Y\big)\ \ge\ 1/\Phi_Y(f).$$
Consequently, if the **phase-aware** program holds for plain sub-targets with exponent $a$ (i.e. $\mathrm{cap}_{M'}(\lvert Y\rvert^{-1/2}\mathbf 1_Y)\le CM'^a\rho_k/\lvert Y\rvert$), then every such $f$ has
$$\lvert Y\rvert\ \le\ C\rho_k\,\Phi_Y(f)\,M^{2a}.$$
*Proof.* Lemma 2.2 with $N$ replaced by $\lvert Y\rvert$ and $D$ by $\lvert Y\rvert^{-1/2}\mathbf 1_Y$; then combine the two capture statements. $\square$

**Answer (partial).**
1. **For junk-light, layer-flat amplifiers ($\Phi=O(1)$): $\kappa\le C'M^{2a}$**, where $a$ is the true plain exponent. So phase-blindness costs at most a doubling of the capture exponent on such vectors. Under Conjecture H ($a=1$) they have $\kappa\lesssim M^2$. This does not reach the $M\,\mathrm{polylog}$ that Conj 6.1 of route 37 asks for, and it does not exclude $\kappa\approx M^{3/2}$ at $k=3$, which is exactly what would cap phase-blind methods at $\chi\gtrsim n^2$.
2. **For spiky or junk-heavy amplifiers ($\Phi\gg1$)** nothing transfers: the squaring trick sees the spikes. I have no bound there beyond route 37's certificates.
3. **Lower bounds:** only linear ones are known (§1). Every structured family (single flats, Fourier and Kerdock clusters with arbitrary target phase, chains, stars, gadgets, label constructions) has $\kappa=O(M)$, by 37 Prop 1.2 and Props 4.1–4.3 here.

So the question is **open**, but it is now sandwiched: $\kappa$-amplification at exponent $b$ (i.e. $\kappa\approx M^b$) by flat vectors forces plain amplification at exponent $\ge b/2$. At $k=3$ the dangerous range is $3/2\le b\le2$, which corresponds to plain exponents $3/4\le a\le1$ and is therefore **consistent with Conjecture H**. At $k=5$ the dangerous range is $5/2\le b$, which (for flat amplifiers, $\Phi=O(1)$) forces $a\ge5/4$ and hence $\chi_\delta(D^n_5)\le n^{4+o(1)}$ at constant capture, contradicting Conjecture H at $k=5$.

## 7. Summary table of phased candidates (all $k=3$ unless noted)

| $\sigma$ | $r_\Lambda(\sigma)$ | $\chi_\delta(\psi_\sigma)$ vs $\chi_\delta(D)$ | status |
|---|---|---|---|
| Clifford $i^\ell(-1)^q$ | $1$ | equal | Proved (37) |
| symmetric (function of $\lvert x\rvert$) | $1$ | equal | Proved, 3.3(a) |
| one-block $\phi(\lvert x\cap S\rvert)$, incl. $\omega_8^{\lvert x\cap S\rvert}$ | $\le4$ | within factor $4$ | Proved, 3.3(b) |
| any $T$-type product phase $\omega_8^{\sum a_jx_j}$ | $\le4$ | within factor $4$ | Proved, 3.3(c) |
| $b$-block phases | $\le64\binom{b+2}3$ | within that factor | Proved, 3.3(d) |
| general $\pm1$ pattern (= any cubic phase) | up to $\approx N$ | $\ge\chi_{\delta'}(D)^{1/2}$ at $\delta\le\eta N^{-1/4}$ | Proved, Thm 2.3 |
| random $\sigma$ | huge | $\ge cN/n^2$; conj. $\ge N/\mathrm{polylog}$ | Proved / Conj 5.2 |
| single-flat Kerdock / Fourier alignment | — | $\kappa/M=O_k(1)$ | Proved, 4.2 |
| label constructions (vertex labels) | — | exponential | Proved, 4.3 |
| $T$-type one-block at $k=5$ | unknown | unknown | Open (3.3 remark) |

## Hand-back

**No cheap phased layer found; no barrier flag.** Q 6.2 is not decided at $k=3$. It is (conditionally) harmless at $k\ge5$.

**Main results.**
1. **Proved, Prop 1.1.** Q 6.2 is exactly the growth of $K_n(M)=\sup\kappa$ over $M$-spans. The phase-blind program at exponent $a$ is equivalent to $K_n(M)\le C\rho_kM^a$. It also asserts Conjecture H **for all phased sub-layers** $(Y,\sigma)$, a strictly stronger claim than for $D$. $K$ is superadditive and scale-free (subcube embedding), so one small cheap phased layer propagates.
2. **Proved, Lemma 2.1–Thm 2.3 (squaring; the new phase-sensitive tool).** $\lvert f\rvert^2$ of an $M$-term stabilizer combination is an $M^2$-term one. Hence $\chi_{\delta'}(D)\le\chi_\delta(\psi_\sigma)^2$ for $\delta\le\eta N^{-1/4}$, $\delta'^2\le4(\delta+\eta)$; exactly, $\chi(\mathbf 1_Y)\le\chi(\sigma\mathbf 1_Y)^2$. So $\tfrac12\beta_D\le\beta_{\rm pb}\le\beta_D$.
   - **$k=5$:** a phased layer of rank $\le n^{2+\epsilon}$ forces $\chi_{\delta'}(D^n_5)\le n^{4+2\epsilon}$. Under Conjecture H at $k=5$ (indeed under $\beta_D(5)>4$) **every** phased $k=5$ layer is superquadratic, so the barrier does not bite at $k=5$ at polynomially small $\delta$.
   - **$k=3$:** only $\beta_{\rm pb}\ge3/2$ follows. A phased layer of rank $n^2$ is consistent with everything known.
   - *Caveat:* this constrains phase-blind **rank** proofs at $\delta\lesssim N^{-1/4}$, not the capture-exponent form at constant capture (flatness defect $\Phi$ uncontrolled there).
3. **Proved, Props 3.1–3.3 (diagonal transfer).** $\chi(\psi_\sigma)$ and $\chi(D)$ differ by at most the layer Clifford rank $r_\Lambda(\sigma)$ (robustly with $\delta\mapsto A_\Lambda\delta$). Every $\pm1$ pattern is a cubic phase (so "low degree" means nothing at degree $k$). Symmetric phases, one-block phases, **all $T$-type product phases** and $b$-block phases have $r_\Lambda\le4$ resp. $64\binom{b+2}3$ at $k=3$. A cheap $k=3$ phased layer needs $r_\Lambda\gtrsim n$: far from every short sum of Clifford patterns.
4. **Proved, Props 4.1–4.3 (Kerdock-type alignment).** The Gram is $\sigma$-independent. Amplification for any $\sigma$ needs $\lambda_{\min}(G)\to0$, which is phase-independent junk cancellation. Single-flat quadratic clusters have $\kappa/M\le D(d)^{3/2}2^{-d/2}=O_k(1)$ **for the worst target phase** (Warning fibres). In label constructions the layer phase is already free, and they fail on junk (exponentially, for vertex labels).
5. **Proved, Prop 5.1.** A fixed family captures a random phased layer at the rate $M/N$ on average. The union bound gives only a linear lower bound for random $\sigma$ (Conj 5.2: $N/\mathrm{polylog}$).
6. **Proved, Prop 6.1.** Flat, junk-light $\kappa$-amplifiers transfer with exponent doubling: $\kappa\le C\Phi M^{2a}$. At $k=3$ the dangerous $\kappa\approx M^{3/2..2}$ is consistent with Conjecture H. At $k=5$ the dangerous $\kappa\gtrsim M^{5/2}$ would refute it.

**Best exponent.** Unchanged (no new lower bound on $\chi_\delta(D^n_k)$). Structural: $\beta_{\rm pb}(k)\ge\beta_D(k)/2$.

**Verdict on Q 6.2.**
- The barrier **cannot be confirmed**: every natural non-Clifford phase is within a constant (or polynomial-in-blocks) factor of $D$, and every coherent family's gain is phase-independent.
- It **cannot be refuted at $k=3$** by transfer from $D$: squaring loses exactly the factor that matters ($n^{3/2}$ versus $n^2$).
- **At $k=5$ it is refuted conditionally** on $\chi(D^n_5)\ge n^{4+\epsilon}$ (much weaker than Conjecture H).

**Recommendations.**
1. **Move the phase-blind program to $k=5$.** The brief already allows $k=5$ (target $a<5/2$). There the phase-blind statement is implied by the plain one with a lot of room, so phase-blindness is not a real limitation. At $k=3$ the program should either accept the risk or add a phase-sensitive input. The squaring lemma is one; the Gauss-sum structure of the target on flats is another.
2. **Cheap numerics (decisive at small scale).** Compute $\min_\sigma\chi(\psi^{(d)}_\sigma)$ and $\min_\sigma\chi_\delta$ for $k=3$, $d\le9$, with $\sigma$ ranging over $\pm1$ and $\mathbb Z_4$ patterns modulo Clifford patterns (orbit reps under $S_d$ times two-graph twists). Compare the ratio $\binom d3/\min_\sigma\chi$ with $\binom d3/\chi(D^d_3)$ (known: $\chi(D^6_3)=2$, $\chi(D^7_3)=3$). A ratio growing visibly faster than for $\sigma=1$ is the barrier; by Prop 1.1(d)–(e) it propagates to all $n$.
3. **Open questions left:**
   - $r_\Lambda(\omega_8^{\lvert x\cap S\rvert})$ on $\Lambda_5$;
   - a squaring-type transfer at constant capture (control of $\Phi$ for optimal $\kappa$-vectors, e.g. by a dyadic level-set flattening);
   - any transfer with exponent loss $<3/2$ instead of $2$, which would settle $k=3$ (a cheap phased layer at $n^{2}$ would then refute Conjecture H).

**Needs from other routes.** The numerics of recommendation 2 (route 01/27's search with the target phase as a variable). A referee for Thm 2.3 and Prop 3.3(b)–(c); both are short.
