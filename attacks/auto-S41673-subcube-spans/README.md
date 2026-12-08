# auto-S41673-subcube-spans

Agent E, run 100, claim S41673 (SA_T) on spans of subcube states. Reserved ids S47140-S47179.

## 01 Claim

**Card.** [[S41673]] (Question SA_T): is $\mathrm{cap}_W(T^{\otimes n})=\|P_WT^{\otimes n}\|^2\le F^n\dim W$ for every stabilizer span $W$, with $F=\cos^2(\pi/8)$?

**Why this card, and what is new.** SA_T gives CAP_16 ([[S42948]]), and then [[S41800]] through CAP_poly and TE ([[S42945]], [[S42943]]). Every proof of SA_T on product spans so far certifies the kernel qubit by qubit ([[S41670]], [[S42043]]) or block by block ([[S42045]]). [[S42044]](1) shows that qubit-wise certificates exist only for one letter or five special pairs. They fail as soon as a qubit carries three letters, "unless lower-fidelity neighbours pay for it" ([[S42045]], Limits). The simplest three-letter class is the *subcube spans*: products of the letters $0,1,{+}$. Each such state is $\psi_Q=|Q|^{-1/2}\mathbf 1_Q$ for a subcube $Q$. These are the spans of [[S46340]] and [[S47064]].
- The letters $0,1$ have fidelity $\frac12<F$ with $T$. Each fixed coordinate therefore buys a factor $\theta=1/(2F)=2-\sqrt2\approx0.586$.
- [[S47064]] already gives capture at most $14dF^n$ for decision-tree block spans. General subcube spans, with overlapping cubes and non-tree partitions, are open.

**Method.**
1. Numerics: for subcube spans at $n\le12$, compute $\mathrm{cap}_W/(F^n\dim W)$, and the weighted ratio $\mathrm{cap}_W/(F^n\sum_i\theta^{f_i})$ with $f_i$ the number of fixed coordinates of $Q_i$. Search adversarially.
2. Look for a certificate that is not qubit-wise. Candidates: the decision-tree charging of [[S47064]], or an induction on the last qubit in which the $0/1$ branches pay with their factor $\theta$. That last idea is the cross term that stalled the product-span induction of S41673, now with slack.
3. Target theorem: SA_T, or a weighted form $\mathrm{cap}_W\le F^n\sum_i\theta^{f_i}$ (stronger than SA_T), for every span of subcube states.

**Mechanism to the goals.** A proof would extend SA_T to the first three-letter class and give a certificate type that is not qubit-wise. The goal needs SA_T (or CAP_poly) on entangled spans. A method that lets low-fidelity letters pay is what [[S42044]] says the sector method lacks.

## 02 Numerics, a reformulation, and mixed-tree frames (run 100, notes)

**Exact capture for product spans.** For words over $\{0,1,{+}\}$ the Gram matrix and the overlaps with $T^{\otimes n}$ are products of one-qubit numbers. So $\mathrm{cap}_W=t^*G^+t$ is exact at any $n$ (`subcube.py`, scratchpad).

**Adversary** (`grid.py`; $n\in\{8,12,16,24\}$, $R\le12$ words with $R<\xi^n$, eight restarts of 2500 letter flips, maximising $\mathrm{cap}_W/(F^n\,\mathrm{rank})$):
- The ratio $1$ occurs only for spans of rank $1$ (the top word $+^n$).
- Every span of rank at least $2$ stays at or below $0.62$. The best is $\{+^n,\ +\cdots0\cdots0\cdots+\}$ at $0.619$. At ranks $4$ to $9$ the maxima are $0.32$ to $0.47$.
- The prior adversary over entangled spans had best ratio $0.714$ (S41673 attempts). Subcube spans sit well inside SA_T.

**The weighted form is false.** I asked whether each fixed coordinate pays $\theta=1/(2F)=2-\sqrt2$, i.e. $\mathrm{cap}_W\le F^n\sum_i\theta^{f_i}$. An adversary at $n=16$, $R=6$ reaches $1.22$ times that bound, with SA ratio $0.064$. Low-fidelity letters do not pay at the single-word rate when several heavy words combine.

