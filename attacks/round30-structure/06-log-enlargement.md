# Route 06: phased division lemma and log enlargement

Round 30, route 06. Cards in `cards-06/`, id block S1720 to S1739.

## Status

**Status (2026-10-10): DONE (theory); the `4:0 x 4:0` computation is NOT decided (Section E, S1727).** Proved: phases cost $O(n)$ per piece, so the division lemma is the real halving lemma (S1720); the phased DL at multiplicity $\le3$, linear on bipartite cover graphs and quadratic in general (S1721); bounded multiplicity $\mu$ gives relaxed exponent $0$ at dimension $(4\lfloor n/2\rfloor+5)^\mu\binom{M}{\le\mu}$ for **every** span (S1722), so S0828 holds with exponent $0$ on all spans with a multiplicity-$\le3$ basis, rank-attaining or not (S1723); layer corollary (S1724). Questions S1725, S1726.

## A. Setup and cited cards

Notation of [[S0100]], [[S0820]], [[S0741]]: $R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $2=-i\varpi^2$, so $2/\varpi=1-i=-i\varpi$. A stabilizer state is $s=\tau\mathbf 1_A$ with $\tau=\kappa i^{\lambda}(-1)^q$ on the flat $A$ ($\kappa\in\mu_4$, $\lambda$ affine, $q$ quadratic). $\chi_R$ is the integral rank, $\rho_2$ the $\mathbb F_2$ flat rank, $e^{(K)}$ the relaxed depth; $e^{(K)}(t)\le e\iff\chi_R(\varpi^et)\le K$ ([[S0821]](i)). For a family $s_l=\tau_l\mathbf 1_{A_l}$ ($l\le M$) the **multiplicity** is $\mu=\max_x\#\{l:x\in A_l\}$, and $A_T=\bigcap_{l\in T}A_l$ for $T\subseteq[M]$. Atoms are the level sets of the signature $x\mapsto(s_1(x),\dots,s_M(x))$ ([[S0541]], [[S0825]]). DL($P$), wDL($C$) are as in [[S0985]]/[[S0986]].

Tools used: the ladder [[S0822]] ($\mathbf 1_Q$ for a quadric level set $Q$ on a flat $E$ is a sum with coefficients $1$ of at most $\lfloor\dim E/2\rfloor+1$ stabilizer states); pointwise products of stabilizer states are stabilizer states or $0$ ([[S0821]](iv)); atom closure [[S0825]] ($L_V\subseteq\bigoplus_aR\mathbf 1_a$); the reduction to unit coefficients S0986(i); the halving obstruction [[S0988]].

## B. Phases cost additively; the division lemma at multiplicity 2 and 3

**Lemma B1 (phase stripping). Proved.** Let $h=\sum_{l\in I}\tau_l\mathbf 1_{A_l}$ (unit coefficients) and $c=\sum_{l\in I}\mathbf 1_{A_l}$. Then $\varpi\mid h$ iff $c$ is even, and then
$$\frac h\varpi=\sum_{l\in I}\frac{\tau_l-1}{\varpi}\mathbf 1_{A_l}\;-\;i\varpi\cdot\frac c2,\qquad\chi_R\Big(\frac{\tau_l-1}\varpi\mathbf 1_{A_l}\Big)\le3\big(\lfloor\dim A_l/2\rfloor+1\big),$$
so $\chi_R(h/\varpi)\le3(\lfloor n/2\rfloor+1)|I|+\chi_R(c/2)$.

*Proof.* $h=\sum_l(\tau_l-1)\mathbf 1_{A_l}+c$, an identity of functions. Each $\tau_l-1$ takes values in $\{0,i-1,-2,-i-1\}\subseteq\varpi R$, so $\varpi\mid h\iff\varpi\mid c\iff c$ even, and $c/\varpi=(2/\varpi)(c/2)=-i\varpi(c/2)$. Pointwise $(\zeta-1)/\varpi=0,\,i,\,i-1,\,-1$ for $\zeta=1,i,-1,-i$, so $\frac{\tau_l-1}\varpi\mathbf 1_{A_l}=i\mathbf 1_{\{\tau_l=i\}}+(i-1)\mathbf 1_{\{\tau_l=-1\}}-\mathbf 1_{\{\tau_l=-i\}}$ with sets inside $A_l$. Each set $\{x\in A_l:\tau_l(x)=\zeta\}$ is $\{\lambda_l=a\}\cap\{q_l=b\}\cap A_l$ for the unique $(a,b)$ with $\zeta/\kappa_l=i^a(-1)^b$: a quadric level set on a flat, at most $\lfloor\dim A_l/2\rfloor+1$ states by the ladder. $\square$

