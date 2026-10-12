# Route 16: multiplicity of cheap layer decompositions

Status (2026-10-10): DONE. Cards S1920-S1928 in `cards-16/` (Section 6); hand-back at the end. Laptop only, no box use.

## 0. Definitions

A decomposition $D$: $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$, $s_l=\tau_l\mathbf 1_{A_l}$ unit-entry stabilizer states, $b_l\in\mathbb Q(i)$, $v=v_\varpi$, $\varpi=1+i$. Deep pieces: $W=\{l:v(b_l)<0\}$. For $x\in\mathbb F_2^n$: $m(x)=\#\{l:x\in A_l\}$, $m_W(x)=\#\{l\in W:x\in A_l\}$. Multiplicities $\mu=\max_xm(x)$, $\mu_L=\max_{x\in\Lambda_k}m(x)$, $\mu_W=\max_xm_W(x)$, $\mu_{WL}=\max_{x\in\Lambda_k}m_W(x)$; exceptional sets $H_\mu=\{x:m_W(x)>\mu\}$. Presented depth $e(D)=\max(0,-\min_lv(b_l))$. Constants: $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $D_k(T)=\sum_{j\le k}\binom Tj$ (S0041).

## 1. The reduction, with exact constants

**Lemma 1.1 (deep multiplicity 2 forces presented depth $\le2$). Proved.** Let $t$ be integral, $t=\sum_lb_ls_l$, with the deep pieces $\{s_l\}_{l\in W}$ linearly independent and $\mu_W\le2$. Then $v(b_l)\ge-2$ for all $l$.
*Proof.* $t_W:=t-\sum_{l\notin W}b_ls_l$ is integral. A point in exactly one deep piece has $v(t_W(x))=v(b_l)<0$; a point in two deep pieces with $v(b_l)<v(b_{l'})$ has $v(t_W(x))=v(b_l)<0$. So every point of $\bigcup_WA_l$ lies in exactly two deep pieces, of equal valuation, and valuation is constant, $-e_C$, on each connected component $C$ of the cover graph (pieces adjacent when they meet); the points of $\bigcup_CA_l$ lie only in pieces of $C$. Suppose $e_C\ge3$, put $u_l=\varpi^{e_C}b_l$ (units). For $x\in A_l\cap A_{l'}$: $u_l\tau_l(x)+u_{l'}\tau_{l'}(x)\equiv0\pmod{\varpi^3}$. Fix a root $r$ and a spanning tree of $C$; along tree edges define $\omega_l\in\mu_4$ by $\omega_r=1$, $\omega_{l'}=-\omega_l\tau_l(x)/\tau_{l'}(x)$ (any $x\in A_l\cap A_{l'}$); induction gives $u_l\equiv u_r\omega_l\pmod{\varpi^3}$. Then for every edge and every $x\in A_l\cap A_{l'}$, $\omega_l\tau_l(x)+\omega_{l'}\tau_{l'}(x)\equiv0\pmod{\varpi^3}$; a sum of two fourth roots of unity is $0$ or has valuation $1$ or $2$, so it is $0$. Hence $\sigma_l=\omega_ls_l$ satisfy $\sigma_l=-\sigma_{l'}$ on $A_l\cap A_{l'}$, and since each point of $\bigcup_CA_l$ lies in exactly two pieces of $C$, $\sum_{l\in C}\sigma_l=0$: a linear dependence. $\square$
This re-proves S0442(5) (status proved, unrefereed) in the form needed, with the independence hypothesis visible; only the deep pieces need be independent, and nothing about the shallow pieces is used. Check (Computed, Section 2): among the 19 370 optimal decompositions in route 08's complete lists of unions of layers at $n=5,6,7$ (2732, 7795, 8843) and its 285 witnesses, none has $\mu_W\le2$ and $e\ge3$; the 24 per level with $e\in\{3,4\}$ all have $\mu_W=3$.

**Theorem 1.2 (multiplicity $\le2$ gives near-dimension size). Proved.** If $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_ls_l$ with linearly independent $s_l$ and $\mu_W\le2$, then
$$M\ \ge\ \frac N{D_k(a_N-1+\lceil5k/2\rceil)}\ \ge\ \Big(\frac{n-k+1}{k(\log_2n+\frac72)}\Big)^k .$$
*Proof.* $V=\mathrm{span}(s_l)$ has $\dim V=M$; by 1.1, $\varpi^2\mathbf 1_{\Lambda_k}\in L_S(V)$, so $e^{\min}(V,\mathbf 1_{\Lambda_k})\le2$; S0620 with $e=2$; the clean form is S1620's arithmetic at $e=2$. $\square$
So the second hop for $\mu_W\le2$ is S0620 (depth), and the bound is the S0727 strength (S1621). For $\mu_W=3$ there is no depth bound (S0442 Description, S0666, sign chains S0562; and the computed $e=4$, $\mu_W=3$ decompositions of Section 2), so S0620 cannot be the hop.

**Theorem 1.3 (exceptional-set form of S1723(b)). Proved.** For every decomposition of $\mathbf 1_{\Lambda_k}$ with $M$ pieces (no independence needed) and every integer $\mu\ge0$:
$$\Big(\frac{n-k+1}{k(\log_2n+2)}\Big)^k\ \le\ \frac N{D_k(a_N+k)}\ \le\ \rho_2(\mathbf 1_{\Lambda_k})\ \le\ \chi_R(\mathbf 1_{\Lambda_k})\ \le\ M+|H_\mu|+(4\lfloor n/2\rfloor+5)^\mu\sum_{j=1}^{\mu}\binom Mj .$$
*Proof.* First two inequalities: S0060 and $D_k(T)\le(T+k)^k/k!$, $N\ge(n-k+1)^k/k!$, $a_N\le k\log_2n$ (as in S1620). Third: S0821(ii). Last: the shallow pieces are an $R$-combination of $\le M$ states, so $t_W$ is integral and lies in $\mathrm{span}W$, hence is constant on the atoms $a(T,\zeta)$ of $W$ (S1722) with values in $R$. Atoms with $|T|>\mu$ lie in $H_\mu$. For an atom with $|T|\le\mu$ and $x\notin H_\mu$, inclusion-exclusion over $T\subseteq T'\subseteq T(x)$ involves only $|T'|\le\mu$, so the truncated sum $f_{T,\zeta}=\sum_{T\subseteq T',\,|T'|\le\mu}(-1)^{|T'\setminus T|}\mathbf 1_{A_{T'}\cap\{\tau_l=\zeta_l,\,l\in T\}}$ equals $\mathbf 1_{a(T,\zeta)}$ off $H_\mu$. So $t_W-\sum_{|T|\le\mu}t_W(a)f_{T,\zeta}$ is integral and supported on $H_\mu$: at most $|H_\mu|$ point states. Each $f_{T,\zeta}$ uses the sets with $|T'|\le\mu$, $A_{T'}\ne\emptyset$, and S1722's count bounds their states by $(4\lfloor n/2\rfloor+5)^\mu\sum_{j\le\mu}\binom Mj$. $\square$
$\mu=0$: $\chi_R\le M+|H_0|$. With $H_\mu=\emptyset$ it is S1723(b), hence S1724 with $\mu$ read on the deep web only. **Answer to the brief's check:** S1723(b) does restrict $\mu$ to the deep web (integrality of $t$ is all it uses); the right second hop is the shadow bound S0821(ii) + S0060 (as S1724's referee noted), not S0831 (which needs S0828 for every span) and not S0620 (which needs a depth bound, available only at $\mu_W\le2$).