**Reformulation.** In the basis $\{T,T^\perp\}$ of each qubit, with $T^\perp=(|0\rangle-\omega|1\rangle)/\sqrt2$ and $\omega=e^{i\pi/4}$, the rescaled letters $u_a=|a\rangle/\langle T|a\rangle$ are $u_a=T+c_aT^\perp$, where $c_0=1$, $c_1=-1$ and $c_+=i\tau$ with $\tau=\sqrt2-1$. So $u_w$ has coefficient $\prod_{q\in S}c_{w_q}$ on $T^{S^c}\otimes(T^\perp)^{S}$, and
$$\frac1{\mathrm{cap}_W}=\min\Bigl\{\sum_{S\subseteq[n]}\Bigl|\sum_i\beta_i\prod_{q\in S}c_{w_{i,q}}\Bigr|^2:\ \sum_i\beta_i=1\Bigr\}.$$
SA_T says this minimum is at least $\xi^n/R$, with $\xi=1+\tau^2$. The kernel is $K_{ij}=\prod_q(1+\bar c_{w_{i,q}}c_{w_{j,q}})$. The simplest open case is the letter pair $\{0,{+}\}$, which is not one of the five certified pairs of [[S42044]].

**Mixed decision trees give frames.** Query coordinates adaptively, each in the $Z$ basis (children $0,1$) or the $X$ basis (children $+,-$). Two conditions make a tree valid:
- along every path a word reaches, all of the word's fixed coordinates are queried;
- a word reaches a child iff its letter is not orthogonal to the child's letter.

