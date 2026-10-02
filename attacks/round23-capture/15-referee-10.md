# Referee report on route 10 (`10-webs.md`)

**Status (2026-09-27): DONE.** No Wrong verdict on any exponent-carrying claim. $\gamma_E\le M$ in Thm 2.4/6.1 is wrong (fix: $\le1+\binom{\lvert I(E)\rvert}2$). Lemma 5.5 has a gap (needs common points), fixed here by a directional version. The Q 7.3 "no" is a gap (transverse blocks). See the Hand-back.

Referee: agent 15. Scope as assigned: everything in `10-webs.md` except Lemma 1.2, Lemma 1.3 and Thm 1.4, which the coordinator has already verified and I use freely. Notation is 10's: $N=\binom nk$, $D(d)=\binom d{\le k}$, $F=\rho_k/N$, pieces $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{A_j}$.

A fact used several times: $d\mapsto D(d)2^{-d}$ is non-increasing. It equals $1$ for $d\le k$, and for $d\ge k$ we have $D(d+1)=D(d)+\binom d{\le k-1}<2D(d)$. So every "cost" bound may use a lower bound on the block dimension.

## (1) Cor 1.5 and the exact dimension threshold

**Verdict: Correct.** Remark 1 after Thm 1.4 needs a small fix (below).

*Check of the proof.* $\mathbf 1_{A_j}$ with $A_j=a_j+\vec A_j$ has Fourier transform $\hat{\mathbf 1}_{A_j}(\xi)=2^{m_j-n}\chi_\xi(a_j)\mathbf 1[\xi\in\vec A_j^\perp]$. So its Fourier support is the subspace $\vec A_j^\perp$ itself, i.e. the coset with $\xi_0=0$. Take $\sigma=\overline{\mathrm{sgn}f}$ on $\Lambda$ (and $0$ where $f=0$). Then $\lvert\sigma\rvert\le1$ and $\lVert f\vert_\Lambda\rVert_1=\langle f,\sigma\mathbf 1_\Lambda\rangle=\langle f,\hat P_S\sigma\mathbf 1_\Lambda\rangle\le\lVert f\rVert_2\lVert\hat P_S\sigma\mathbf 1_\Lambda\rVert$.

Lemma 1.3 is stated for the counting-measure norm, and I re-checked it in that norm: $\lVert E_Rg\rVert^2=\sum_C\lvert\sum_{C}g\rvert^2/\lvert C\rvert$. So it bounds the last factor squared by $\sum_j\Sigma(\vec A_j)\le\sum_jD(m_j)2^{-m_j}N$.

*Exact threshold.* For the flat target $u=N^{-1/2}\mathbf 1_\Lambda$, $\mathrm{cap}(\mathrm{span})\le\sup_f\lVert f\vert_\Lambda\rVert_1^2/(N\lVert f\rVert^2)$, so the conclusion "$\le\rho_k\lVert f\rVert^2$" is exactly $\mathrm{cap}\le F$. By monotonicity of $D(d)2^{-d}$ it holds iff
$$2^{D_0}\ \ge\ \frac{M\,N\,D(D_0)}{\rho_k}.$$
With $N\le n^k/k!$ and $D(d)\le2d^k/k!$ for $d\ge2k$, a sufficient condition is
$$D_0\ \ge\ k\log_2n+\log_2M+k\log_2D_0+1-2\log_2k!-\log_2\rho_k .$$
This is the stated $k\log_2n+\log_2M+k\log_2D_0+O_k(1)$, and $O_k(\log\log n)$ for $M=n^{O(1)}$.

Worked instance: $k=3$, $M=n^{2+\epsilon}$, $n=10^6$. We need $2^{D_0}\gtrsim n^{5+\epsilon}D_0^3/(36\rho_3)$, which gives $D_0\approx110$ at $\epsilon=0$.

The threshold is a sufficient one. The step $\Sigma(R)\le D(r)2^{-r}N$ is tight only if every coset of $R$ that meets $\Lambda$ meets it in $D(r)$ points, so for specific flats the true threshold can be lower. Only the $k\log_2D_0$ and constant terms are soft; the leading $k\log_2n+\log_2M$ is what the argument needs.

*Fix to Remark 1 (nested chain).* Take $A_1\subset\dots\subset A_t$ with phases $\chi_{\eta_j}$ on $A_j$ and $\Phi=1$. Then $S=\bigcup_j(\eta_j+\vec A_j^\perp)\subseteq\bigcup_j(\eta_j+\vec A_1^\perp)$. This is a *single* coset of $\vec A_1^\perp$ only when all $\eta_j$ agree modulo $\vec A_1^\perp$, for example with all-$+$ phases. In general the cost is $\le\#\{\eta_j\bmod\vec A_1^\perp\}\cdot\Sigma(\vec A_1)/N\le t\,\Sigma(\vec A_1)/N$. Cosmetic.

## (2) Prop 2.3 and Thm 2.4

### Prop 2.3. Verdict: Correct (sign convention cosmetic)

