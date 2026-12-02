# Referee report U2: prices.tex lines 407-608, and card S41564

Source: openai/math commit 3344da59991ed94f9ba711217b29c1d760badfa6, `prices.tex`.
Referee: independent, fresh context (agent for U2).

## 0. What is assumed (prices.tex 1-406, taken as given)

Read verbatim (browser pane, own tab). The unit uses only the following, each as stated:
- (A1) Lines 23-28: a spectral point $F$ on $J$ (over a field $k$, $|J|\ge2$) is monotone, $F(0)=0$, $F(1)=1$, multiplicative under $\otimes$, additive under $\oplus$. Same axioms as ledger card S41561 with $k=\mathbb C$.
- (A2) Line 48: $H(\Delta_S(q))=\delta(S)\log_2 q$; in particular $F(E_{ab}(R))=R^{d(a,b)}$ for every integer $R\ge1$.
- (A3) Line 21: $1\le T$ for nonzero $T$, so $F(T)\ge1$; lines 41-42 and 422-424: a wire with both ends at one party is a nonzero local vector, value $1$, price $0$.
- (A4) Lines 52-53: $d$ is a pseudometric. (2.2) (line 71) and its single-index form line 420: $F(T_A)\le q^{d(A,B)}F(T_B)$.
- (A5) (2.3), lines 119-131: an ordinary sum of tensors with the same output spaces is a restriction of a direct sum, so $F(\sum_iT_i)\le\sum_iF(T_i)$; in a spectral space, $H(\sum T_i)\le\max_iH(T_i)+\delta(S)\log_2\#\{i\}$.
- (A6) Lines 76-85 and 87-116: the definition of a spectral space; a spectral point on $J$ gives one on the metric quotient with all log prices retained.
- (A7) Sec 2.4 (152-164): completion and pointed ultralimits of spectral spaces are spectral spaces. Theorem 3.1(1) (293-295) and its infinite-space version (395-406): a point can be inserted at any prescribed split $\lambda_a+\lambda_b=d(a,b)$ with all old prices unchanged.

(A6), (A7) are used only for the existence part of Cor 3.4, not for (3.4). Lemmas 2.1 and 2.3 (closure, field change) are not used anywhere in the unit.

## 1. Exterior-algebra identity and level choice (lines 427-448)

Claim (435-437): $D_j(e_i\wedge v)=\delta_{ij}v-e_i\wedge D_jv$, hence $D_jL_i+L_iD_j=\delta_{ij}I$.
Check: in $D_j(v_1\wedge\cdots\wedge v_b)$ with $v_1=e_i$, the $a=1$ term is $(e_i)_jv=\delta_{ij}v$. For $a\ge2$ the vector $v_a$ sits in position $a-1$ of $v=v_2\wedge\cdots\wedge v_b$, so $(-1)^{a-1}=-(-1)^{a-2}$ and these terms add up to $-e_i\wedge D_jv$. Correct. All coefficients are $0,\pm1$ in the ordered subset basis, so the identity holds over $\mathbb Z$ and in every characteristic (line 439-440). Correct.

Degrees: $L_i:\bigwedge^b\to\bigwedge^{b+1}$ and $D_j:\bigwedge^{b+1}\to\bigwedge^b$, so $D_jL_i$ on $\bigwedge^b$ factors through dimension $R_+=\binom Q{b+1}$ and $L_iD_j$ through $R_-=\binom Q{b-1}$. This is what the wire dimensions in Lemma 3.2 use.

Ratios (448): $\binom Q{b+1}/\binom Qb=(Q-b)/(b+1)$ and $\binom Q{b-1}/\binom Qb=b/(Q-b+1)$. Correct.

