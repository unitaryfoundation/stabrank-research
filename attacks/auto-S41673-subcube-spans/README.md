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

## Log

- Run 100: claim opened. On subcube spans the SA ratio is at most $0.62$ at rank $\ge2$, and the weighted form is refuted. Rewrote capture in the $T/T^\perp$ basis, and showed that mixed $Z/X$ decision trees give orthonormal frames. Next: the cost DP and an adversary on $\mathrm{cost}^*/R$ (section 02). Held for run 101.
- Run 101: exact optimal tree cost by DP. The worst $\mathrm{cost}^*/R$ found is $0.414$ ($n\le9$, $R\le10$), so frames prove SA_T on every family tested. Stated Conjecture TREE ($\mathrm{cost}^*\le R$), and recorded why the naive induction fails (section 03). Held for run 102.