**Corollary 1.4. Proved.** Let $k\ge3$ ($\mu=0$ would need $M\ge\frac12(\frac{n-k+1}{k(\log_2n+2)})^k$; for $\mu\ge1$ the right side of 1.3 is $\le M+|H_\mu|+((2n+5)(M+1))^\mu$). If $M\le n^{2+\epsilon}$ and $|H_\mu|\le\frac12(\frac{n-k+1}{k(\log_2n+2)})^k$, then $\mu\ge\frac{k}{3+\epsilon}-o(1)$. So a cheap decomposition has at least $c_k(n/\log n)^k$ points of deep multiplicity $>\frac k{3+\epsilon}-1$, not just one; and, by 1.2, every cheap decomposition with independent pieces has $\mu_W\ge3$ ($k\ge3$, large $n$; at $k=2$ whenever $M<N/D_2(a_N+4)=\Theta(n^2/\log^2n)$).

**Proposition 1.5 (multiplicity one). Proved.** A flat inside $\Lambda_k$ has dimension $\le k$; hence $\mu=1$ forces $M\ge N/2^k$, with equality iff $\Lambda_k$ is tiled by $k$-flats ($k=2$: the $2$-flats in $\Lambda_2$ are the 4-cycles of $K_n$, so equality means a $C_4$-decomposition of $K_n$, which classically exists for $n\equiv1\bmod8$; not re-checked here).
*Proof.* $\mu=1$: pieces are disjoint and $t=b_l\tau_l$ on $A_l$, so $A_l\subseteq\Lambda_k$. If $x_0+U\subseteq\Lambda_k$ and $0\ne u\in U$, then $|x_0+u|=|x_0|$ gives $|u\cap\mathrm{supp}\,x_0|=|u|/2\ge1$, so restriction to the $k$ coordinates of $\mathrm{supp}\,x_0$ is injective on $U$. The $k$-flats in $\Lambda_2$ are $\{x_a+x_b=1,x_c+x_d=1\}$, i.e. 4-cycles of $K_n$. $\square$