Then every word state lies in the span of the reached leaf states $|\ell\rangle\otimes|{+}\rangle^{\rm rest}$, which are orthonormal stabilizer states. Hence
$$\mathrm{cap}_W(T^{\otimes n})\le F^n\,\mathrm{cost}(\mathcal T),\qquad \mathrm{cost}=\sum_{\text{reached leaves}}\theta^{\#Z}\kappa^{\#-},\quad\kappa=\tfrac{1-F}F=3-2\sqrt2 .$$
Per word and per query, a matching query costs $\theta$ ($0/1$ at $Z$) or $1$ ($+$ at $X$), and a mismatched one costs $\xi$ in total over the two children.
- *All-$X$ trees* give the Fourier bound $\sum_{a\in\downarrow\{F_i\}}\kappa^{|a|}$, where $\downarrow\{F_i\}$ is the down-closure of the fixed sets. For $R$ words with one $0$ each this is $1+R\kappa$, better than SA_T.
- *All-$Z$ trees* are good for heavy words. For example, a word with $f=n/2$ fixed coordinates costs $(2\theta^2)^{n/2}=0.686^{n/2}$.

**Target.** $\mathrm{cost}^*(\mathcal W)\le AR^C$ for every family of $R$ words, which would give CAP_poly ([[S42940]]) on subcube spans. Compute $\mathrm{cost}^*$ exactly by dynamic programming over partial assignments in $\{0,1,+,-,*\}^n$, which is feasible at $n\le8$. A leaf is optimal once every live word has all its fixed coordinates queried. Then run an adversary on $\mathrm{cost}^*/R$.

## 03 Exact optimal tree cost (run 101, notes)

**DP** (`treecost.py`, scratchpad). Here $g(L,Q)$ is the optimal relative cost below a node with live words $L$ and queried set $Q$:
- $g=0$ if $L=\emptyset$;
- $g=1$ if every live word has all its fixed coordinates in $Q$;
- otherwise $g$ is the minimum over coordinates $q\notin Q$ fixed by some live word of $\theta\bigl(g(L_{0},Q+q)+g(L_{1},Q+q)\bigr)$ ($Z$) and $g(L,Q+q)+\kappa\,g(L_{\pm},Q+q)$ ($X$).

Here $L_0$ ($L_1$) holds the live words with letter $0$ or $+$ ($1$ or $+$) at $q$, and $L_\pm$ holds the words fixed at $q$. Then $\mathrm{cost}^*=g(\text{all},\emptyset)$ and $\mathrm{cap}_W\le F^n\mathrm{cost}^*$. Stopping at a valid leaf is optimal, since any further useful query multiplies by at least $1$.

**Adversary** (`treegrid.py`, maximising $\mathrm{cost}^*/R$ over distinct words, six restarts):

| $(n,R)$ | (6,6) | (7,5) | (7,8) | (8,6) | (8,10) | (9,8) |
|---|---|---|---|---|---|---|
| max $\mathrm{cost}^*/R$ | 0.347 | 0.414 | 0.316 | 0.384 | 0.268 | 0.323 |
| SA ratio of that family | 0.241 | 0.304 | 0.216 | 0.285 | 0.176 | 0.192 |

- On every family tested, the frame bound alone proves SA_T, with a margin of about $2.4$. The frame loses a factor of only $1.4$ to $1.7$ against the true capture.
- The worst absolute cost grows slowly: $2.07$ ($R=5$), $2.3$ ($R=6$), $2.53$ ($R=8$), $2.68$ ($R=10$). That is closer to $\sqrt R$ or $\log R$ than to $R$.

**Conjecture TREE.** Every family of $R$ distinct words over $\{0,1,+\}$ has a valid mixed tree of cost at most $R$. This would give SA_T on all subcube spans. A sublinear form, $\mathrm{cost}^*=O(\sqrt R)$, would make subcube spans capture far *less* than SA_T allows.

**Why a naive induction fails.** Take the bound $g(L,Q)\le|L|$, and let $a,b,c$ count the live words with $0$, $1$, $+$ at $q$.
- A $Z$ query keeps the bound iff $\theta(a+b)+\xi c\le a+b+c$, i.e. $c\le(1+\sqrt2)(a+b)$.
- An $X$ query costs up to $\xi(a+b)+c$ and never keeps the bound.

The potential $\sum_w\xi^{r_w}$, with $r_w$ the number of unqueried fixed coordinates, is never increased by an $X$ query. It reproduces the Fourier bound, and a $Z$ query helps exactly when $\sum_{+\text{ at }q}\xi^{r_w}\le\frac1{2\kappa}\sum_{\text{fixed at }q}\xi^{r_w}$. A proof needs a potential between $|L|$ and $\sum\xi^{r_w}$ that credits shared leaves.

**Next.** Read off the optimal trees of the worst families: which basis each query uses and where the cost sits. Test larger $R$ ($16$, $24$) for the growth of $\mathrm{cost}^*$. Then try to prove TREE, or $\mathrm{cost}^*\le AR^C$, with such a potential.

## 04 The $\{0,+\}$ case as a lattice problem (run 102, notes)

Take words over $\{0,+\}$ only. Word $i$ is $0$ on $F_i\subseteq[n]$ and $+$ elsewhere, with $f_i=|F_i|$ and the $F_i$ distinct. This is the simplest case not covered by the sector method.

**Exact form.** The one-qubit overlaps give $G_{ij}=2^{-|F_i\triangle F_j|/2}=2^{-(f_i+f_j)/2}M_{ij}$ with $M_{ij}=2^{|F_i\cap F_j|}$. Up to a common phase, $t_i=\big(\tfrac{1+\omega}2\big)^n\big(\tfrac{\sqrt2}{1+\omega}\big)^{f_i}$, and $\tfrac2{1+\omega}=1-i\tau$. Since $M$ is real,
$$\frac{\mathrm{cap}_W(T^n)}{F^n}=y^*M^{-1}y,\qquad y_i=(1+i\tau)^{f_i}.$$
Checks: $F_1=\{1\}$, $n=1$ gives $\mathrm{cap}=\tfrac12$; $F_1=\emptyset$ gives $\mathrm{cap}=F$.

**Lattice form.** Let $A_{iS}=1[S\subseteq F_i]$ for $S\subseteq[n]$, so $M=AA^{\mathsf T}$, and let $\ell(S)=(i\tau)^{|S|}$. Then $(A\ell)_i=\sum_{S\subseteq F_i}(i\tau)^{|S|}=(1+i\tau)^{f_i}=y_i$. The rows of $A$ are the indicators of the principal ideals $2^{F_i}$, which are independent for distinct $F_i$. Hence
$$\frac{\mathrm{cap}_W(T^n)}{F^n}=\big\|P_V\ell\big\|^2=\min\Big\{\sum_S|x_S|^2:\ \sum_{S\subseteq F_i}x_S=(1+i\tau)^{f_i}\ \forall i\Big\},\qquad V=\mathrm{span}\{1_{2^{F_i}}\}.$$
SA_T on this span says $\|P_V\ell\|^2\le R$. Taking $x_S=\ell(S)$ on the down-set $\downarrow\!\mathcal F$ and $0$ elsewhere is feasible and gives the Fourier bound $\sum_{S\in\downarrow\mathcal F}\kappa^{|S|}$, since $|\ell(S)|^2=\kappa^{|S|}$.

**Chains satisfy SA_T.** Let $F_1\subset F_2\subset\dots\subset F_R$, $d_k=f_k-f_{k-1}$. The differences $D_k=2^{F_k}\setminus2^{F_{k-1}}$ are disjoint, so the $1_{D_k}$ are an orthogonal basis of $V$. With $z=1+i\tau$, $|z|^2=1+\kappa=2\theta$:
$$\|P_V\ell\|^2=\theta^{f_1}+\sum_{k\ge2}\frac{|z^{f_k}-z^{f_{k-1}}|^2}{2^{f_k}-2^{f_{k-1}}}=\theta^{f_1}+\sum_{k\ge2}\theta^{f_{k-1}}\frac{|z^{d_k}-1|^2}{2^{d_k}-1}.$$
Here $\arg z=\pi/8$. The factor $|z^d-1|^2/(2^d-1)$ is $0.172,\ 0.239,\ 0.234,\ 0.192$ for $d=1,2,3,4$. For $d\ge5$ it is at most $(|z|^d+1)^2/(2^d-1)\le0.2$ and decreasing. So $\mathrm{cap}\le F^n\big(1+0.24(R-1)\big)\le F^nR$. A chain captures at most about a quarter of what SA_T allows.

**Peeling the last coordinate.** Split $\mathcal F=\mathcal A\cup\mathcal B$ by whether $n\in F$, and put $\mathcal B'=\{F\setminus\{n\}:F\in\mathcal B\}$. Write $\mathrm{cap}(\cdot)$ for $\|P_V\ell\|^2$ of a family on $[n-1]$. Cauchy–Schwarz on the two halves of the lattice, in two bases, gives:
- $X$-type: $\mathrm{cap}(\mathcal F)\le\mathrm{cap}(\mathcal A\cup\mathcal B')+\kappa\,\mathrm{cap}(\mathcal B')$.
- $Z$-type: $\mathrm{cap}(\mathcal F)\le\theta\big(\mathrm{cap}(\mathcal A\cup\mathcal B')+\mathrm{cap}(\mathcal A)\big)$.

These are exactly the $X$ and $Z$ steps of the tree DP of section 03, and iterating the $X$-type step alone reproduces the Fourier bound. Inducting on $\mathrm{cap}\le R$, with $a=|\mathcal A|$, $b=|\mathcal B|$, $m=|\mathcal A\cap\mathcal B'|$ (so $|\mathcal A\cup\mathcal B'|=a+b-m$):
- the $X$ step closes iff $\kappa b\le m$, i.e. enough words have a partner differing only at $n$;
- the $Z$ step closes iff $\theta(2a+b-m)\le a+b$, which holds when $a\le(1+\sqrt2)\,b$ and $m\ge0$.

The open case is a family where every coordinate in $\bigcup F_i$ has $a>(1+\sqrt2)b$ and $m<\kappa b$: each coordinate lies in fewer than $30\%$ of the sets, and few sets lose it into another set of the family. Averaging gives $\sum_if_i<0.3\,R\,|\bigcup F_i|$, so the sets are sparse relative to their union. The $f_i$ can still be large, so the Fourier bound, at most $\sum_i(1+\kappa)^{f_i}$, does not finish it alone. Nothing is proved for general families yet.

**Next.** Prove that some coordinate always closes one of the two steps, or find a potential that mixes them. Alternatively, bound $\|P_V\ell\|^2$ directly by the Möbius inversion of $y$ on the lattice generated by $\mathcal F$, which is exact for chains.

## 05 Adversaries on $\{0,+\}$ spans, tree families, and an affine law (run 103, notes)

Scripts `zp_adv.py`, `zp_weight.py`, `zp_w2.py`, `zp_inc.py` (scratchpad) use the lattice form of section 04. Exhaustive at $n\le4$, $R\le5$; hill climbing on set flips otherwise.

**Worst SA ratio** $\mathrm{cap}/(F^nR)$ over $\{0,+\}$ families:

| $(n,R)$ | (4,4) | (5,6) | (6,8) | (7,10) | (8,12) | (8,16) | (10,24) | (12,32) |
|---|---|---|---|---|---|---|---|---|
| ratio | 0.395 | 0.309 | 0.261 | 0.235 | 0.217 | 0.181 | 0.151 | 0.131 |

The extremal families are $\emptyset$, many singletons, and a few medium sets. At every extremal family some coordinate closes the $X$ or the $Z$ step of section 04, so the step conditions are not the obstruction there.

**Weighted forms fail.** Two candidate weights, both at most $R$:
- $\sum_F\kappa^{c(F)}\theta^{f-c(F)}$, with $c(F)=\#\{q\in F: F\setminus q\in\mathcal F\}$. This is exact on down-sets and on chains of step one. It fails already at $\{\emptyset,[4]\}$ (ratio $1.067$), and the adversary reaches $1.27$ at $R=12$.
- $w(F)=\min\big(\theta^f,\min_{G\subsetneq F}\theta^{|G|}g(f-|G|)\big)$, with $g(d)=|z^d-1|^2/(2^d-1)$ from the chain formula. Same failures.

The cause is that $g(d)>\theta^d$ for $d\ge3$. A long jump above a lower set costs more than the jump alone, because $\mathrm{Re}\,z^d<0$ there ($\arg z=\pi/8$). No per-set weight of this kind is additive.

**Tree families (proved, extends the chain bound).** Order $\mathcal F=(F_1,\dots,F_R)$ so that for each $k\ge2$ there is $j(k)<k$ with $F_{j(k)}\subseteq F_k$ and $F_k\cap F_i\subseteq F_{j(k)}$ for all $i<k$. Write $I_k=2^{F_k}$.
- Then $I_k\cap\bigcup_{i<k}I_i=I_{j(k)}$. Hence $1_{I_k}=1_{I_{j(k)}}+1_{D_k}$, where $D_k=I_k\setminus\bigcup_{i<k}I_i$ is disjoint from all earlier ideals.
- So $1_{I_1},1_{D_2},\dots,1_{D_R}$ have disjoint supports and form an orthogonal basis of $V$, and
$$\frac{\mathrm{cap}}{F^n}=\theta^{f_1}+\sum_{k\ge2}\frac{|z^{f_k}-z^{f_{j(k)}}|^2}{2^{f_k}-2^{f_{j(k)}}}=\theta^{f_1}+\sum_{k\ge2}\theta^{f_{j(k)}}g\big(f_k-f_{j(k)}\big)\le1+g^*(R-1).$$
- Here $g^*=\max_dg(d)=g(2)=(29-20\sqrt2)/3\approx0.2386$. The values are $g(1)=\kappa$, $g(2)$, $g(3)\approx0.234$, $g(4)\approx0.192$, and for $d\ge5$, $g(d)\le(|z|^d+1)^2/(2^d-1)\le0.2$, decreasing.
- This covers chains, $\{\emptyset\}\cup\{$pairwise disjoint sets$\}$, and every family that is a rooted tree under inclusion in which each set meets the earlier sets only inside its parent.
- The bound is attained: $\{\emptyset\}\cup\{R-1$ disjoint pairs$\}$ has $\mathrm{cap}=F^n(1+g(2)(R-1))$.

**Conjecture AFF (numerical).** Every $\{0,+\}$ family of $R$ distinct sets has $\mathrm{cap}\le F^n\big(1+g(2)(R-1)\big)$. This is stronger than SA_T, and it is tight by the family above. The adversary's maximum of $(\mathrm{cap}/F^n-1)/(R-1)$ is exactly $g(2)$ at $R=2$ and at $(n,R)=(16,8)$, and smaller elsewhere ($0.17$ to $0.21$).

**Increment forms.** Let $\mathrm{inc}(F)=\mathrm{cap}(\mathcal F)-\mathrm{cap}(\mathcal F\setminus F)$, in units of $F^n$.
- *For every $F$*, $\mathrm{inc}(F)\le1$ is false. Removing $\emptyset$ from $\emptyset$ plus a spread family costs up to $1.65$ ($n=12$, $R=12$). Capture is not submodular here.
- *For some $F$*: the adversary's $\max_{\mathcal F}\min_F\mathrm{inc}(F)$ is $0.2484$ (at $\{\{1\},\{2\},\{1,2\}\}$, exhaustive at $n\le4$), and $0.05$ to $0.16$ at $R\ge6$.
- So the following would prove SA_T on all $\{0,+\}$ spans by induction on $R$ (the base case is $\theta^f\le1$), with a factor-four slack in the data. **EXINC:** every family with $R\ge2$ has a member whose removal lowers $\mathrm{cap}/F^n$ by at most $1$.

**A route to EXINC.** Let $r=\ell-P_{V'}\ell$ for $V'$ the span without $F$, and let $D=I_F\setminus\bigcup_{G\ne F}I_G$. Extending the optimal $x'$ of $\mathcal F\setminus F$ by a constant on $D$ gives
$$\mathrm{inc}(F)\le\frac{|z^f-\langle P_{V'}\ell,1_{I_F}\rangle|^2}{|D|}.$$
It is enough to find $F$ with a large private part $D$, or with $\langle P_{V'}\ell,1_{I_F}\rangle$ close to $z^f$. Tree families are exactly the case where the private parts already give an orthogonal basis.

**Next (run 104).** Card the lattice form together with the tree-family theorem (Fourier bound, exact value on down-sets, $1+g(2)(R-1)$ on tree families, tight) as a proved partial result for S41673, and send it to a referee. Try EXINC with the private-part bound; if it does not close, state AFF and EXINC in the notes only.

## Log

- Run 100: claim opened. On subcube spans the SA ratio is at most $0.62$ at rank $\ge2$, and the weighted form is refuted. Rewrote capture in the $T/T^\perp$ basis, and showed that mixed $Z/X$ decision trees give orthonormal frames. Next: the cost DP and an adversary on $\mathrm{cost}^*/R$ (section 02). Held for run 101.
- Run 101: exact optimal tree cost by DP. The worst $\mathrm{cost}^*/R$ found is $0.414$ ($n\le9$, $R\le10$), so frames prove SA_T on every family tested. Stated Conjecture TREE ($\mathrm{cost}^*\le R$), and recorded why the naive induction fails (section 03). Held for run 102.
- Run 102: on $\{0,+\}$ words, capture is $F^n\|P_V\ell\|^2$, with $V$ spanned by principal ideals of the Boolean lattice and $\ell(S)=(i\tau)^{|S|}$. Chains satisfy SA_T with $\mathrm{cap}\le F^n(1+0.24(R-1))$. Peeling a coordinate gives the $X$ and $Z$ tree steps exactly; the general family is open (section 04). Held for run 103.
- Run 103: adversaries on $\{0,+\}$ spans. The worst SA ratio falls from $0.40$ ($R=4$) to $0.13$ ($R=32$). Per-set weighted bounds fail (up to $1.27$). Proved the tree-family formula, $\mathrm{cap}\le F^n(1+g(2)(R-1))$, tight. The data support Conjecture AFF with the same constant, and EXINC (some removal costs at most $1$) would give SA_T. Section 05. Held for run 104.