So the phases of a unit dependency cost only $O(n)$ states per piece, and the whole difficulty of the division lemma is the **real halving** $c\mapsto c/2$ (route 19 had treated phased intersections as products of quadric level sets; this is not needed).

**Corollary B2 (DL is the real halving lemma). Proved.** Let HL($P$) be: for flats $A_1,\dots,A_K$ of $\mathbb F_2^n$ with $c=\sum_l\mathbf 1_{A_l}$ even, $\chi_R(c/2)\le P(n)K$. Then HL($P$) implies DL($P+3\lfloor n/2\rfloor+4$), and DL($P$) implies HL($P^2$). The same holds with $P(n)K$ replaced by $(nK)^C$ (weak forms), with $C\mapsto C+2$ resp. $C\mapsto C^2+C$ ($n,K\ge2$; e.g. $K(\frac32n+4)+(nK)^C\le(nK)^{C+2}$ and $n^C(nK)^{C^2}\le(nK)^{C^2+C}$).

*Proof.* HL$\Rightarrow$DL: S0986(i) writes $f/\varpi=h/\varpi+\sum_l\beta_ls_l$ with $h$ the unit part on $I\subseteq[K]$; then B1. DL$\Rightarrow$HL: $c$ is a unit combination of $K$ states, so $\chi_R(c/\varpi)\le PK$; $c/2=(i\,c/\varpi)/\varpi$ and $i\,c/\varpi$ is an $R$-combination of $\le PK$ states divisible by $\varpi$, so a second DL gives $\chi_R(c/2)\le P^2K$. Weak forms: the same two steps. $\square$