Level choice (442-447), fixed $s\in[-1,1]$, $Q\to\infty$:
- $s\in(0,1]$, $b=\lfloor Q^{1-s}\rfloor$: $1\le b\le Q-1$ for large $Q$; $(Q-b)/(b+1)=Q^{s+o(1)}$ and $b/(Q-b+1)=Q^{-s+o(1)}$. At $s=1$, $b=1$: ratios $(Q-1)/2$ and $1/Q$, still $Q^{\pm1+o(1)}$. Correct.
- $s<0$: the level $b'=Q-\lfloor Q^{1+s}\rfloor$ gives $(Q-b')/(b'+1)=\lfloor Q^{1+s}\rfloor/(Q-\lfloor Q^{1+s}\rfloor+1)=Q^{s+o(1)}$ and $b'/(Q-b'+1)=Q^{-s+o(1)}$. Correct; at $s=-1$, $b'=Q-1$.
- $s=0$, $b=\lfloor Q/2\rfloor$: both ratios tend to $1$. Correct.
The $o(1)$ is for fixed $s$; only finitely many fixed values of $s$ are ever used (see Sec 3 below), so no uniformity is needed.

Verdict on item 1: correct.

## 2. Lemma 3.2 "One index" (450-492)

Claim: if $d(A,C)=ut$, $d(C,B)=(1-u)t$ with $t=d(A,B)$, $u\in[0,1]$, then $F(T_C)\le F(T_A)^{1-u}F(T_B)^u$ for nonzero $T$.

Trivial cases (456-458). $t=0$: (A4) gives $F(T_C)\le F(T_A)$ and $\le F(T_B)$, so $\le$ the geometric mean. $u=0$: $d(A,C)=0$ gives $F(T_C)\le F(T_A)$; $u=1$ symmetric. $q=1$: placement of a trivial index is irrelevant. Correct. In the main case $ut>0$ and $(1-u)t>0$, so $C\ne A,B$.

Identity (462-468). With $i$ at $C$, $\alpha$ at $A$, $\beta$ at $B$ and $T^n$ (marked copies grouped into one index of dimension $Q=q^n$; $F(T_C^{\otimes n})=F(T_C)^n$ by (A1)):
$\sum_j[(D_jL_i)+(L_iD_j)]_{\beta\alpha}T^n_{\ldots j\ldots}=\delta_{\beta\alpha}T^n_{\ldots i\ldots}$, which is $T_C^n\otimes E_{AB}(R)$. Correct.

Row 1 (475), $\sum_\gamma(D_j)_{\beta\gamma}(L_i)_{\gamma\alpha}$, $\gamma\in\bigwedge^{b+1}$. I checked an explicit restriction: start from $T_B^n\otimes E_{AC}(R)\otimes E_{CB}(R_+)$; the $A$-end of the first wire is $\alpha$; at $C$ apply the linear map on the two wire ends $e_{\alpha'}\otimes e_{\gamma'}\mapsto\sum_i(L_i)_{\gamma'\alpha'}e_i$ (output: the new index $i$); at $B$ apply $(e_j,e_\gamma)\mapsto\sum_\beta(D_j)_{\beta\gamma}e_\beta$. Each map is linear at one party, so row 1 $\le T_B^n\otimes E_{AC}(R)\otimes E_{CB}(R_+)$, value $\le F(T_B)^nR^{ut}R_+^{(1-u)t}$ by (A1), (A2).
Row 2 (476), $\sum_\gamma(L_i)_{\beta\gamma}(D_j)_{\gamma\alpha}$, $\gamma\in\bigwedge^{b-1}$: at $A$, $e_j\mapsto\sum_{\alpha,\gamma}(D_j)_{\gamma\alpha}e_\alpha\otimes e_\gamma$ on $T_A^n$; $\gamma$ travels on an $R_-$-wire to $C$; at $C$, $e_\gamma\mapsto\sum_{i,\beta}(L_i)_{\beta\gamma}e_i\otimes e_\beta$; $\beta$ travels on an $R$-wire to $B$. Value $\le F(T_A)^nR_-^{ut}R^{(1-u)t}$. Correct. (Only upper bounds on the three distances are used here; with the triangle inequality they are equalities anyway.)

Inequality (484-485). Subadditivity (A5) and $F(E_{AB}(R))=R^t$:
$F(T_C)^nR^t\le F(T_B)^nR^{ut}R_+^{(1-u)t}+F(T_A)^nR_-^{ut}R^{(1-u)t}$; dividing by $R^t$ gives exactly (484-485). Directions all correct.

Limit (487-491). By (A4) applied both ways, $|\log_q(F(T_A)/F(T_B))|\le t$, so $s\in[-1,1]$ (487). Choose $b=b(n)$ by (3.2) for this fixed $s$, $Q=q^n$: $(R_+/R)^{(1-u)t}=q^{n(1-u)t(s+o(1))}$, $(R_-/R)^{ut}=q^{-nut(s+o(1))}$. Then $F(T_C)\le2^{1/n}\max\{F(T_B)q^{(1-u)ts},F(T_A)q^{-uts}\}\,q^{o(1)}$. With $q^{ts}=F(T_A)/F(T_B)$ (both $\ge1$ by (A3)): $F(T_B)(F_A/F_B)^{1-u}=F_A^{1-u}F_B^u$ and $F_A(F_A/F_B)^{-u}=F_A^{1-u}F_B^u$. Letting $n\to\infty$ gives the claim. Correct; $u$ and $t$ are arbitrary reals, no dyadic restriction.

In log form: $\log F(T_C)\le(1-u)\log F(T_A)+u\log F(T_B)$, i.e. weight $u$ (the fraction travelled from $A$) on the far endpoint $B$, which is the marginal convention of Prop 3.3.

Verdict on item 2: correct.

## 3. Proposition 3.3 "Joint convexity of placement" (502-579)

Claim: $z_i=[a_i,b_i]_{t_i}$ for each marked index, $\mu$ any law on $\prod_i\{a_i,b_i\}$ with $\Pr(x_i=b_i)=t_i$; then $H(T;z)\le\mathbb E_\mu H(T;x)$. Any real $t_i\in[0,1]$.

Reductions (515-517). $T=0$ trivial. A mark with $d_i=0$ has $z_i,a_i,b_i$ at distance $0$, so by (2.2) its position does not matter: constant. Normalizing by the scale of the finite position set $S$ is (A6); if $\delta(S)=0$ all prices vanish. Alternatively, for a spectral point $F$ on a finite $J$ one can run the whole proof with $\log_2F$ directly (every ingredient is (A1)-(A5) on $J$). Correct.

Independent case (518-519). Lemma 3.2 with $C=z_1$, $A=a_1$, $B=b_1$, $u=t_1$ gives $H(T;z_1,z_2,\ldots)\le(1-t_1)H(T;a_1,z_2,\ldots)+t_1H(T;b_1,z_2,\ldots)$; iterate over the marks (each intermediate tensor is $T$ with a different placement, still nonzero). Gives the product-law mean. Correct.

Tree (524-558). I re-derived the children. Node tensor $U$ with mark $j$ (dimension $Q=q^n$, unchanged by splits), endpoints $a,b$, $d=d(a,b)>0$. Then $U\otimes E_{ab}(R)=V_1+V_2$ with $V_1=\sum_j(D_jL_i)_{\beta\alpha}U_{\ldots j\ldots}$, $V_2=\sum_j(L_iD_j)_{\beta\alpha}U_{\ldots j\ldots}$, $\alpha$ at $a$, $\beta$ at $b$, new mark $i$.
- Default implementations (541): with $i$ at $a$, apply at $a$ the map $e_j\mapsto\sum(D_jL_i)_{\beta'\alpha}e_i\otimes e_\alpha\otimes e_{\beta'}$ to $U(a)$ and send $\beta'$ along $E_{ab}(R)$; with $i$ at $b$ symmetrically. So each child's table is $\le(N_0,N_1)$ after subtracting $\tfrac dn\log_2R$.
- $V_1$, $i$ at $a$, alternative (542-544): $E_{ab}(R_+)$; at $a$, $e_{\gamma}\mapsto\sum_{i,\alpha}(L_i)_{\gamma\alpha}e_i\otimes e_\alpha$; at $b$, $(e_j,e_\gamma)\mapsto\sum_\beta(D_j)_{\beta\gamma}e_\beta$ on $U(b)$. Bound $N_1+\tfrac dn\log_2(R_+/R)$.
- $V_2$, $i$ at $b$, alternative (544-545): at $a$, $e_j\mapsto\sum(D_j)_{\gamma\alpha}e_\alpha\otimes e_\gamma$ on $U(a)$; $E_{ab}(R_-)$; at $b$, $e_\gamma\mapsto\sum(L_i)_{\beta\gamma}e_i\otimes e_\beta$. Bound $N_0+\tfrac dn\log_2(R_-/R)$.
With (3.2) at $Q=q^n$ and fixed $s=c/(d\log_2q)\in[-1,1]$: $\tfrac dn\log_2(R_\pm/R)=\pm c+o(1)$. This gives exactly the tables (554-555). Correct; the other marks' coordinates ride along unchanged in every implementation.

Parent bound ($\delta(S)=1$ after normalization). $H(U)+d\log_2R=H(V_1+V_2)\le\max_kH(V_k)+1$ by (A1), (A2), (A5), so (normalized) $H(U)/n\le\max_k[H(V_k)/n-\tfrac dn\log_2R]+\tfrac1n$. The subtracted wire is branch-specific ($l$ depends on the node), which is what "accumulated wire prices along its branch" (527, 572-573) means. Correct: the root bound is $\max$ over leaves of (leaf price minus its branch's wires) plus depth$/n$.

Differences (559-564). Child 1 difference $\min\{N_0,N_1+c\}-N_1=\min(D,c)$; child 2: $N_0-\min\{N_1,N_0-c\}=\max(D,c)$. With $c$ the midpoint of the range $[m,M]$ of $D$ (over all configurations of the other marks), the ranges become $[m,c]$ and $[c,M]$. Root range $\subseteq[-d\log_2q,d\log_2q]$ by (2.2), so $|c|\le d\log_2q$ always. Other marks $k$: if $f_1,f_2$ both have $k$-differences in $[m',M']$ then so does $\min(f_1,f_2)$ (since $\min(f_1(b_k)+\delta_1,f_2(b_k)+\delta_2)\in\min(f_1(b_k),f_2(b_k))+[m',M']$), and adding $c$ changes nothing. Correct.

Rates and the $o(1)$ (a point the text glosses). The values $c$ must not depend on $n$, since (3.2) is only for fixed $s$. This is satisfied if one runs the tree on nominal tables (the root table $H(T;x)$ is $n$-independent, and the child rules are applied without the $o(1)$), choosing $c$ from the nominal tables; $\min$ is $1$-Lipschitz, so the true bound is nominal plus a sum of finitely many $o(1)$ terms (the depth and the set of $s$-values are fixed for fixed $\epsilon$). The text's "These bounds may have an error $o(1)$" (528) and "For fixed $\epsilon$ the depth is fixed" (577) amount to this. Expository, not a gap.

Leaves (566-578). After $r\lceil\log_2(2d_{\max}\log_2q_{\max}/\epsilon)\rceil$ rounds (fixed for fixed $\epsilon$) each coordinate difference of a leaf table $N$ has range of width $\le\epsilon$. Telescoping from a corner, $|N-g|\le r\epsilon$ for an additive $g=c_0+\sum_if_i(x_i)$ (the bound $r\epsilon/2$ also works). $\mathbb E_{\otimes}g=\mathbb E_\mu g$ since both laws have the same marginals. Independent relocation (Lemma 3.2 iterated) on the leaf tensor, auxiliaries fixed at $a$'s and $b$'s (a zero leaf contributes $-\infty$ and is discarded, 558): leaf price at $z$ minus branch wires $\le\mathbb E_\otimes N+o(1)\le\mathbb E_\mu N+2r\epsilon+o(1)\le\mathbb E_\mu H(T;x)+2r\epsilon+o(1)$, the last step because tables only decrease along the tree (each child entry is a min of the parent's entries or equal to them). Combining with the parent bound: $H(T;z)=\tfrac1nH(T^{\otimes n};z)\le\mathbb E_\mu H(T;x)+2r\epsilon+\mathrm{depth}/n+o(1)$. Let $n\to\infty$, then $\epsilon\downarrow0$. Correct.

Directions, re-checked: the leaf uses Lemma 3.2 only in the direction "price at the interior point $\le$ mean of endpoint prices"; every alternative implementation gives an upper bound; all mins are of upper bounds. No step uses a lower bound on a price except $F\ge1$ for nonzero tensors.

Dyadic versus all $t$. Nothing in Lemma 3.2 or Prop 3.3 is dyadic: $u=t_i$ is any real in $[0,1]$, and the binomial levels realize any real $s\in[-1,1]$. Convexity at every $t\in[0,1]$ is proved before any limit in $t$; the only limits are $n\to\infty$ and $\epsilon\to0$.

Verdict on item 3: correct. One expository point: the $n$-independence of the chosen $c$ (equivalently of $s$) is implicit.

## 4. Corollary 3.4 and equation (3.4) (582-607)

Definition (582-583): $[a,b]_t$ is any point at distance $t\,d(a,b)$ from $a$ and $(1-t)d(a,b)$ from $b$.

(3.4) (588-591, proof 594-598). Take $T=E(2)$, a binary wire, with its two ends as the marks: end 1 with $(a_1,b_1,z_1)=(a,b,[a,b]_t)$, end 2 with $(a_2,b_2,z_2)=(c,e,[c,e]_t)$, $t_1=t_2=t$, and $\mu$ the synchronized law: $(a,c)$ with probability $1-t$, $(b,e)$ with probability $t$. Marginals are right. $H(E;z)=d([a,b]_t,[c,e]_t)$ and $\mathbb E_\mu H=(1-t)d(a,c)+t\,d(b,e)$ (a wire with coinciding ends has price $0$ by (A3), consistent with $d(a,a)=0$). Every $t\in[0,1]$. Holds in any spectral space where the two interval points exist; no completion or extension is used. Correct.

Uniqueness (598). Two points $p,p'$ both equal to $[a,b]_t$: (3.4) with $c=a$, $e=b$ gives $d(p,p')\le0$. In a spectral space (a metric space) $p=p'$; for a spectral point on $J$ this is distance $0$. Correct.

Existence part (598-604), using (A7) as given.
- Midpoints for all pairs: Theorem 3.1(1) with $\lambda_a=\lambda_b=d(a,b)/2$, in its infinite-space version, inserts one midpoint with all old prices unchanged. For an infinite (possibly uncountable) set of pairs the text says "successive extensions and their union". Read correctly this is a transfinite chain indexed by a well-order of the pairs, with unions at limit stages; a union of a chain of spectral spaces is a spectral space because a metric and all prices on a finite set are fixed at some stage and the axioms concern finite sets only. The text does not say "transfinite" explicitly; expository.
- Countably many rounds, union: every pair of the union lies in a finite round, so has a midpoint at the next round. Correct.
- Completion (A7). Midpoints in the completion: for $a_n\to a$, $b_n\to b$ with midpoints $m_n$, (3.4) at $t=\frac12$ in the pre-completion space gives $d(m_n,m_k)\le\frac12d(a_n,a_k)+\frac12d(b_n,b_k)$, so $(m_n)$ is Cauchy and its limit is a midpoint of $a,b$ by continuity of $d$. Correct.
- Iterated bisection: adjacent dyadic points of level $j$ are at distance $2^{-j}d(a,b)$; for dyadic $s<s'$ the chain gives $d(\gamma(s),\gamma(s'))\le(s'-s)d$, and $d(a,b)\le d(a,\gamma(s))+d(\gamma(s),\gamma(s'))+d(\gamma(s'),b)\le d(a,b)$ forces equality; the dyadic map is a scaled isometry and extends to $[0,1]$ by completeness. So the space is geodesic. Correct (standard).
- Unique geodesics: on the final complete space, which is a spectral space by (A7), (3.4) holds for every real $t$, so for each $t$ the point $[a,b]_t$ is unique and every geodesic from $a$ to $b$ equals $t\mapsto[a,b]_t$. Uniqueness is for all $t$, not only dyadic. Correct.
- Convexity along simultaneous geodesics (604-606): with all marks synchronized, $H(T;\gamma(t))\le(1-t)H(T;\gamma(0))+tH(T;\gamma(1))$; applied to subsegments (whose points are interval points of the subsegment's endpoints) this is convexity on all of $[0,1]$. Correct.

Verdict on item 4: correct. Expository points only (transfinite union not named).

## 5. Card S41564

Statement: $\phi$ a spectral point on a finite party set $P\ni a,b,x,y$; if $d_\phi(x,a)=d_\phi(x,b)=d_\phi(y,a)=d_\phi(y,b)=\frac12d_\phi(a,b)$ then $d_\phi(x,y)=0$.

Matching definitions. S41561 defines a spectral point on a finite $S$, $|S|\ge2$, over $\mathbb C$, with exactly the axioms of prices.tex 23-27 (field $k=\mathbb C$), and $d_\phi(a,b)=\log_2\phi(E_{ab})$ with $E_{ab}=E_{ab}(2)$, $d_\phi(a,a)=0$: this is $d$ of line 44, and the convention $d(a,a)=0$ agrees with (A3).

Interval points. The hypothesis says $x$ and $y$ are at distance $\frac12d(a,b)$ from $a$ and $(1-\frac12)d(a,b)$ from $b$: both are $[a,b]_{1/2}$ in the sense of line 582-583.

Applicability. Two routes, both valid.
(i) Direct: Lemma 3.2 is stated for a spectral point $F$ on a finite $J$ (line 414), and the proof of Prop 3.3 uses only (A1)-(A5) on $J$, which hold for $\phi$ with $\log_2\phi$ as price (the ordinary-sum bound with $\log_2$ of the number of terms, no normalization needed). Apply Prop 3.3 to $T=E(2)$ with ends at $x$ and $y$, both marks with endpoints $(a,b)$, $t=\frac12$, synchronized $\mu$: $d_\phi(x,y)\le\frac12\cdot0+\frac12\cdot0=0$, since a wire with both ends at $a$ (or at $b$) has value $1$. With $d_\phi\ge0$ (as $\phi(E)\ge1$), $d_\phi(x,y)=0$.
(ii) Via a spectral space: if $d_\phi(a,b)=0$ the conclusion is the triangle inequality, $d(x,y)\le d(x,a)+d(a,y)=0$. If $d_\phi(a,b)>0$, (A6) turns $\phi$ into a spectral space on the metric quotient of $P$ with all log prices retained, and (3.4) with $c=a$, $e=b$, $t=\frac12$ gives the same.
Repeated parties are harmless ($x=a$ forces $d(a,b)=0$; $x=y$ is trivial); Lemma 3.2 and Prop 3.3 explicitly allow coincident sites (lines 422-425, 481).

Field. The unit needs nothing about the field: the exterior identity is over $\mathbb Z$ (439-440), and the only external inputs are (A1)-(A5). Lemma 2.1 (algebraic closure) and Lemma 2.3 (field change) are not used for (3.4). $\mathbb C$ is more than enough.

Assumption on U1. The card rests on (A2), (A4), (A5) (and (A6) only for route (ii)); these are in the part checked by the other referee.

Side remark (not affecting the verdict). The card's Description sanity check is consistent: for a support functional with $d(u,v)=\theta_u+\theta_v$ ($u\ne v$) the hypotheses give $\theta_x+\theta_a=\theta_x+\theta_b=\frac12(\theta_a+\theta_b)$, so $\theta_a=\theta_b$ and $\theta_x=0$, likewise $\theta_y=0$, hence $d(x,y)=0$.

## Verdicts

Summary: every step of lines 407-608 follows; inequality directions in Lemma 3.2 and Prop 3.3 are right; convexity holds for every real $t\in[0,1]$ before any limit; the only limits are $n\to\infty$ then $\epsilon\to0$ with fixed depth. Expository points only: the $n$-independence of the split values $c$ (Prop 3.3, 548-552) and the transfinite union in Cor 3.4 (599-600) are left implicit.

Verdict U2: Correct
Verdict S41564 (given U1): Correct