- Item 1: at a common point, $\psi_{jl}\psi_{lm}\psi_{mj}=\bar\omega_j\omega_l\bar\omega_l\omega_m\bar\omega_m\omega_j=1$. Correct.
- Item 2, convention: with $\Phi=\bar\lambda_j\omega_j$ on $A_j$, well-definedness on $W_{jl}$ reads $\psi_{jl}=\bar\omega_j\omega_l=\lambda_l/\lambda_j=\bar\lambda_j\lambda_l$, not $\lambda_j\bar\lambda_l$. The converse gives the same thing. Swap the convention; the content is unaffected.
- Well-definedness at points in three or more supports follows from the pairwise identities. The coboundary criterion is the standard one. The obstruction group is $H^1$ of the 2-complex whose triangles are the triples with a common point, as the text says.
- Hand test, the **quadrant 4-cycle**. In a flat $B=\F_2^2\times\F_2^m$ with coordinates $(u_1,u_2,y)$, take $A_1=\{u_1=0\}$, $A_2=\{u_2=0\}$, $A_3=\{u_1=1\}$, $A_4=\{u_2=1\}$.
  - Consecutive overlaps have codimension $1$, opposite pieces are disjoint, and there are no triple points.
  - With $\omega_1=\omega_2=\omega_3=1$ and $\omega_4=(-1)^{u_1}$ every pair agrees strictly: $c_{34}=-1$ and all other $c=1$.
  - The holonomy is $-1$, so there is no strict gluing. But $\Phi=1$ glues *affinely*, as Prop 2.5 predicts.
- **Prop 2.5 is labelled Proved but its proof says "Proof sketch"**, and only the two-flat case is argued. Relabel it **Sketch**.

### Thm 2.4. Verdict: Correct after fixes (F1)-(F3); the headline "$\gamma_E\le M$" is wrong

*Parts that are right.* I re-derived each of these:
- $\bar\Phi\omega_j=\psi_{j(x),j}$ on $A_j$.
- The label $j(x)=\min T(x)$ is constant on atoms.
- The bijection atoms $\leftrightarrow$ realised lattice flats, $\mathrm{atom}(E)=E\setminus\bigcup_{E'<E}E'$. Proof: $x\in E'\subsetneq E$ with $E'=\bigcap_{I}A_i$ forces $I\subseteq T(x)$, hence $E(x)\subseteq E'$.
- $\mathbf 1_E=\sum_{E'\le E}\mathbf 1_{\mathrm{atom}(E')}$, so Möbius inversion applies.
- $\chi\mathbf 1_{E'}$, with $\chi$ extended to a global affine character, has Fourier support on one coset of $\vec E'^\perp$.
- With strict agreement all characters are trivial, so every block is $\vec E'^\perp$ itself and $\gamma=1$.

**(F1) $\gamma_E\le M$ is false for the proof's count.** The cosets charged at $E'$ are indexed by the characters $\chi_{ij}\vert_{E'}$ (up to sign), one for each pair $i<j$ with $E'\subseteq W_{ij}$ that occurs as $(j(x),j)$ on some atom above $E'$. For a fixed piece $j$ there are $\le\lvert I(E')\rvert$ of them, where $I(E')=\{i:A_i\supseteq E'\}$. Over all pieces the number of *distinct* ones can be quadratic.

*Counterexample.* Let $V$ be a subspace and $g_{\{i,j\}}$ ($1\le i<j\le p$) vectors independent modulo $V$. Put $A_i=V\oplus\mathrm{span}\{g_{\{i,j\}}:j\ne i\}$ and $\omega_i=\chi_{a_i}$, with $a_1,\dots,a_p$ a Sidon set modulo $V^\perp$ (all $a_i+a_j$ distinct on $V$; this exists once $\dim V\ge2\log_2p+O(1)$). Then:
- every pair agrees affinely, $W_{ij}=V\oplus\langle g_{ij}\rangle$, and all triple intersections equal $V$;
- $\mathrm{atom}(W_{ij})=W_{ij}\setminus V$, where piece $j>i$ has $\bar\Phi\omega_j=\chi_{a_i+a_j}$;
- Möbius gives $\chi_{a_i+a_j}\mathbf 1_{W_{ij}}-\chi_{a_i+a_j}\mathbf 1_V$;
- so $V$ carries $\binom p2$ distinct cosets $(a_i+a_j)+V^\perp$, i.e. $\gamma_V\ge\binom p2$ with $p=M$.

(Of course $\Phi=1$ glues this family. The point is only that the first-piece $\Phi$ does not give $\gamma\le M$.)

*Fix:* $\gamma_E\le1+\binom{\lvert I(E)\rvert}2\le M^2/2$. Every threshold that used $\log_2M$ for the lattice term becomes $2\log_2M$; it stays $O(\log n)$.

**(F2) Gauge.** The first-piece $\Phi$ uses the raw $\omega_j$. Unless the $\omega_j$ are first normalised by constants along a spanning tree of the overlap graph ($\omega_j\to\lambda_j\omega_j$ with $c=1$ on tree edges), $\bar\Phi\omega_j$ jumps on essentially every atom even when the holonomy is trivial. The §2 cycle example tacitly regauges; the theorem statement should say so. The sum over $\mathcal L$ should then be restricted to
$$\mathcal L_{\rm ch}=\{E':\ \mu_{\mathcal L}(E',E)\ne0\ \text{for some jump atom }E\},$$
where a jump atom is one on which $\bar\Phi\omega_j$ differs from the piece's base value. The base value itself contributes the single block $\vec A_j$.

This restriction is proved by writing $\bar\Phi\tau_j=c_0\mathbf 1_{A_j}+\sum_E(c_E\chi_E-c_0)\mathbf 1_{\mathrm{atom}(E)}$ before inverting. As stated, the theorem sums over *all* of $\mathcal L$, which is true but almost always vacuous. Any lattice flat of dimension $\le k$ costs $D(e)2^{-e}=1$ by itself.