## 2. Computed: multiplicities of the known layer decompositions

Script `scripts/r30_16_mu.py` (laptop; `wit` mode reads the private witnesses through `r29_06_layer.py`, re-validates each identity exactly, prints only numbers; `pkl` mode reads route 08's level pickles). Commands (each under 30 s): `uv run --with numpy python scripts/r30_16_mu.py wit`; `... wit D92 D102 D82 D72` (deep-count histograms); `... pkl attacks/round30-structure/logs/r30_08_base4.pkl 4 layers`, the same with `r30_08_M_5.pkl 5`, `r30_08_M_6.pkl 6`, `r30_08_M_7.pkl 7`; `all` in place of `layers` (every union of layers); `S=0,1,3,4,5` for one target.

**Table 2.1 (Computed).** Witnesses of S0726 / S0765 / S1646 ("opt" = rank-attaining).

| cell | $M$ | status | $e$ | $\mu$ | $\mu_L$ | $\mu_W$ | $\mu_{WL}$ | $\#\{m_W>2\}$ | deep pieces (dims) |
|---|---|---|---|---|---|---|---|---|---|
| $(4,2)$ | 2 | opt | 0 | 2 | 1 | 0 | 0 | 0 | none |
| $(5,2)$, $(6,3)$ | 2 | opt, unique | 2 | 2 | 2 | 2 | 2 | 0 | sieve pair on $E$ resp. $O$ |
| $(6,2)$, $(7,3)$, $(8,4)$ | 3 | opt, unique | 2 | 3 | 2 | 2 | 2 | 0 | sieve pair, $d=n-1$ |
| $(7,2)$, $(8,2)$, $(8,3)$ | 6 | $\chi\in\{5,6\}$ | 2 | 3 | 2 | 2 | 2 | 0 | one sieve pair |
| $(8,2)$, 7 terms | 7 | witness | 2 | 3 | 2 | 2 | 2 | 0 | one sieve pair |
| $(9,2)$ | 8 | witness | 2 | 5 | 5 | **4** | **4** | 2 (weights 0, 2) | two pairs, dims $5,5$ and $4,4$ |
| $(10,2)$ | 9 | witness | 2 | 4 | 4 | **4** | **4** | 10 (weights $0,2^2,6^5,8^2$) | $J_1$ pair + $J_2$ 2-cover |
| $W_4$, $W_5$ sym | 2, 3 | opt | 2 | 2, 3 | 2 | 2 | 2 | 0 | sieve pair |
| $W_5$ pairs, $W_6$, $W_7$, $W_8$ | 3,3,4,4 | opt | 0 | 1 | 1 | 0 | 0 | 0 | none (tilings) |

Deep counts $4,2,0$ occur on $2,44,466$ points at $(9,2)$ and on $10,172,842$ points at $(10,2)$. Every deep count is even: all deep coefficients have $v=-2$, so S0144 applies at every point. The two witnesses beyond $n=8$ have the shape of the packings of Section 3: two deep mechanisms on different coordinate blocks ($5+5$ at $(10,2)$, S1646(4)) overlapping in a few points.

**Table 2.2 (Computed).** Complete optimal lists of single layers (route 08 pickles; S0371): histogram of $(e,\mu,\mu_W)$.

| target | $\chi$ | #decs | $(e,\mu,\mu_W)$ histogram |
|---|---|---|---|
| $D^4_2$ | 2 | 6 | $(0,1,0)^3,(0,2,0)^2,(2,2,2)^1$ |
| $W_4$ | 2 | 15 | $(0,1,0)^3,(0,2,0)^8,(2,2,2)^4$ |
| $W_5$ | 3 | 197 | $(0,1,0)^{15},(0,2,0)^{100},(2,2,2)^{30},(2,3,2)^{52}$ |
| $W_6$ | 3 | 827 | $(0,1,0)^{15},(0,2,0)^{400},(2,2,2)^{60},(2,3,2)^{352}$ |
| $D^5_2$, $D^6_3$ | 2 | 1 | $(2,2,2)$ |
| $D^6_2$, $D^7_3$ | 3 | 1 | $(2,3,2)$ |

Route 08's witnesses for the open $n=7$ layers: $D^7_2$ $(2,3,2)$, $W_7$ $(0,1,0)$. **On every complete list of a single layer, every optimal decomposition has $\mu_W\in\{0,2\}$, $\mu_L\le2$, $\mu\le3$**; $\mu_W=0$ exactly for the depth-0 ones.

**Table 2.3 (Computed).** All unions of layers, complete lists, decompositions by $(e,\mu_W,\mu)$:

| $n$ | $(0,0,\le3)$ | $(2,2,2)$ | $(2,2,3)$ | $(3,3,3)$ | $(4,3,3)$ |
|---|---|---|---|---|---|
| 5 | 1410 | 347 | 951 | 16 | 8 |
| 6 | 3205 | 229 | 4337 | 16 | 8 |
| 7 | 3375 | 32 | 5412 | 16 | 8 |

The 24 decompositions per level with $\mu_W=3$ are 6 decompositions of each of four targets (at $n=6$: $\{0,1,3,4,5\}$, $\{1,2,3,5,6\}$, $\{0,1,2,4,5,6\}$, $\{0,2,3,4,6\}$), with $m_W=3$ on 32 points and presented depth $3$ or $4$. For $\{0,1,3,4,5\}$ (route 08's single 7-ray rank-attaining span, 15 bases) the bases split as $(e,\mu,\mu_W)$: $(2,2,2)^5,(2,3,2)^4,(3,3,3)^4,(4,3,3)^2$, with $e^{\min}(V,t)=2$: **$\mu_W$ is basis-dependent inside one rank-attaining span**, and the minimum over bases is $2$. For every complete target, the depth-minimising decompositions have $\mu_W=e^{\min}\in\{0,2\}$ (`target` rows of the `all` runs). Witnesses of open cells: $\mu_W\le2$, $\mu\le6$.

## 3. General $n$: the known polynomial decompositions

Every known decomposition of $\mathbf 1_{\Lambda_k}$ at general $n$ has $M=\Theta_k(N)$ (S0064, S0301, S0309); none is cheap. Their multiplicities:

**(a) Tilings (Proved).** Pascal fibres $\{x_{n-1}=\dots=x_{n-j}=1,x_{n-1-j}=0\}$ with the $W$ pair tilings at the bottom tile $\Lambda_k$ by points and $1$-flats: $\mu=1$, $e=0$, $M\approx N/2$; $k$-flat tilings give $M=N/2^k$, the minimum at $\mu=1$ (Prop 1.5).

**Proposition 3.1 (packings of cells). Proved.** Let $D$ decompose $\mathbf 1_{\Lambda_k}$ on $s$ qubits, let $V_1,\dots,V_b\subseteq[n]$ be $s$-sets with every $k$-set in at most one $V_i$, place a copy $D_i$ of $D$ on the qubits $V_i$ (tensored with $|0\rangle$ on $[n]\setminus V_i$), and add a point state for each $k$-set in no block. This is a decomposition of $\mathbf 1_{\Lambda_k}$ with $M=bM_D+N-b\binom sk$ pieces and
(1) $m(x)\le\mu(D)$ and $m_W(x)\le\mu_W(D)$ whenever $|x|\ge k$; (2) $m_W(x)=\sum_{i:\,\mathrm{supp}\,x\subseteq V_i}m_{W,D}(x|_{V_i})$ if $|x|<k$; in particular $m_W(0)=b\,m_{W,D}(0)$; (3) $H_{\mu_W(D)}\subseteq\{|x|<k\}$, which has $\sum_{j<k}\binom nj=O_k(n^{k-1})$ points.
*Proof.* The pieces of $D_i$ lie in the subcube $\{x_j=0,\,j\notin V_i\}$, so $x$ meets $D_i$ only if $\mathrm{supp}\,x\subseteq V_i$; for $|x|\ge k$ at most one block contains $\mathrm{supp}\,x$, and a point state sits only on a $k$-set in no block. Coefficients are those of $D$, so deep pieces of $D_i$ are deep. $\square$
*Example.* $D=D^5_2$ (unique: $\frac12(\mathbf 1_E-(-1)^{e_2}\mathbf 1_E)$, both pieces through $0$), blocks the 21 lines of $PG(2,4)$: $n=21$, $M=42=N/5$, $m_W(0)=42=M$, $m_W\le2$ elsewhere. By Wilson's theorem $2$-$(n,5,1)$ designs exist for all large $n\equiv1,5\bmod20$, so $M=N/5$, the best known ratio at $k=2$ (rank/edges: $D^5_2$, $D^6_2$, $D^{10}_2$ all $1/5$), is attained at every such $n$ with **$\mu_W=M$ at the origin and $\mu_W=2$ at every other point**. With $D^7_3$ or $D^8_4$ cells (sieve pair on $O$ resp. $E$) the same holds at $k=3,4$, the exceptional points being the points of weight $1$ resp. $\le2$ inside two blocks. So *the max-form multiplicity of the best known large-$n$ decompositions is unbounded, but only on $O_k(n^{k-1})=o((n/\log n)^k)$ points*, which is exactly what Theorem 1.3 tolerates.

**(b) Pascal recursion (Proved).** Fibres are disjoint, so $\mu,\mu_W$ of the glued decomposition are the maxima over the fibres. **S1142 at bounded multiplicity (Sketch):** S1142 glues a two-strand chain gadget (S0662, a sign chain, multiplicity $\le3$ by S0562's definition) into a region $R$ disjoint from the fibre pieces, so its deep layer spans of depth up to about $2n$ have $\mu_W\le\max(3,\mu_W$ of the fibre decompositions$)$. *Depth is nearly free, multiplicity is not spent by it*; the multiplicity hypotheses of Section 5 are not attacked by S1142-type gluing. (Not re-checked numerically; the gadget's multiplicity is read off S0562.)

**(c) Full-support decompositions (Proved).** The mod-4 Fourier identity $\mathbf 1_{|x|\equiv a\,(4)}=\frac14\sum_{j<4}i^{-ja}i^{j|x|}$ has $M=\mu=\mu_W=4$ on all of $\mathbb F_2^n$ (real form: the sieve pair, $\mu_W=2$); it is not a layer decomposition, and recovering $\Lambda_k$ from it costs $\sum_{j\equiv k\,(4),\,j\ne k}\chi(D^n_j)$ more pieces. The character expansion of $\mathbf 1_{\Lambda_k}$ (Krawtchouk coefficients) has full-support pieces, $\mu=M$, $M$ exponential. Tensor recursions (QPG, S0006/S0014) multiply: $\mu(D\otimes D')=\mu(D)\mu(D')$, $M(D\otimes D')=M(D)M(D')$; a layer decomposition obtained from a $T$-state decomposition by the transfer S0302 restricts pieces (multiplicity cannot grow) but has $M=\chi(T^{\otimes(4n-4)})$, exponential. **No known polynomial-size layer decomposition is of tower type ($\mu$ comparable to $M$ on many points).**

**Summary (Computed + Proved).** Every known decomposition of a layer, at every $n$, has deep multiplicity $\le4$ outside a set of $O_k(n^{k-1})$ low-weight points: $\mu_W\le2$ for all complete lists ($n\le8$) and for packings/Pascal recursions of them, $\mu_W=4$ at $2$ resp. $10$ points of the $(9,2)$, $(10,2)$ witnesses, $\mu_W\le3$ in the S1142 gadgets (that item Sketch).

## 4. Theory: lower bounds on multiplicity, and what is out of reach

**4.1 What is proved (Section 1).** For a cheap decomposition ($M\le n^{2+\epsilon}$, $k\ge3$, $n$ large): (i) if its deep pieces are independent (always, if rank-attaining), some point has $m_W\ge3$ (Thm 1.2); (ii) at least $c_k(n/\log n)^k$ points have $m_W>\frac k{3+\epsilon}-1-o(1)$ (Cor 1.4); (iii) $\mu=1$ is impossible below $N/2^k$ (Prop 1.5). The off-layer remark of 4.3 shows (ii) cannot be moved onto layer points by this counting.

**Remark 4.2 (local form of Lemma 1.1). Proved.** The proof of 1.1 is local: in a decomposition of an integral $t$ with independent deep pieces, let $C$ be a set of deep pieces closed in the sense that every point of $\bigcup_CA_l$ lies in exactly two deep pieces, both in $C$; then $v(b_l)\ge-2$ on $C$. So every piece of valuation $\le-3$ lies in a component of the deep cover graph that contains a point with $m_W\ge3$: **deep valuations $\le-3$ are carried by multiplicity-$\ge3$ points**, as in sign chains (S0562) and the $e\in\{3,4\}$ bases of Table 2.3.

**4.3 Why "a bounded number of flats through a point gives a bounded-dimension local web" fails, and what replaces it.** The flats through a point need not be small (the sieve pair on $E$ has $m_W=2$ with $\dim=n-1$); what is bounded is the number of intersection patterns ($\le\sum_{j\le\mu}\binom Mj$) and the number of quadric level sets per pattern ($\le4^\mu$), which is exactly S1722's count. The two losses of that count are (a) the ladder factor $(\lfloor n/2\rfloor+1)^{|T|}$ for quadric level sets on a flat, and (b) the $\binom M{\le\mu}$ intersection patterns. (a) is intrinsic to phases: mod $\varpi^3$ a real phase $(-1)^q$ carries $q$ (S0821 Description), and at depth $\ge3$ the atoms really are quadric level sets. (b) is intrinsic to unrestricted families. So Theorem 1.3 is the end of the atom method: it cannot force $\mu$ beyond $k/3$.
*Off-layer remark (Proved).* High-multiplicity points need not be layer points as far as counting goes: $f=\mathbf 1_{\Lambda_k}+h$ with $h$ supported off $\Lambda_k$ can have $\rho_2(f)\le n$, e.g. $f\equiv\mathbf 1_{|x|\equiv k\,(4)}=\mathbf 1_{\{e_1=k\}}\cdot\mathbf 1_{\{e_2=\binom k2\}}$ (mod 2), a quadric level set on a hyperplane, $\rho_2\le\lfloor n/2\rfloor+1$ by the ladder (S0822). So any statement forcing $m_W$ to be large *on the layer* needs more than the shadow; $\mu_{WL}$ is not controlled.

**4.4 Must $\mu_W$ grow with $n$? (Question.)** At fixed $k$, Theorem 1.3 allows cheap decompositions with $\mu_W=\lceil k/3\rceil+1$. Forcing $\mu_W\to\infty$ needs an atom-cost bound polynomial in $M$ of degree $o(\mu)$, i.e. route 15's multiplicity form S1726: relaxed exponent $\le C_0\log_2(2\mu)$ at dimension $(nM)^C$ with $C$ independent of $\mu$ would give, through S0740 as in S0831, $(nM)^C\ge c_k(n/\log n)^k\,/\,(C_0\log_2(2\mu)+\dots)^k$, which excludes cheap decompositions at $k>3C$ for *every* $\mu$ (Sketch: the S0740 constants are not redone here). So forcing $\mu_W\to\infty$ at fixed $k$ seems to need something of the strength of S1726 (which would make multiplicity irrelevant altogether); this route has no independent handle on it. The statement "every decomposition with $M\le n^{2+\epsilon}$ has $\mu_W\to\infty$" is implied (vacuously) by S0622 at that $k$; its converse direction is the reduction of Section 5.

**4.5 Is multiplicity nearly free? (Question.)** S1142 makes depth nearly free at bounded multiplicity (3(b)). The analogue for multiplicity would be spans $V\ni\mathbf 1_{\Lambda_k}$ of dimension $\chi(D^n_k)+O_k(n^{k-1})$ in which *every* stabilizer basis has $m_W>\mu$ on $\gg(n/\log n)^k$ points; a rigid tower gadget (S0125, S0375) placed in a region $R$ gives high multiplicity in one basis but only on $|R|$ points, far fewer than $(n/\log n)^k$, so it does not answer it. Table 2.3 shows $\mu_W$ is basis-dependent, so the right invariant is $\mu^{\min}_W(V)=\min_B\mu_W(B)$ (and its exceptional-set version); nothing is known about it beyond the computed cells.

## 4. Theory: lower bounds on multiplicity, and what is out of reach

## 5. Verdict: the bounded-multiplicity conjecture

**Not excluded.** Nothing in Sections 1-4 excludes bounded deep multiplicity for rank-attaining decompositions: the lower bounds bite only on *cheap* decompositions, so they are the content of the reduction below, not a refutation. **The max form is the wrong form**: the best known large-$n$ decompositions (packings, Prop 3.1) have $m_W(0)=M$; and Table 2.3 shows $\mu_W$ depends on the basis inside one span. The natural form is the exceptional-set form with a minimum over rank-attaining decompositions:

**Conjecture 5.1 (bounded deep multiplicity off a sparse set). Conjecture.** There are integers $\mu_0\ge1$ and $k>3\mu_0$ such that for all large $n$ some decomposition of $\mathbf 1_{\Lambda_k}$ with $\chi(D^n_k)$ pieces has $m_W(x)\le\mu_0$ for all $x$ outside a set of at most $\frac12\big(\frac{n-k+1}{k(\log_2n+2)}\big)^k$ points.
Evidence: every known layer decomposition at every $n$ satisfies the $\mu_0=4$ form with exceptional set $O_k(n^{k-1})$ (Section 3 summary), every complete optimal list has $\mu_W\le2$, and S1142-type gluing does not raise it. Against or neutral: the data are $k\le4$, $n\le10$, where nothing is cheap; the reduction needs $k\ge7$ ($\mu_0=2$) or $k\ge13$ ($\mu_0=4$), where there are no data; the conjecture holds trivially if the optimal decompositions at large $n$ are packings (but then the goal is already true at that $k$).
*Comparison with S0727.* The depth hypothesis S0727 is incomparable: depth $\le2$ allows any multiplicity (packings have depth $2$, $\mu_W=M$), and multiplicity $3$ allows any depth (sign chains). Multiplicity is the more robust hypothesis in two ways: a $5$-term decomposition of $\mathbf 1_{\Lambda_2}$ on $7$ qubits (which by S1181 would have depth $\ge3$ and refute S0727 at a cell) would have $\mu_W\ge3$ by Lemma 1.1 but nothing more; and depth is nearly free (S1142) while the S1142 gadgets keep $\mu_W\le3$. It is weaker in what it gives: $n^{k/\mu_0-1-o(1)}$ instead of near-dimension. At $\mu_0=2$ with empty exceptional set it gives near-dimension (Thm 1.2) and is then stronger than S0727 at that cell.

**Theorem 5.2 (reduction). Proved.** Conjecture 5.1 implies $\chi(D^n_k)\ge\frac{1}{2n+5}\big(\frac14\big(\frac{n-k+1}{k(\log_2n+2)}\big)^k\big)^{1/\mu_0}-1\ge n^{2+1/(2\mu_0)}$ for large $n$, hence S0622 (with $\epsilon=1/(2\mu_0)$) and S0023 (via S0623).
*Proof.* Let $L=(\frac{n-k+1}{k(\log_2n+2)})^k$ and take the decomposition of 5.1 with $M=\chi(D^n_k)$, $\mu=\mu_0$, $|H_{\mu_0}|\le L/2$ in Theorem 1.3: $L/2\le M+(4\lfloor n/2\rfloor+5)^{\mu_0}\sum_{j=1}^{\mu_0}\binom Mj\le2\big((2n+5)(M+1)\big)^{\mu_0}$ (each summand is $\le((2n+5)(M+1))^{\mu_0}$, using $\sum_{j=1}^{\mu}\binom Mj\le(M+1)^\mu-1$ and $\mu_0\ge1$). So $(2n+5)(M+1)\ge(L/4)^{1/\mu_0}$, and $L^{1/\mu_0}=n^{k/\mu_0}(\log n)^{-O(1)}$ with $k/\mu_0-1\ge2+1/\mu_0$. $\square$
Also: **if some rank-attaining decomposition at one layer $k\ge2$ has $\mu_W\le2$ for all large $n$, then $\chi(D^n_k)\ge((n-k+1)/(k(\log_2n+\frac72)))^k$** (Thm 1.2; rank-attaining pieces are independent); for $k\ge3$ this gives S0622 with exponent $k-\epsilon$.

## 6. Proposed cards (`cards-16/`)

| id | kind | status | content | route file |
|---|---|---|---|---|
| S1920 | lemma | proved | deep multiplicity $\le2$ (independent deep pieces) forces presented depth $\le2$; local form | Lemma 1.1, Remark 4.2 |
| S1921 | theorem | proved | independent layer decompositions with deep multiplicity $\le2$ have $M\ge N/D_k(a_N-1+\lceil5k/2\rceil)$ | Thm 1.2 |
| S1922 | theorem | proved | exceptional-set bound $\chi_R\le M+|H_\mu|+(4\lfloor n/2\rfloor+5)^\mu\binom M{\le\mu}$; cheap $\Rightarrow$ many points of deep multiplicity $\ge k/3$ | Thm 1.3, Cor 1.4 |
| S1923 | proposition | proved | multiplicity one = tilings by flats of dim $\le k$, $M\ge N/2^k$ | Prop 1.5 |
| S1924 | computation | proved | multiplicity table of all known decompositions, $n\le10$ | Section 2 |
| S1925 | proposition | proved | packings: cell multiplicity at weight $\ge k$, deep multiplicity $M$ at $0$ for $K_5$-packings | Prop 3.1 |
| S1926 | conjecture | stated | bounded deep multiplicity off a sparse set at some $k>3\mu_0$ | Conj 5.1 |
| S1927 | theorem (reduction) | proved | S1926 $\Rightarrow$ S0622, S0023 | Thm 5.2 |
| S1928 | question | stated | must cheap decompositions have $\mu_W\to\infty$; is multiplicity nearly free | 4.4, 4.5 |

Referee priorities: S1920 (the only new 2-adic argument; it also replaces the unrefereed S0442(5) for our purposes), S1922 (the truncation step), S1927 (constants). S1924 can be re-run with the commands of Section 2. The S1142 multiplicity remark (3(b)) is Sketch and is not carded.

## Hand-back

**Done.** Multiplicity $m(x)$ (pieces through $x$), restricted to layer points, and deep multiplicity $m_W(x)$ (pieces with $v_\varpi(b)<0$) for layer decompositions; cards S1920-S1928 in `cards-16/`; script `scripts/r30_16_mu.py`.

- **(1) The reduction (Proved, S1922 + S1927).** S1723(b) does restrict the multiplicity to the deep web, using integrality of the target and nothing else. The right second hop is the shadow bound S0821(ii) + S0060 (as S1724's referee said), not S0831 (needs S0828 on every span) and not S0620 (needs a depth bound). New: an exceptional set is free. $((n-k+1)/(k(\log_2n+2)))^k\le\chi_R\le M+|H_\mu|+(4\lfloor n/2\rfloor+5)^\mu\binom M{\le\mu}$, with $H_\mu$ = points in more than $\mu$ deep pieces. So a cheap decomposition ($k\ge3$) has $\ge c_k(n/\log n)^k$ points in more than $k/(3+\epsilon)-1$ deep pieces. Reduction S1927: the conjecture S1926 implies $\chi(D^n_k)\ge n^{2+1/(2\mu_0)}$, hence S0622 and S0023.
- **(1') Multiplicity 2 (Proved, S1920, S1921).** If the deep pieces are independent and each point lies in at most two of them, the presented depth is $\le2$. The proof is self-contained, in local form, and redoes the unrefereed S0442(5). With S0620 this gives $M\ge N/D_k(a_N-1+\lceil5k/2\rceil)\ge((n-k+1)/(k(\log_2n+7/2)))^k$ for any such independent decomposition. So for $\mu_W\le2$ the hop is S0620 and the bound is near-dimension. Every cheap independent decomposition has a point in $\ge3$ deep pieces.
- **(1'') Multiplicity 1 (Proved, S1923).** Flats inside $\Lambda_k$ have dimension $\le k$, so a decomposition with $\mu=1$ is a tiling and has $M\ge N/2^k$.
- **(2) Data (Computed, S1924).**
  - Complete optimal lists ($D^4_2$, $W_4$, $W_5$, $W_6$, $D^5_2$, $D^6_2$, $D^6_3$, $D^7_3$; $D^8_4$ unique): $\mu_W\in\{0,2\}$, $\mu_L\le2$, $\mu\le3$, with $\mu_W=0$ exactly at depth 0.
  - Witnesses at $(7,2)$, $(8,2)$, $(8,3)$: $\mu_W=2$. At $(9,2)$ and $(10,2)$: $\mu_W=4$, but only at 2 and 10 points (two deep mechanisms overlapping).
  - All unions of layers, $n=5..7$: about 19 000 optimal decompositions. 24 per level have $\mu_W=3$, with presented depth 3 or 4. None has $\mu_W\le2$ with depth $\ge3$, which checks S1920.
  - $\mu_W$ depends on the basis inside one rank-attaining span: 9 bases have 2 and 6 have 3.
- **General $n$ (Proved, S1925).** Packings of small optimal cells on block designs keep the cell's multiplicity at points of weight $\ge k$. The $K_5$-packing of $D^n_2$ ($M=N/5$, the best known ratio) has $m_W(0)=M$ and $m_W\le2$ at every other point. Pascal recursions keep $\mu$. Full-support Fourier and tensor (QPG) decompositions have $\mu=M$ but exponential $M$. No known polynomial-size layer decomposition is tower-like.
  - **Sketch:** S1142's depth gadgets have $\mu_W\le3$, so depth is free without spending multiplicity.
- **(3) Theory.** The atom method ends at $\mu\approx k/3$; its two losses are intrinsic (Section 4.3). Forcing $\mu_W\to\infty$ at fixed $k$ needs something like S1726 (Question S1928). The exceptional points cannot be pushed onto the layer by counting (off-layer remark, Proved).
- **(4) Verdict.** Bounded multiplicity is not excluded. The max form is the wrong one: packings have $\mu_W=M$ at the origin, and $\mu_W$ depends on the basis. The natural statement is **Conjecture S1926**: at some layer $k>3\mu_0$ an optimal decomposition has $\le\mu_0$ deep pieces through all but $\frac12(\frac{n-k+1}{k(\log_2n+2)})^k$ points.
  - Consistent with every known decomposition ($\mu_0=4$, exceptional set $O_k(n^{k-1})$).
  - Incomparable with S0727. It survives a depth-3 $D^7_2$ and S1142-type gluing.
  - Weak support: no data at $k\ge7$, and no mechanism linking rank attainment to multiplicity.
- **Referee first:** S1920 (2-adic step), S1922 (truncated inclusion-exclusion), S1927 (constants).