**Proposition B3 (multiplicity $\le3$). Proved.** Let $f=\sum_{l\le K}r_ls_l$ with $\varpi\mid f$ and every point in at most $3$ of the $A_l$. Let $I=\{l:r_l\in R^\times\}$. Then $c_I=\sum_{l\in I}\mathbf 1_{A_l}\in\{0,2\}$ pointwise, so $\{A_l\}_{l\in I}$ is an exact $2$-cover of $U=\{c_I=2\}$, $c_I/2=\mathbf 1_U$, and the nonempty cells $C_{ll'}=A_l\cap A_{l'}$ ($l\ne l'\in I$) partition $U$. Let $G$ be the graph on $I$ with an edge for each nonempty cell and $\beta(G)=|E(G)|-\mathrm{maxcut}(G)$ (fewest edges whose deletion leaves $G$ bipartite). Then
$$\chi_R(\mathbf 1_U)\le|I|+\beta(G),\qquad \chi_R(f/\varpi)\le(3\lfloor n/2\rfloor+5)K+\beta(G)\le(3\lfloor n/2\rfloor+5)K+\tfrac14K(K-1).$$
Conversely, for the real exact $2$-cover $h=\sum_{l\in I}\mathbf 1_{A_l}=2\cdot\mathbf 1_U$: $\chi_R(h/\varpi)=\chi_R((1-i)\mathbf 1_U)\ge\frac12\rho_2(\mathbf 1_U)$ ([[S0988]], whose $e_2$ is $\mathbf 1_U$ here).

*Proof.* $c_I$ is even (B1, since $\varpi\mid f$ forces $\varpi\mid h$ by S0986(i)) and at most $3$. For $X\subseteq I$, at a point of the cell $C_{ll'}$ the sum $\sum_{l''\in X}\mathbf 1_{A_{l''}}$ equals $|\{l,l'\}\cap X|$, so
$$\mathbf 1_U=\sum_{l\in X}\mathbf 1_{A_l}-\sum_{ll'\in E,\ l,l'\in X}\mathbf 1_{C_{ll'}}+\sum_{ll'\in E,\ l,l'\notin X}\mathbf 1_{C_{ll'}},$$
$|X|+\#\{\text{monochromatic edges}\}$ flats; a maximum cut gives $|I|+\beta(G)$. Then $\chi_R(f/\varpi)\le K+3(\lfloor n/2\rfloor+1)|I|+|I|+\beta(G)$ by S0986(i) and B1. $\beta\le|E|/2\le\binom K2/2$. The lower bound is S0988 with $c/2=\mathbf 1_U$. $\square$

**Reading.** (1) At multiplicity $\le3$ (in particular $\le2$) the **phased** division lemma holds in the weak (quadratic) form, $\chi_R(f/\varpi)\le(3\lfloor n/2\rfloor+5)K+K^2/4$, and in the **linear** form DL($3\lfloor n/2\rfloor+5$) whenever the unit pieces' cover graph is bipartite (for instance when they split into two partitions of $U$ into flats), and DL($3\lfloor n/2\rfloor+5+\beta(G)/K$) in general. (2) The linear form at multiplicity $\le3$ is equivalent, up to the factor $2$ and linear terms, to a purely combinatorial statement: *the union $U$ of an exact $2$-cover by $K$ flats has $\chi_R(\mathbf 1_U)\le P(n)K$* (Question, card S1725). It is the multiplicity-$2$ instance of S0989 ($e_2=\mathbf 1_U$). (3) S0442(1)-(2) is the web analogue: in a deep web of multiplicity $\le3$ the minimal class at each point is a pair, and the top class is an exact $2$-cover. B3 needs only the parity, not the web structure.

*Tests of (2) on structured 2-covers (Proved by hand).* (a) Two flat partitions of $U$ (grids, e.g. cosets of two complementary subspaces, $K=2^{n/2+1}$, $|E|=K^2/4$): bipartite, $\chi_R(\mathbf 1_U)\le K/2$. (b) A dense non-bipartite one: in $\mathbb F_{2^d}^2=\mathbb F_2^{2d}$ the $q+1$ lines $A_t=\{x=ty+t^2\}$ ($t\in\mathbb F_q$, $q=2^d$) and $A_\infty=\{y=0\}$ (a dual hyperoval minus the line at infinity) pairwise meet in exactly one point and no point lies on three: $A_t\cap A_s=\{(ts,t+s)\}$, $A_t\cap A_\infty=\{(t^2,0)\}$, and $t^2+yt+x$ has $0$ or $2$ roots for $y\ne0$. So $G=K_{q+1}$, $\beta(G)\approx K^2/4$, and the cover bound of B3 is quadratic. But $U\cap\{y=c\}$ ($c\ne0$) is $\{x:\mathrm{Tr}(x/c^2)=0\}$, a hyperplane of the column, so $\mathbf 1_U$ is a disjoint sum of $q=K-1$ flats: $\chi_R(\mathbf 1_U)\le K-1$. The quadratic term of B3 is an artefact of using only cells and pieces. No exact $2$-cover with $\chi_R(\mathbf 1_U)>2K$ is known to me.

## C. Bounded multiplicity: relaxed exponent 0 at dimension $(cnM)^\mu$

The carry recursion iterates DL once per level ([[S0165]], S0986(ii)), so even a linear DL removes only $O(\log(nM)/\log P)$ levels at polynomial cost, and a quadratic one only $O(\log\log)$. At bounded multiplicity one does not need levels at all: the atoms are few and cheap.

**Theorem C1 (bounded multiplicity). Proved.** Let $V$ be spanned by stabilizer states $s_l=\tau_l\mathbf 1_{A_l}$, $l\le M$ (not necessarily independent), of multiplicity $\le\mu$ on $n$ qubits, and $N=\#\{\emptyset\ne T\subseteq[M]:A_T\ne\emptyset\}\le\sum_{k=1}^{\mu}\binom Mk$. Then $L_V\subseteq L_S(V')$ for a stabilizer-spanned $V'\supseteq V$ with
$$\dim V'\le(4\lfloor n/2\rfloor+5)^{\mu}\,N\le\big((4\lfloor n/2\rfloor+5)(M+1)\big)^{\mu}.$$
So every $t\in L_V$ has $e^{(K)}(t)=0$ at $K=(4\lfloor n/2\rfloor+5)^\mu N$, and $\chi_R(t)\le(4\lfloor n/2\rfloor+5)^\mu N$.

*Proof.* (1) *Atoms.* For $x$ in the support let $T(x)=\{l:x\in A_l\}$, $|T(x)|\le\mu$. The signature of $x$ is determined by $T=T(x)$ and $\zeta=(\tau_l(x))_{l\in T}\in\mu_4^T$, so the nonzero atoms are among the sets $a(T,\zeta)=\{x:T(x)=T,\ \tau_l(x)=\zeta_l\ (l\in T)\}$, $A_T\ne\emptyset$. By [[S0825]] every $t\in L_V$ is $\sum_at(a)\mathbf 1_a$ with $t(a)\in R$ (and $t=0$ off the supports). It suffices that each $\mathbf 1_{a(T,\zeta)}\in L_S(V')$.
(2) *Inclusion-exclusion.* Since $A_{T'}=\emptyset$ for $|T'|>\mu$,
$$\mathbf 1_{a(T,\zeta)}=\sum_{T'\supseteq T,\ A_{T'}\ne\emptyset}(-1)^{|T'\setminus T|}\,\mathbf 1_{B_{T'}(T,\zeta)},\qquad B_{T'}(T,\zeta)=A_{T'}\cap\bigcap_{l\in T}\{\tau_l=\zeta_l\}.$$
Indeed $\mathbf 1_{a(T,\zeta)}=\mathbf 1_{A_T\cap\{\tau_l=\zeta_l,\,l\in T\}}\cdot\mathbf 1_{A_T\setminus\bigcup_{l\notin T}A_l}$ and the second factor is $\sum_{S\subseteq[M]\setminus T}(-1)^{|S|}\mathbf 1_{A_{T\cup S}}$.
(3) *Ladders and products.* For $l\in T\subseteq T'$, $A_{T'}\cap\{\tau_l=\zeta_l\}=A_{T'}\cap\{\lambda_l=a_l\}\cap\{q_l=b_l\}$ is a quadric level set on a flat (as in B1), so its indicator is a sum with coefficients $1$ of at most $\lfloor n/2\rfloor+1$ stabilizer states ([[S0822]]). $\mathbf 1_{B_{T'}(T,\zeta)}$ is the pointwise product of these $|T|$ indicators, hence a sum of at most $(\lfloor n/2\rfloor+1)^{|T|}$ pointwise products of stabilizer states, each a stabilizer state or $0$.
(4) *Count.* Let $V'$ be spanned by $V$ and all these product states. The number of states is at most
$$\sum_{T'}\ \sum_{\emptyset\ne T\subseteq T'}4^{|T|}(\lfloor n/2\rfloor+1)^{|T|}=\sum_{T'}\big((4\lfloor n/2\rfloor+5)^{|T'|}-1\big)\le(4\lfloor n/2\rfloor+5)^{\mu}N,$$
sums over $T'$ with $A_{T'}\ne\emptyset$, $|T'|\le\mu$. Then $V\subseteq V'$ (every $s_l\in L_V\subseteq L_S(V')$), so $V$ need not be added, and $N\le\sum_{k=1}^\mu\binom Mk\le(M+1)^\mu$ since $\binom Mk\le\binom\mu kM^k$ for $k\le\mu$. $\square$

*Remarks.* (i) This is [[S0825]] made quantitative by multiplicity: at multiplicity $\mu$ there are at most $4^\mu N$ atoms, and each is an alternating sum of intersections of at most $\mu$ quadric level sets with flats. (ii) Sign chains have multiplicity $3$ ([[S0562]], [[S0666]]), so C1 reproves [[S0983]] up to the $n$-dependence (S0983 has $2M^3+(\lfloor m/2\rfloor+2)M^2$; C1 has $(4\lfloor n/2\rfloor+5)^3\binom{M}{\le3}$). Two-strand chains ($a_{\max}=(M+2)/2$, [[S0663]]) are covered too. (iii) C1 does not use rank-attainment, S0442, or the valuation structure. (iv) C1 also gives the phased **weak** division lemma at every bounded multiplicity: $f/\varpi\in L_{\mathrm{span}(s_l)}$, so $\chi_R(f/\varpi)\le(4\lfloor n/2\rfloor+5)^\mu\sum_{k\le\mu}\binom Kk$, the phased form of S0987(d).

## D. Enlargement consequences

**Corollary D1 (S0828 at bounded multiplicity, with exponent 0). Proved.** (a) If $V$ ($\dim V=M$, $n\ge2$) has a stabilizer spanning set of multiplicity $\le\mu$, then $L_V\subseteq L_S(V')$ with $\dim V'\le(4\lfloor n/2\rfloor+5)^\mu\sum_{k\le\mu}\binom Mk\le(nM)^{3\mu}$; so [[S0828]] holds on such $V$ with exponent $0$ and $C=3\mu$. In particular every span with a basis of multiplicity $\le3$ (every rank-attaining decomposition of multiplicity $\le3$, every sign chain [[S0562]], the spans of [[S0666]] with unbounded $a_{\max}$) has relaxed exponent $0$ at dimension $\le(4\lfloor n/2\rfloor+5)^3(M+\binom M2+\binom M3)$. This is stronger than the requested $O(\log M)$. (b) (Only the deep web counts.) If $t$ is integral, $t=\sum_{l\le M}b_ls_l$, and the deep web $W=\{l:v(b_l)<0\}$ has multiplicity $\le\mu$, then $\chi_R(t)\le M+(4\lfloor n/2\rfloor+5)^\mu\sum_{k\le\mu}\binom{|W|}k$, i.e. $e^{(K)}(t)=0$ at that $K$. With [[S0442]]: $\mu_W\le2$ already forces depth $\le2$ (S0442(5)); $\mu_W=3$ allows any depth (sign chains) but costs only $O(n^3|W|^3)$ states to remove. (c) (S0832 at bounded multiplicity.) $\chi_R(t)\le(4\lfloor n/2\rfloor+5)^\mu\sum_{k\le\mu}\binom{\chi(t)}k$ if $t$ has a rank-attaining decomposition of multiplicity $\le\mu$.

*Proof.* (a) C1, and $(4\lfloor n/2\rfloor+5)(M+1)\le7nM\le(nM)^3$ for $n,M\ge2$. (b) $t-t_W=\sum_{l\notin W}b_ls_l$ is an $R$-combination of $\le M$ states, so $t_W$ is integral and lies in $L_{\mathrm{span}W}$; C1 on $\mathrm{span}W$. (c) is (b) with $W$ everything. $\square$

**Corollary D2 (low-multiplicity decompositions of the layer are expensive). Proved.** Every decomposition of $\mathbf 1_{\Lambda_k}$ on $n$ qubits into $M$ stabilizer states of multiplicity $\le\mu$ has $(M+1)\ge c_k^{1/\mu}(n/\log_2n)^{k/\mu}/(2n+5)$, with $c_k>0$ from [[S0060]]. *Proof.* $\chi_R(\mathbf 1_{\Lambda_k})\ge\rho_2(\mathbf 1_{\Lambda_k})\ge c_k(n/\log_2n)^k$ ([[S0821]](ii), [[S0060]]), against D1(c) in the form $\chi_R\le((2n+5)(M+1))^\mu$. $\square$ So a decomposition with $M\le n^{2+\epsilon}$ needs $\mu\ge(k-o(1))/(3+\epsilon)$: cheap layer decompositions must have high multiplicity (a counting statement; for the goal's regime it says nothing new unless $k$ is large compared with the multiplicity).

**What is left of S0828 (Proved reading).** A counterexample to S0828 with constants $C,C_0$ must consist of spans all of whose stabilizer spanning sets have multiplicity $>C/3$; along a family refuting S0828 for every $C$ the least multiplicity tends to infinity. The one candidate for depth that survives polynomial enlargement is tensor depth: products of $m$ quadric blocks of half-rank $r$ have presented depth $2m$ in spans of multiplicity $M=2^m$ (all pieces full-support on the product support), and if [[S0991]] holds their exponent-$0$ cost is $\ge r^m$, superpolynomial at $m=r=\sqrt{n/2}$ (with $n$ small, $n=O(\log M)$, towers are shallow anyway, [[S0743]](2)). Both ends fit **$e^{(\mathrm{poly})}\le C_0\log_2(2\mu)$**, posed as Question S1726: it would imply S0828 ($\mu\le M$), it is true at bounded $\mu$ (exponent $0$, C1), and at the towers it allows the presented depth $2\log_2M$ with $C_0=2$.

**Exchange-rate comparison.** Through the carry recursion a linear DL removes one level per factor $P(n)$; the phased DL at multiplicity $\le3$ (B3) is linear only on bipartite covers, quadratic in general. C1 sidesteps levels entirely, so for S0828 at bounded multiplicity the division lemma is not needed; DL matters only at unbounded multiplicity, where neither B3 nor C1 applies.

## E. SAT test of S0991 at 4:0 x 4:0, r = 6, 7, 8

Target $g=\mathbf 1_{4:0}\otimes\mathbf 1_{4:0}$ on $8$ bits ($q=y_0y_1+y_2y_3$ per block, level $0$; $|\mathrm{supp}|=100$). Known: $6\le\rho_2(g)\le\chi_R\le9$ ([[S0990]]); S0991 predicts $\rho_2=9$. A value $\le8$ would make $\rho_2$ non-multiplicative here.

**Method (complete).** Scripts `scripts/r30_06_orbits.py`, `scripts/r30_06_sat.py`, library `scripts/r30_06_lib.py` (verbatim copies of route 08's encoder pieces and route 19's target; route 19's scripts are not on the box).
1. *Symmetry.* $H$ is generated by affine automorphisms of each block's level set (brute force over $\mathrm{AGL}(4,2)$: $720$ maps preserve $\{q=0\}$) and the block swap. All $7866259$ flats of $\mathbb F_2^8$ are enumerated in canonical form (RREF basis, reduced coset point) and merged into orbits by union-find under $4$ random automorphisms per block plus the swap. If these generate only a subgroup of $H$ the orbits are finer, so the representative list is complete regardless.
2. *Case split.* Let $g=\sum_{i\le\rho}\mathbf 1_{F_i}$ be a minimal decomposition with $\rho\le R$ (distinct flats), $F_0$ one of maximal dimension $d_0$. Some $h\in H$ maps $F_0$ to a representative and fixes $g$, so WLOG $F_0$ is a representative. Then $g+\mathbf 1_{F_0}$ is a sum of $\rho-1\le R-1$ distinct flats of codimension $\ge8-d_0$. The least point $x_1$ of $\mathrm{supp}(g+F_0)$ lies in an odd number of them, so WLOG flat $1$ contains $x_1$ (always used). Flats $2,\dots,R-1$ are optional (a used-prefix; unused flats have all variables $0$ and contribute nothing) and strictly lex-ordered when used. One SAT instance per representative decides "$\rho_2(g)\le R$ with this $F_0$". Representatives with $R\cdot2^{d_0}<100$ are skipped (the flats could not cover the support).
3. *Soundness of answers.* SAT models are decoded, each flat is checked to be a flat of dimension $\le d_0$, and the sum is re-verified pointwise. UNSAT on every representative proves $\rho_2(g)>R$.

**Validation.** On `2:0 2:0` (laptop, $26$ orbits): $R=3$ all UNSAT, $R=4$ SAT (verified $4$-flat decomposition), matching $\rho_2=4$. On `2:0 4:0` (box, $132$ orbits, the same number as route 19's MITM): $R=5$: all $71$ instances UNSAT in $64$ s ($61$ skipped by size), $R=6$: SAT in $4$ s (verified). This reproduces $\rho_2(\text{`2:0 4:0'})=6$ (S0990: plain SAT $495$ s, MITM $906$ s).

**Orbits (Computed).** $7866259$ flats of $\mathbb F_2^8$ fall into $343$ orbits under the generated group (by dimension $0..8$: $3,13,49,95,104,55,19,4,1$; sizes sum checked), `logs/r30_06_orbits_4040.log`. The size bound leaves $79$ representatives ($d_0\ge5$) for $R=6$ and $183$ ($d_0\ge4$) for $R=7,8$.

**Cube refinement (Proved necessary conditions, used for pruning).** *Lemma E1.* For a subspace $H\le\mathbb F_2^8$ the iterated derivative $D_H$ (along any basis) maps $\mathbf 1_F$ to $\mathbf 1_{F+H}$ if $H\cap\mathrm{dir}F=0$ and to $0$ otherwise. (At $x$, $\{S:x+h_S\in F\}$ is empty or a coset of $\{S:h_S\in\mathrm{dir}F\}$.) So $D_Hg$ is a sum of flats of the same dimensions $\le8-\dim H$, covering $\mathrm{supp}(D_Hg)/H$. For $g=\mathbf 1_{4:0}\otimes\mathbf 1_{4:0}$ ($u\in X$, $P\subset X$ and $Q'\subset Y$ symplectic planes, $v\in Y$): $H=\langle(u,0)\rangle$ gives $40$ points with dims $\le7$; $H=P\times0$ gives $\mathbf 1\otimes\mathbf 1_{4:0}$ on $\mathbb F_2^6$ ($40$ points, $\ge3$ flats, dims $\le6$); $H=P\times\langle v\rangle$: $16$ points, dims $\le5$; $H=P\times Q'$: the constant $1$ on $\mathbb F_2^4$, dims $\le4$, mass $\ge16$. With the slice count ($\sum_i\min(10,2^{d_i})\ge30$: each of the $10$ slices $y\in Q$ meets $\ge3$ flats, $\rho_2(\mathbf 1_{4:0})=3$), the cover bound $\sum2^{d_i}\ge100$ and the parity of the number of points, these prune the codimension profiles (`--split`: one sorted codim multiset for all flats after $F_0$, one clause "some flat contains $x_1$", lex within equal codims; complete for the same reasons). Cube counts: $9056$ ($R=6$), $63790$ ($R=8$), `scripts/r30_06_count.py`.

**Result: not decided (Computed status at hand-back).** Kissat on this encoding does not reach $R\ge6$ at $8$ qubits within the session's budget:
- unsplit $R=6$: no one of the $79$ instances finished in $24$ min ($7$ in parallel, box load $\approx45$ on $32$ cores);
- split $R=6$: the first $572$ of $9056$ cubes are UNSAT, the $4$-flat profiles take $\approx60$ s per cube, so the sweep would need about a day; it was stopped;
- validation of the merged split on `2:0 4:0`, $R=5$: $1200$ of $2746$ cubes UNSAT before it was stopped (the unsplit run above decides the same in $64$ s, so cubing only hurts here).

So $6\le\rho_2(\text{`4:0 x 4:0'})\le9$ stands ([[S0990]]); S0991 is neither confirmed nor refuted here. **Restriction lower bounds** ($\rho_2(g|_A)\le\rho_2(g)$, `scripts/r30_06_restrict.py`, all $19$ six-dimensional and $4$ seven-dimensional orbit representatives): see S1727 for the values reached.

## F. Residual questions

1. **(S1725, Question)** Linear division lemma at multiplicity $\le3$ $\iff$ $\chi_R(\mathbf 1_U)\le P(n)K$ for unions of exact $2$-covers by $K$ flats. Known: $\le K+\beta(G)$; linear on bipartite covers and on the dual-hyperoval cover. A counterexample needs $K=n^{\omega(1)}$, many odd cycles, and cells not refined by few flats; it would also answer S0989.
2. **(S1726, Question)** Multiplicity form of S0828: exponent $\le C_0\log_2(2\mu(V))$ at dimension $(nM)^C$. True at bounded $\mu$ (exponent $0$), allows the towers' $2\log_2M$; implies S0828.
3. **(General DL, S0985)** By S1720 the general (any multiplicity) division lemma is exactly the real halving lemma HL: is $\chi_R(c/2)\le P(n)K$ for every even count $c$ of $K$ flats? Phases are irrelevant. At multiplicity $\mu$, S0987(d) and S1722 give $O(n^\mu K^\mu)$-type bounds only.
4. **(S0991 at `4:0 x 4:0`)** Section E.
5. **(Sharper constants)** C1's $(4\lfloor n/2\rfloor+5)^\mu$ is crude: S0983 gets $O(nM^2+M^3)$ for sign chains. Whether bounded multiplicity always allows $\dim V'=O(n M^{\mu})$ or even $O(nM)$ (cf. S0984) is open and does not matter for S0828.

## G. Cards written, scripts, logs

| card | label | content |
|---|---|---|
| S1720 | Proved | phase stripping; DL $\iff$ real halving HL (up to $P\mapsto P+3\lfloor n/2\rfloor+4$, $P\mapsto P^2$) |
| S1721 | Proved | phased DL at multiplicity $\le3$: $(3\lfloor n/2\rfloor+5)K+\beta(G)$; linear on bipartite covers; lower bound $\frac12\rho_2(\mathbf 1_U)$ |
| S1722 | Proved | bounded multiplicity $\mu$: $L_V\subseteq L_S(V')$, $\dim V'\le(4\lfloor n/2\rfloor+5)^\mu N$ |
| S1723 | Proved | S0828 with exponent $0$ at bounded multiplicity; deep-web form; S0832 at bounded multiplicity |
| S1724 | Proved | multiplicity-$\mu$ decompositions of $\mathbf 1_{\Lambda_k}$: $((2n+5)(M+1))^\mu\ge c_k(n/\log n)^k$ |
| S1725 | Question | $\chi_R(\mathbf 1_U)\le P(n)K$ for exact $2$-covers |
| S1726 | Question | multiplicity form of S0828 |
| S1727 | Computed (partial) | method and orbits for `4:0 x 4:0`; value undecided in $[6,9]$ |

Scripts: `scripts/r30_06_check.py` (identities of B1, B3, C1; `uv run --with numpy python scripts/r30_06_check.py 5 10 3 1`, `... 6 6 2 7`, each $<5$ s), `scripts/r30_06_lib.py`, `scripts/r30_06_orbits.py`, `scripts/r30_06_sat.py`. Laptop: `uv run --with numpy python scripts/r30_06_orbits.py attacks/round30-structure/logs/r30_06_reps_2020.txt 4 2:0 2:0`, then `... r30_06_sat.py attacks/round30-structure/logs/r30_06_reps_2020.txt R 4 20 2:0 2:0` ($R=3,4$). Box logs (`~/stabrank-research/logs/`): `r30_06_orbits_2040.log`, `r30_06_orbits_4040.log`, `r30_06_sat_2040_r5.log`, `r30_06_sat_2040_r6.log`, `r30_06_sat_4040_r*.log`; representative files `r30_06_reps_2040.txt`, `r30_06_reps_4040.txt`. Also `scripts/r30_06_count.py`, `scripts/r30_06_restrict.py` (still running at hand-back: `r30_06_restrict_4040_d6.log`, `r30_06_restrict_4040_d7.log`, self-terminating, about 3 h at most).

## Hand-back

**Status: DONE for the theory; the SAT test of S0991 is not decided.** No ledger edits, no git. Cards S1720 to S1727 are in `cards-06/`.

1. **Phases are free (S1720, Proved).** $h/\varpi=\sum_l\frac{\tau_l-1}{\varpi}\mathbf 1_{A_l}-i\varpi\,c/2$, with each term costing $\le3(\lfloor n/2\rfloor+1)$ states.
   - So the division lemma S0985 is equivalent to the **real halving lemma** $\chi_R(c/2)\le P(n)K$ for even flat counts: HL($P$)$\Rightarrow$DL($P+3\lfloor n/2\rfloor+4$) and DL($P$)$\Rightarrow$HL($P^2$).
   - Route 19's entanglement of phased DL with quadric products (S0834) is unnecessary.
2. **Phased DL at multiplicity 2 and 3 (S1721, Proved).** The unit pieces form an exact 2-cover of a set $U$.
   - Bound: $\chi_R(f/\varpi)\le(3\lfloor n/2\rfloor+5)K+\beta(G)$, with $\beta$ the bipartization number of the cover graph. This is linear on bipartite covers and quadratic ($\le K^2/4$) always.
   - The linear form is equivalent to Question **S1725** (is $\chi_R(\mathbf 1_U)\le P(n)K$ for unions of exact 2-covers?).
   - A dense test: the dual-hyperoval cover (cover graph $K_K$) still has $\mathbf 1_U$ equal to $K-1$ flats.
3. **Bounded multiplicity kills relaxed depth (S1722, Proved).** Take any span with a stabilizer spanning set of multiplicity $\le\mu$. Then $L_V\subseteq L_S(V')$ with $\dim V'\le(4\lfloor n/2\rfloor+5)^\mu\#\{T:A_T\ne\emptyset\}\le((2n+5)(M+1))^\mu$.
   - Method: atom closure (S0825), plus inclusion-exclusion over at most $\mu$-fold intersections, plus products of ladders (S0822).
4. **Enlargement consequence (S1723, Proved).** S0828 holds with **exponent 0** and $C=3\mu$ on every span with a basis of multiplicity $\le\mu$.
   - This covers every rank-attaining decomposition of multiplicity $\le3$, all sign chains (S0983 is reproved up to $n$-factors) and S0666's spans with unbounded $a_{\max}$.
   - For a single target, only the deep web's multiplicity counts.
   - Any family refuting S0828 must have unbounded least multiplicity. Question **S1726**: is the exponent $\le C_0\log_2(2\mu)$?
5. **Layer corollary (S1724, Proved).** Multiplicity-$\mu$ decompositions of $\mathbf 1_{\Lambda_k}$ satisfy $((2n+5)(M+1))^\mu\ge c_k(n/\log n)^k$.
6. **S0991 at `4:0 x 4:0` (S1727): not decided.** $\rho_2\in[6,9]$ is unchanged.
   - Built: a complete symmetry-reduced SAT (343 flat orbits) with derivative pruning (Lemma E1). It reproduces $\rho_2(\text{`2:0 4:0'})=6$ in 64 s.
   - At 8 qubits, kissat needs more than 24 min per unsplit $R=6$ instance, and the pruned split ($9056$ cubes) needs about a day.
   - Next: an XOR-native solver, or a second symmetry level.
   - Restriction lower bounds were running at hand-back.
7. **Checks.** `scripts/r30_06_check.py` verifies B1, B3 and C1's atom and inclusion-exclusion identities exactly on random families and on the hyperoval covers.
8. **Harness deviations.**
   - Route 19's scripts are not on the box, and kissat is at `~/kissat-src/build/kissat`. I copied the needed pieces into `scripts/r30_06_lib.py`.
   - Some remote ssh commands used `sleep`, `grep` and `pkill`.
   - One rsync sent three r30_06 files at once.