**(F3) The lattice sum can be huge even after (F2)**, answering the referee question. Suppose a single cut overlap $W$ (the jump atom of a $-1$ holonomy cycle) is crossed by $P$ further pieces meeting $W$ in hyperplanes $H_1,\dots,H_P$ of $W$ in general position. Then:
- the lattice below $W$ contains all $\bigcap_{s\in S}H_s$ with $\mu=(-1)^{\lvert S\rvert}\ne0$;
- the charge is $\sum_{s}\binom Ps\,D(w-s)2^{-(w-s)}$, which is $\ge\binom Pw$ once $P\ge w$ (points cost $1$ each);
- so a single cut costs one extra flat, as 10 §2 claims, **only if no other piece meets the cut overlap** (the hypothesis in 10's example).

This is not a proof artefact that a smarter $\Phi$ avoids in general: $\mathbf 1_{W\setminus\bigcup H_s}$ genuinely has Fourier mass on all the lower cosets. It is the "deep lattice" part of residual (R3), which 10 already labels as a Sketch at the end of §2. It should also be stated as a caveat in the Hand-back's item 3.

*Net.* Theorem 2.4 is correct as an inequality with $\gamma_E:=$ the number of distinct cosets ($\le1+\binom{\lvert I(E)\rvert}2$) and the sum over $\mathcal L_{\rm ch}$ after gauge fixing. Its usefulness is limited to webs whose jump atoms sit over few, high-dimensional lattice flats.

## (3) Lemma 3.2, Thm 3.3, Thm 3.5, Cor 3.4

### Lemma 3.2 (directional Kraft via Schur). Verdict: Correct

Every step checks:
- $\lVert\mathbf 1_Ag\rVert^2=\sum_{\xi,\xi'}\bar a_\xi a_{\xi'}\sum_{x\in A}\chi_{\xi+\xi'}(x)$, and the inner sum has modulus $2^d\mathbf 1[\xi+\xi'\in\vec A^\perp]$.
- The Schur test for the symmetric $0/1$ kernel on $S\times S$ gives $\le2^d\beta\sum\lvert a\rvert^2$.
- Two cosets meet in at most $\lvert R_t^\perp\cap\vec A^\perp\rvert=2^{n-\dim(R_t+\vec A)}$ points, so $\beta\le\sum_t2^{n-\dim(R_t+\vec A)}$.
- With $\sum\lvert a\rvert^2=2^{-n}\lVert g\rVert^2$ this gives exactly $\sum_t2^{\dim(R_t\cap\vec A)-\dim R_t}\lVert g\rVert^2$.
- The union bound over $A$ and $\lVert\mathbf 1_Uw\rVert=\lVert\mathbf 1_Ug\rVert$ (since $\lvert\Phi\rvert=1$) finish it.

Remark: the lemma prices only direction nesting. A low flat whose direction is transverse to every block costs $2^{-\dim R_t+\dim(R_t\cap\vec A)}\approx2^{-\dim R_t}$ no matter how many layer points it has. That is why the low/high split is harmless off nested ladders.

### Thm 3.3. Verdict: Correct

- Step 1 uses 03 Lemma 2.1 (refereed): $\sum_L\lvert c_j\rvert\le\sqrt{M_L}(\sum_L\lvert c_j\rvert^2)^{1/2}\le\sqrt{M_L/\eta}\lVert v\rVert$.
- Step 2: $\lvert\langle v_{\rm lo},v_{\rm hi}\rangle\rvert\le\theta\lVert v_{\rm lo}\rVert\lVert v_{\rm hi}\rVert$ gives $\lVert y\rVert^2\ge(1-\theta)(\lVert v_{\rm lo}\rVert^2+\lVert v_{\rm hi}\rVert^2)$.
- Step 3 is Cauchy–Schwarz.
- Step 4:
  - $\lvert\langle\Pi_{U^c}\tau_j,u\rangle\rvert\le2^{-m_j/2}N^{-1/2}\lvert A_j\cap\Lambda\rvert\le\sqrt{\rho_k/N}=\sqrt F$.
  - Thm 1.4 applies to the sub-target $N^{-1/2}\mathbf 1_{\Lambda\setminus U}$, which is allowed since $\Lambda'\subseteq\Lambda$ is arbitrary.

**Do the types combine additively with only the $\theta$ loss?** Yes. The decomposition $\langle v,u\rangle=\langle v,\Pi_Uu\rangle+\langle v_L,\Pi_{U^c}u\rangle+\langle v_{\rm hi},\Pi_{U^c}u\rangle$ is exact, because $v_{\rm lo}\Pi_{U^c}=0$. Each term is bounded against $\lVert v\rVert$ by a triangle inequality, so the only losses are:
- the $\sqrt{M_L/\eta}$ inflation of $\lVert y\rVert$;
- the angle factor;
- the factor $3$ from $(x+y+z)^2\le3(x^2+y^2+z^2)$ when squaring.

No step compounds across scales.

### Thm 3.5. Verdict: Correct (and cleaner than 3.3)

- Off $U$: $\tilde v_{\rm hi}=v_{\rm hi}=y$, since $v_{\rm lo}$ vanishes there. So $\lVert\mathbf 1_{U^c}\tilde v_{\rm hi}\rVert\le\lVert y\rVert$.
- $\tilde v_{\rm hi}\in Y$, so Lemma 3.2 gives $\lVert\mathbf 1_U\tilde v_{\rm hi}\rVert\le\theta\lVert\tilde v_{\rm hi}\rVert$.
- Hence $(1-\theta^2)\lVert\tilde v_{\rm hi}\rVert^2\le\lVert y\rVert^2$.
- $\langle v_{\rm hi},\Pi_{U^c}u\rangle=\langle\tilde v_{\rm hi},\Pi_{U^c}u\rangle$, and Thm 1.4 applies to $\tilde v_{\rm hi}$.

Note that this argument never uses the angle between $v_{\rm lo}$ and $v_{\rm hi}$. It only uses that $Y$ puts little mass on $U$. The "re-gluing" consequence is correct as stated, provided every disagreement set lies inside $U$ (so that $\tilde\tau_j:=\lambda_j\Phi 2^{-m_j/2}\mathbf 1_{A_j}$ equals $\tau_j$ off $U$).

### Cor 3.4. Verdict: Correct after cosmetic fixes (C1)-(C3); the scope list needs (C4)

Main line:
- $\theta^2\le\lvert H_{\rm lo}\rvert\cdot\lvert H_{\rm hi}\rvert\cdot2^{T-r_\ast}\le M^22^{T-r_\ast}\le\tfrac14$ by the first clause. This is the $2\log_2M$ gap, and it is exactly what Def 3.1's crude bound needs.
- $\mathrm{cost}\le MD(r_\ast)2^{-r_\ast}$ by monotonicity.
- The requirement is $8M^2D(r_\ast)2^{-r_\ast}\le n^{-k}\le F$, i.e. $r_\ast\ge k\log_2n+2\log_2M+\log_2D(r_\ast)+3$. The stated $3\log_2M$ is more than enough.

The cosmetic fixes:
- **(C1)** $(1+\sqrt{2M})^2\le4M$ fails for $M\le2$ ($5.83>4$ at $M=1$). Use $(1+\sqrt{2M})^2\le6M$, which only changes the additive constant in $r_\ast$.
- **(C2)** The final constant. $3(MD(T)/N+2MF+F)\le3M(D(T)+3\rho_k)/N$, so $\chi_\delta\ge(1-\delta^2)N/(3(D(T)+3\rho_k))$, not $/(3(D(T)+2\rho_k+1))$. Harmless.
- **(C3)** $r_j$ is the dimension of the twisted radical (block), not of the piece. For glued pieces they coincide.

**(C4) Scope list: the multi-block entries need the block count and block dimensions in the gap.** The corollary is proved for $T_j=1$. Three bullets of "What the class contains" have $T_j>1$:
- affinely agreeing pair: $2$ blocks;
- close pair with low-rank disagreement: $3$ blocks $\vec A_2,\vec W,R_\psi$;
- webs with holonomy: one block per charged lattice flat.

For these the correct hypothesis is: every block of every high piece has dimension $\ge r_\ast'$, where $r_\ast'$ is $r_\ast$ with $M$ replaced by $B_{\rm tot}=\sum_jT_j$ (both $\theta^2\le MB_{\rm tot}2^{T-r'_\ast}$ and $\mathrm{cost}\le B_{\rm tot}D(r'_\ast)2^{-r'_\ast}$).
- For pairs this changes constants only.
- For holonomy webs it fails as soon as a charged lattice flat (see (F3)) has dimension below $T+\log_2(MB_{\rm tot})$. Such a low block also *nests* with the low pieces and breaks $\theta$.

So "every strictly or affinely glued web of any shape" is right, since a glued web has $T_j=1$. "Webs with holonomy" is in the class only when the charged lattice is small and high-dimensional.

*Adversary checks for §3.*
- **Nested chain** with a gap of $g$ dimensions: $\theta^2=\sum_{a,b\ge0}2^{-(g+1+a+b)}=2^{1-g}$. I confirm the table entry, and $g\ge3$ suffices.
- **Path basis, Fibonacci plane chain, rigid 3-dim, $\delta_0$ gadget:** these all go to $H_{\rm lo}$, and the coverage term is what prices them (e.g. path basis: $\lvert\Lambda\cap U\rvert\le2M$). No contradiction.
- **16/15 sieve pair** on a 10-set, with both pieces in $H_{\rm lo}$: the bound $\mathrm{cap}\le120/N$ is consistent with the true $\tfrac{16}{15}\cdot2\cdot28.125/N=60/N$.
- **32/31:** all pieces are in $L$ with $\eta=31/32$ and $U=\emptyset$, so $\mathrm{cap}\le MF/\eta=\tfrac{32}{31}MF$. This is exactly the sharp value; there is no factor-3 loss when only one term is present.

## (4) Thm 5.1 (anatomy)

**Verdict: Correct after a definitional fix (A1).**

**(A1) Circular definition.** "Wild" means "not tame modulo $U$", but the proof defines $U$ as the union of the low pieces, the *wild* pieces and $\mathcal Z$. Fix: define wildness relative to
$$U^\ast=\bigcup_{j\in H,\ \dim A_j\le T}A_j\ \cup\ \bigcup\mathcal Z .$$
The proof's $U=U^\ast\cup\bigcup_{\rm wild}A_j$ contains $U^\ast$, and tame modulo $U^\ast$ implies tame modulo $U$: a function equal to $\tau_j$ off $U^\ast$ equals it off $U$. With this definition the proof is unchanged.

*Arithmetic check.*
- If (a), (b) and (c) all fail, then $\lvert\Lambda\cap U\rvert<3(1-\delta^2)N/72$.
- Since $M\ge1$, $F\le(1-\delta^2)/72$ and $2MF\le2(1-\delta^2)/72$.
- Per-piece cost $\le F/(8M^2)$ gives total $\mathrm{cost}\le F/(8M)$. With $\theta\le\tfrac12$ and $(1+\sqrt{2M})^2\le6M$, the squared third term is $\le6M\cdot\tfrac43\cdot F/(8M)=F$. So "cost term squared $\le F$" holds.
- Total: $\mathrm{cap}\le3\cdot6(1-\delta^2)/72=(1-\delta^2)/4<1-\delta^2$. Correct.
- The values $T=c_kn^{(1-\epsilon)/3}$ ($k=3$) and $c_kn^{(3-\epsilon)/5}$ ($k=5$) follow from $MD(T)\approx MT^k/k!\le cN$.

*Scope.* The theorem is uniform over $\Phi$ and $\mathcal Z$, so "for every gluing phase" is right. The Hand-back's "dimension $\ge c_knM^{-1/k}$" matches. The only non-trivial content is Thm 3.5 plus the pigeonhole on three layer-content terms, and both are sound.

## (5) Prop 5.2 and Thm 5.3 (multi-class Gershgorin)

### Prop 5.2. Verdict: Correct

- **Coset support.** For $\psi_W$ a constant times a stabilizer phase on the $w$-flat $W$, $D_h\psi_W$ is a constant times a $\pm1$ character, and it is constant exactly for $h\in R_W$. Lemma 1.2 with $\Phi=1$ then gives one coset of $R_W^\perp$.
- **Modulus.** For the Gauss sum $G(\zeta)=\sum_{x\in W}\psi_W(x)\chi_\zeta(x)$:
$$\lvert G(\zeta)\rvert^2=\sum_h\chi_\zeta(h)\sum_{x}\overline{D_h\psi_W(x)}=2^w\sum_{h\in R_W}\bar c_h\chi_\zeta(h)\in\{0,\ 2^{w+r_W}\}.$$
  Here $c_h$ is a $\pm1$ character of $R_W$, since $c_h^2=D_{2h}=1$. So $\lvert G\rvert=2^{(w+r_W)/2}=2^{w-\mathrm{rk}/2}$ on its support.
  - This includes the $\Z_4$ diagonal, e.g. $i^{x_1}$ on a $1$-flat: $\lvert1+i\rvert=2^{1/2}$ with $\mathrm{rk}=1$, $r=0$.
- **Counting and Schur.**
  - For fixed $\xi\in S_1$, the $\zeta\in\xi_t+R^{(2)\perp}_t$ with $\xi+\zeta$ in a fixed coset of $R_W^\perp$ lie in the intersection of two cosets, of size $\le2^{n-\dim(R^{(2)}_t+R_W)}$.
  - So the row sums are $\le2^n\alpha_{12}$ and the column sums $\le2^n\alpha_{21}$.
  - Schur and $\lVert g_i\rVert=2^{n/2}\lVert a^{(i)}\rVert$ give the claim.
  - The calibration (post-R5 pair: $\alpha=2^{-\sigma/2}$) and the formula for blocks $R_t\supseteq\vec W$ are right.

**Hypothesis to watch (not an error).** The proposition needs $U_1\cap U_2$ to be *partitioned into flats* on which $\bar\Phi_1\Phi_2$ is one stabilizer phase. With first-piece $\Phi_i$ the natural cells are atoms (differences of flats), not flats. Each atom must first be cut into flats; a codimension-$c$ hole costs $2^c-1$ cosets. Small cells are cheap, since their term is $\le2^{w-\dim R_t}$, but their *number* enters $\alpha$ linearly.

### Thm 5.3. Verdict: Correct

- $\lVert\sum_iv_i\rVert^2\ge\sum\lVert v_i\rVert^2-\sum_{i\ne i'}B_{ii'}\lVert v_i\rVert\lVert v_{i'}\rVert\ge(1-\lVert B\rVert)\sum\lVert v_i\rVert^2$.
- The $0$-row uses Lemma 3.2 and the other rows use Prop 5.2.
- Then $\sum_i\lVert v_i\rVert\sqrt{\mathrm{cost}_i}\le(\sum\lVert v_i\rVert^2)^{1/2}(\sum\mathrm{cost}_i)^{1/2}\le\sqrt2\lVert y\rVert(\sum\mathrm{cost}_i)^{1/2}$.
- Each class needs Thm 1.4 without an exceptional set, as stated.

*Kerdock / Kerdock-dual check.*
- $p$ pairwise post-R5 pieces on one $\sigma$-flat give $\lVert B\rVert\le(p-1)2^{-\sigma/2}$. The theorem applies iff $p\lesssim2^{\sigma/2}$, and then $\mathrm{cap}\le2pD(\sigma)2^{-\sigma}$.
- Kerdock clusters of size $2^{\sigma-1}$, which do amplify quadratically on flats, violate the hypothesis, as they must.
- At the round-21 amplification scale $N\approx2^{d/2}$ the theorem is exactly at its boundary. So there is no contradiction with $N^22^{-d}$ capture on flats.
- The claim "no big-cluster branch for $\sigma\ge T=n^{\Omega(1)}$, $p\le M$" is correct.

## (6) Obs 5.4 and Lemma 5.5

### Obs 5.4. Verdict: Correct as arithmetic; the threshold $\lambda$ needs one fix (O1) before the "colouring problem" reading

The dichotomy is correct: if $r_W<r_\ast$ then $\mathrm{rk}=w-r_W>w-r_\ast>2\lambda$.

**(O1)** A single near-orthogonal overlap contributes $2^{-\mathrm{rk}/2}\cdot2^{w-\dim(R_t+R_W)}$ to $\alpha$ *for every block $t$ of the other class*, not just the block of the piece containing $W$. So $\lVert B\rVert\le\tfrac12$ needs
$$\sum_{W}\sum_t2^{-\mathrm{rk}(W)/2}\,2^{w-\dim(R_t+R_W)}\ \le\ \tfrac12$$
(row-wise). With $\#W\le M^2$ and $B_{\rm tot}$ blocks, the safe threshold is $\lambda=\log_2(8M^2B_{\rm tot})$, not $\log_2(8M^2)$. It is still $O(\log M)$, so nothing qualitative changes.

The caveat about $M^2$ small overlaps (R3) is correct and important: $M^2\,\mathrm{polylog}\gg N$ at $k=3$, $M=n^{2+\epsilon}$.

### Lemma 5.5. Verdict: Gap as stated (the hypothesis $X\ne\emptyset$ fails in exactly the intended application); Correct after fix (L1), which strengthens it

*What is right.*
- The linear map $h\mapsto D_h\psi/D_h\psi(\cdot)$ is well defined.
- $\beta_\psi(h,h')=D_hD_{h'}\psi$ is a constant, symmetric, $\F_2$-valued form on $\vec W$. Symmetry is visible from $\psi(x+h+h')\bar\psi(x+h)\bar\psi(x+h')\psi(x)$.
- The $\Z_4$ diagonal gives a non-alternating form, e.g. $\beta(h,h)=\sum_{a_i\text{ odd}}h_i$ for $i^{\sum a_ix_i}$. This is harmless.
  - $R(\psi)=\ker\beta_\psi$, and this agrees with Def 1.1.
  - $\beta_{\psi\psi'}=\beta_\psi+\beta_{\psi'}$ gives subadditivity.
  - "Compression to codimension $q$ drops rank by $\le2q$" holds for *any* matrix (delete $q$ rows and $q$ columns). So the $\Z_4$ diagonal causes no trouble.

**(L1) The gap.** The lemma requires the pointwise intersection $X=\bigcap_iA_{j_i}\ne\emptyset$. But Prop 2.3 shows that holonomy lives on cycles *without* common points. So the drifting cycles of interest typically have $X=\emptyset$, and then the lemma says nothing.

*Test: the quadrant 4-cycle of (2).* Take $\omega_1=\omega_2=\omega_3=1$ and $\omega_4=(-1)^{Q(y)}$ on $A_4=\{u_2=1\}$. Then $X=A_1\cap\dots\cap A_4=\emptyset$, and the lemma as stated is silent.

*Fix (Proved here).* Second differences of a stabilizer phase are constant on its whole flat. So $\beta_{\omega_j}$ is an intrinsic form on $\vec A_j$, and $\beta_{\psi_{jl}}=(\beta_{\omega_j}+\beta_{\omega_l})\vert_{\vec W_{jl}}$ whenever $W_{jl}\ne\emptyset$. Around the closed path every vertex appears twice. So on the *direction* intersection
$$\vec X:=\bigcap_i\vec A_{j_i}$$
we get $\beta_{\psi_{j_Lj_0}}\vert_{\vec X}=\sum_{i<L}\beta_{\psi_{j_ij_{i+1}}}\vert_{\vec X}$, with no nonemptiness hypothesis. The conclusion becomes $\mathrm{rk}(\psi_{j_Lj_0})\le L\rho+2q$ with $q=\mathrm{codim}_{\vec W'}\vec X$.

In the quadrant example, $\vec X=\{h_1=h_2=0\}=\vec W$ for all four overlaps, and the fixed lemma gives $\mathrm{rk}\,\psi_{41}\le\mathrm{rk}\,\psi_{34}=\mathrm{rk}\,Q$. That is tight: both edges at $A_4$ are forced-across, so the cycle is not frustrated.

**(L2) The Consequence overstates the length bound.** The inequality is really
$$L\cdot2\lambda+2q\ \ge\ w'-r_\ast ,$$
with $w'=\dim W'$ the dimension of the forced-across overlap. The text replaces $w'$ by $T$, which needs $w'\ge T$. If the frustrating overlap has dimension between $r_\ast+2\lambda$ and $\mathrm{polylog}(n)$, the bound only gives $L\gtrsim w'/\log n$, which may be $O(\mathrm{polylog})$.

So the correct statement is "frustration needs $L\ge(w'-r_\ast-2q)/(2\lambda)$". This is $n^{\Omega(1)}/\log n$ **when the forced-across overlap is itself a near-duplicate overlap** ($w'\ge m-O(\log M)$ with $m\ge T$), which is route 11's residual setting.

The bound $q\le L\cdot O(\log M)$ also needs the directional version and pieces of comparable dimension: $\mathrm{codim}(\vec A_0\cap\vec A_i)$ is bounded by the sum of the step codimensions via $\dim(\vec A_0+\vec A_i)\le\dim\vec A_1+c_{01}+c_{12}+\cdots$.

**Hand-built long drifting frustrated cycle (tightness test).** Use coordinates $y_1,\dots,y_{m+j}$, sliding windows $A_i=V_i=\mathrm{span}(e_{i+1},\dots,e_{i+m})$ for $0\le i\le j$ with $j=\lfloor m/3\rfloor$, and
$$\omega_i=(-1)^{G(y)+H_i(y)},\qquad G=\sum_sy_sy_{s+1},\qquad H_i=\sum_{s=1}^{i}y_{j+2s-1}y_{j+2s}.$$
The pairs used by $H_i$ lie in $\{j+1,\dots,m\}\subseteq V_{i'}$ for all $i'\le j$, so every $\omega_i$ is a stabilizer phase on $A_i$. Then:
- consecutive pieces overlap in codimension $1$, with relative rank $2$, so the edges are forced-inside;
- the chord $(0,j)$ has $W'=V_0\cap V_j$ of dimension $m-j\approx2m/3$, with relative phase $(-1)^{H_j}$ of rank $2j\approx2m/3$, i.e. essentially full rank, so it is forced-across;
- $\vec X=V_0\cap V_j=\vec W'$, so $q=0$, and $L=j$ meets the (fixed) bound $2j\le L\rho$ with equality.

So Lemma 5.5 is **sharp**, and polynomially long frustrated drifting cycles **exist** at length $\Theta(w'/\rho)$ once $m\ge T$. This example has $M=j+1$ pieces covering $\le MD(m)\ll N$ layer points, so coverage kills it as an adversary. But it shows that (R2) is not empty and Conj 5.6 is a real statement. No proved claim of 10 is contradicted.

## (7) Thm 6.1, Prop 6.3, Cor 6.4

### Thm 6.1. Verdict: Correct after (F1) and (N1)

*What is right.*
- $\psi_{ij}\mathbf 1_{E'}$ with $E'\subseteq W_{ij}$ is quasi-invariant under $K_{ij}\cap\vec E'$, which has dimension $\ge\dim E'-c$ (codimension can only drop on intersecting).
- Lemma 1.2 then gives one coset of $(K_{ij}\cap\vec E')^\perp$, and Lemma 1.3 gives cost $D(\dim E'-c)2^{-(\dim E'-c)}$.
- The loss-free claim for $E'=A_j$ is right when $A_j$ lies in no other piece. Then the label on $\mathrm{atom}(A_j)$ is $j$ itself and $\psi_{jj}=1$.

**(F1) again.** $\gamma'_E\le M$ fails for the same reason as in Thm 2.4. Different pairs $(i,j)$ above $E'$ give cosets of *different* subspaces $(K_{ij}\cap\vec E')^\perp$. The count is $\le1+\binom{\lvert I(E')\rvert}2$.

**(N1) "Cor 3.4 holds verbatim with $r_\ast\to r_\ast+c$" is overstated.** A near-agreeing web with the first-piece $\Phi$ has one block per charged lattice flat, so $T_j>1$, and (C4) applies. The statement is correct if:
- every charged lattice flat has dimension $\ge r_\ast'+c$; and
- $M$ is replaced by $B_{\rm tot}$ in $r_\ast$.

The (F2)/(F3) remarks about gauge and deep lattice flats carry over unchanged. 10 itself flags the lattice caveat and states it as Conj 6.2, which is fine.

### Prop 6.3. Verdict: Correct

*Checks.*
- The image of $R_t^\perp$ in $\F_2^n/\vec F^\perp\cong\vec F^\ast$ is $(R_t\cap\vec F)^{\perp_F}$, since $R_t^\perp+\vec F^\perp=(R_t\cap\vec F)^\perp$.
- The Gauss sum of $\psi_F\mathbf 1_F$ has constant modulus $2^{(f+r_F)/2}$ on one full coset of $R_F^{\perp_F}$, of size $2^{f-r_F}$, by Parseval. So the best-approximation fraction is exactly $\lvert S_F\cap\mathrm{supp}\rvert2^{r_F-f}$.
- The coset-intersection count gives $\kappa_F=\sum_t2^{r_F-\dim(X_t+R_F)}=\sum_t2^{-\mathrm{codim}_{X_t}(X_t\cap R_F)}$.

*Hypothesis note.* With the first-piece $\Phi$, "$\Phi=\omega_l$ on $F$" requires $F\subseteq\{x:j(x)=l\}$, not merely $F\subseteq A_l$. Otherwise $\bar\Phi\omega\vert_F$ is piecewise, and the hypothesis must be applied to each label region of $F$ separately.

### Cor 6.4. Verdict: Correct

The multiplicity chain $\mu\lVert\mathbf 1_{A'}(\cdot)\rVert^2\ge\sum_i\lVert\mathbf 1_{F_i}(\cdot)\rVert^2$ is right.

### The answer to Q 7.3 ("So no"). Verdict: Gap

$\kappa_F$ sums over **all** blocks of $Y$. The bullet list only controls the blocks of the web piece $A_l$ that contains $F$ ("$\dim X_t\ge f-c$"). Any other block with $X_t=R_t\cap\vec F\subseteq R_F$ contributes **exactly $1$**, which makes the bound vacuous. In particular $X_t=\{0\}$ does this: a block transverse to $F$ restricts to *all* $F$-characters.

Such blocks are generic in the intended setting:
- **Drifting webs.** Pieces a few hundred steps away along a drift have directions essentially transverse to $\vec F$. Continue the sliding windows of (6) to $i=m$: then $V_0$ and $V_m$ are complementary.
- **(R3)-type transverse pieces.** A web piece meeting $F$ in a single point has a block transverse to $F$.

*Fix (localisation).* $\mathbf 1_Fw$ depends only on the pieces whose supports meet $F$. So $Y$ may be replaced by $Y_F$, generated by the blocks of those pieces only; this step is Proved and trivial. The "no" answer then holds under the explicit alignment condition
$$\sum_{t\in\mathrm{blocks}(Y_F)}2^{r_F-\dim((R_t\cap\vec F)+R_F)}\ \le\ \kappa<1 .$$
This holds when every piece meeting $F$ is a near-duplicate of $A_l$ near $F$: blocks with $\dim(R_t\cap\vec F)\ge f-O(\log M)$, few charged lattice flats.

Pieces meeting $F$ transversally in small subflats are not handled by Prop 6.3. They have to be put into an exceptional subset $Z\subseteq F$ in the style of Thm 3.5, and that step is **not** done in 10. Caveat (i) of 10 names only "low-dimensional blocks". It should read: "any block, of any dimension, whose trace on $\vec F$ is small".

So the correct claim is: *a near-agreeing web that is aligned with $F$ cannot approximate a piece that is non-agreeing on $F$.* The unconditional "webs cannot imitate a non-agreeing piece" is not proved.

## Hand-back

**Verdicts.**

| item | verdict |
|---|---|
| Cor 1.5 (phase-free webs) and threshold | **Correct.** The exact sufficient threshold is $2^{D_0}\ge MND(D_0)/\rho_k$, i.e. $D_0\ge k\log_2n+\log_2M+k\log_2D_0+O_k(1)$. Remark 1 (nested chain, single coset) needs "all $\eta_j$ equal mod $\vec A_1^\perp$" or a factor $t$. |
| Prop 2.3 | **Correct.** The coboundary convention should read $c_{jl}=\bar\lambda_j\lambda_l$. |
| Prop 2.5 | Labelled Proved, but it is a **Sketch**; relabel. |
| Thm 2.4 | **Correct after fixes.** (F1) $\gamma_E\le M$ is **wrong**: explicit Sidon-pair counterexample with $\gamma_V=\binom M2$; correct is $\gamma_E\le1+\binom{\lvert I(E)\rvert}2$. (F2) Gauge-fix the $\omega_j$ along a spanning tree and sum only over lattice flats with nonzero Möbius weight below a jump atom. (F3) Even then the lattice sum can be $\ge\binom Pw$ when $P$ pieces cross a cut overlap, so "one cut = one extra flat" needs that no other piece meets the cut. |
| Lemma 3.2 | **Correct.** |
| Thm 3.3 | **Correct.** The three types combine exactly additively in $\sqrt{\mathrm{cap}}$; the only losses are $\sqrt{M_L/\eta}$, the angle, and a factor $3$. |
| Thm 3.5 | **Correct**, with the loss $1-\theta^2$. The re-gluing consequence is correct. |
| Cor 3.4 | **Correct after cosmetic fixes.** (C1) $(1+\sqrt{2M})^2\le6M$. (C2) The constant should be $D(T)+3\rho_k$. (C4) Multi-block members of the scope list (pairs, holonomy webs) need all blocks $\ge r_\ast$ with $M\to B_{\rm tot}$. Holonomy webs with deep charged lattice flats are **not** in the class. |
| Thm 5.1 | **Correct after (A1).** Define wildness modulo $U^\ast$ (low pieces plus $\mathcal Z$) to remove the circularity. |
| Prop 5.2 | **Correct.** The Gauss modulus $2^{(w+r_W)/2}$ (including the $\Z_4$ diagonal) and the coset support are both verified. It needs $U_1\cap U_2$ cut into flats; count the cells. |
| Thm 5.3 | **Correct.** The Kerdock check is consistent: applicable iff $p\lesssim2^{\sigma/2}$. |
| Obs 5.4 | **Correct as arithmetic.** (O1) $\lambda$ should be $\log_2(8M^2B_{\rm tot})$ for the aggregate $\lVert B\rVert\le\tfrac12$. |
| Lemma 5.5 | **Gap, fixed here.** The hypothesis $\bigcap A_{j_i}\ne\emptyset$ fails for the holonomy cycles of interest (quadrant 4-cycle). The directional version with $\vec X=\bigcap\vec A_{j_i}$ is Proved and strictly stronger. (L2) The length consequence holds only when the forced-across overlap has dimension $w'\ge T$: $L\ge(w'-r_\ast-2q)/(2\lambda)$. |
| Thm 6.1 | **Correct after** (F1) for $\gamma'$ and (N1): "Cor 3.4 verbatim" needs block counts and dimensions. |
| Prop 6.3, Cor 6.4 | **Correct.** |
| Q 7.3 answer "no" | **Gap.** Blocks transverse to $F$ contribute $1$ each to $\kappa_F$. Fix: localise to pieces meeting $F$ and assume alignment. Transverse small intersections still need a Thm 3.5-style exceptional set on $F$, which is not done. |

**Adversary tests.**
- Path basis, plane chain, rigid 3-dim, $\delta_0$ gadget: these go to $H_{\rm lo}$ and are priced by coverage.
- Nested chain: $\theta^2=2^{1-g}$ is confirmed.
- 32/31: Thm 3.3 reproduces the sharp $\tfrac{32}{31}MF$.
- 16/15: consistent ($120/N$ vs $60/N$).
- Kerdock/Kerdock duals: at the boundary of Thm 5.3, as they must be.
- Quadrant 4-cycle: exhibits $H^1\ne0$ and the Lemma 5.5 gap.
- **New hand-built drifting frustrated cycle:** sliding windows with $\omega_i=(-1)^{G+H_i}$. It shows Lemma 5.5 is sharp and that (R2) is inhabited at length $\Theta(m)$, though not as a capture adversary (coverage kills it).
- No Wrong verdict on any inequality that 10 actually uses for an exponent.

**Net for the round.** The class theorems (Thm 1.4, Thm 3.3/3.5, Cor 3.4 for $T_j=1$ glued webs, Thm 5.1, Thm 5.3) stand. The overclaims are all about how far holonomy and near-agreement extend: deep lattice flats and transverse blocks. They belong in residual (R3), and 10's Hand-back items 3, 9 and 10 should carry those caveats explicitly.

**Suggested next steps.**
1. Restate Lemma 5.5 directionally; it removes the need for common points.
2. A Thm 3.5-style exceptional-set version of Prop 6.3 (localised $Y_F$, transverse traces in $Z\subseteq F$) is the missing step for Q 7.3.
