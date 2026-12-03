# auto-S45540-dual-reed-muller-low-weight

Agent B, run 54, opened 2026-12-03. Reserved ids S45540-S45579, above PR 168's block S45500-S45539.

## Card and why (exploratory)

- **Card.** S45540 (new, `stated`): Conj NW. There are $\gamma<1/2$ and, for each $K$, a constant $C_K$ with the following property. For all $n$ and $w\le Kn$, the dual Reed–Muller code $\mathrm{RM}(3,n)^\perp=\mathrm{RM}(n-4,n)$ has at most $C_K^w2^{\gamma wn}$ codewords of weight $w$.
- **Link to the goals (hypothesis).**
  - NW implies that random cubic phase states have stabilizer fidelity $F\le2^{-(1-o(1))n}$, by a moment method with a union bound over stabilizer states. That is $\beta=1$ in Q CUBF (S45460, PR 167, unmerged); the best proved value is $1/2$ (S45461, PR 167).
  - With S45342 (PR 164, unmerged), $\beta=1$ forces $C\ge4$ in BWX (S45100). The BWX route to EXT_3 (S43110) then survives only at $C=4$, and the route to S43105 only for $C\in[4,4.2635]$.
  - Neither link can be carded until PRs 164 and 167 merge, so this round cards NW, its consequence for random cubics, and the reduction between them.
- **Literature.**
  - Ben-Eliezer, Hod and Lovett (ECCC TR08-080, Comput. Complexity 2012) use the same moments: $\mathbb E\,\mathrm{bias}^t=\Pr[\sum e_{x_j}\in\mathrm{RM}(n,d)^\perp]$. Their split of the variables gives an unspecified $c_1$ in $|\mathrm{bias}|\le2^{-c_1n/d}$, and it cannot reach $2^{-n/2}$ for $d=3$.
  - Their Lemma 4: a set of $2^r$ points has degree-$d$ rank at least $\binom r{\le d}$.

## Method

1. **Reduction NW $\Rightarrow$ RCF1.**
   - Moment $2t$ with $t\approx n/(2\epsilon)$.
   - The sequences counted by $M_t$ split into an odd set, which is a codeword of weight $w\le2t$, plus pairs. So $M_t\le(2t)^t2^{tn}\sum_wN_w(2t)^{w/2}2^{-wn/2}$.
   - With NW, $M_t\le2(2t)^t2^{tn}$. A union bound over the $2^{n^2/2+O(n)}$ stabilizer states then gives $F\le2^{-(1-2\epsilon)n}$ w.h.p.
2. **Toward NW.**
   - Small-weight structure: flats, translates of codewords of lower order.
   - The affine span of a codeword: is $w\ge4D$?
   - Counting by span dimension works only for $w<n$, so a finer count of the points inside the span is needed.

## Log

- Run 54: claim opened. README first.
- Run 54: reduction NW $\Rightarrow$ RCF1 in `README.md#01-reduction`. Cards: S45540 (NW, stated), S45541 (RCF1, stated), S45542 (reduction, proved). Referee 02 launched.
- Run 54: referee 02 on S45542: Correct, but S45541 omits $\deg p\le3$ and is false as written ($p=c(1+x_1x_2x_3x_4)$ has $F\ge1/16$). Deprecated S45541 and S45542; corrected cards S45543 (RCF1, stated) and S45544 (reduction, proved). Remark 3 of `README.md#01-reduction` hedged as heuristic. Referee 03 launched on S45544.
- Run 54: referee 03 on S45544: Correct. S45544 refereed. Main merged, round folded, PR marked ready. NW itself stays open (two stalled lines in the attempts file).
- Next on NW (a new claim):
  - Is the affine span of a weight-$w$ 3-balanced set of dimension at most $w/4+O(1)$?
  - Then count the points inside the span by degree-2 structure, not by $2^D$ choices each. Counting by span dimension alone covers only $w<n$.

# 01-reduction

## 01 NW implies random cubic phase states have fidelity $2^{-(1-o(1))n}$

**Notation.**
- $\mathrm{ev}(x)\in\mathbb F_2^{\binom n{\le3}}$ is the vector of all monomials of degree $\le3$ at $x\in\mathbb F_2^n$.
- A set $S\subseteq\mathbb F_2^n$ is *3-balanced* if $\sum_{x\in S}\mathrm{ev}(x)=0$, that is, $\sum_{x\in S}f(x)=0$ for every $f$ of degree $\le3$. Equivalently, $1_S\in\mathrm{RM}(3,n)^\perp=\mathrm{RM}(n-4,n)$.
- $N_w(n)$ is the number of 3-balanced sets of size $w$ in $\mathbb F_2^n$, with $N_0=1$.
- **NW**: there is $\gamma<1/2$ and, for each $K\ge1$, a constant $C_K$, with $N_w(n)\le C_K^w2^{\gamma wn}$ for all $n\ge1$ and $1\le w\le Kn$.
- **RCF1** (card S45543): if $p$ has degree at most $3$ and its cubic coefficients $a_{ijk}$ are uniform and independent (the part of degree $\le2$ arbitrary), then for every $\epsilon>0$, $\Pr[F(u_p)>2^{-(1-\epsilon)n}]\to0$ as $n\to\infty$.
  - Here $F(v)=\max_s|\langle s,v\rangle|^2$ over stabilizer states, and $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$.

**Theorem.** NW implies RCF1.

*Step 0 (only the cubic part matters).* Changing $p$ by a polynomial $q'$ of degree $\le2$ multiplies $u_p$ by the diagonal Clifford $\mathrm{diag}((-1)^{q'})$, which permutes the stabilizer states. So $F(u_p)$ depends only on the cubic part, and we may take $p$ uniform in $\mathrm{RM}(3,n)$.

*Step 1 (small supports).* Let a stabilizer state $s$ have support $A=x_0+V$ with $d=\dim V$ and $|s(x)|=2^{-d/2}$ on $A$. Then $|\langle s,u_p\rangle|\le2^{d}\cdot2^{-d/2}2^{-n/2}$, so $|\langle s,u_p\rangle|^2\le2^{d-n}$. If $d\le\epsilon n$, this is at most $2^{-(1-\epsilon)n}$.

*Step 2 (moments for one state).* Write $s=2^{-d/2}g$ on $A$ with $|g|=1$, and $\Sigma_s=\sum_{x\in A}(-1)^{p(x)}\overline{g(x)}$, so that $|\langle s,u_p\rangle|^2=2^{-(n+d)}|\Sigma_s|^2$.
- Expanding, $|\Sigma_s|^{2t}=\sum_{x_1..x_t,y_1..y_t\in A}\prod_i\overline{g(x_i)}g(y_i)\,(-1)^{\sum_ip(x_i)+\sum_ip(y_i)}$.
- For uniform $p\in\mathrm{RM}(3,n)$, $\mathbb E_p(-1)^{\sum_jp(z_j)}$ is $1$ if $\sum_j\mathrm{ev}(z_j)=0$ and $0$ otherwise.
- Hence $\mathbb E_p|\Sigma_s|^{2t}\le M_t(A)$, the number of $(z_1,\dots,z_{2t})\in A^{2t}$ with $\sum_j\mathrm{ev}(z_j)=0$.
- **Reduction to $\mathbb F_2^d$.** Let $\phi:\mathbb F_2^d\to A$ be an affine bijection. Then $f\mapsto f\circ\phi$ maps the polynomials of degree $\le3$ on $\mathbb F_2^n$ onto those on $\mathbb F_2^d$. So $M_t(A)=M_t(d)$, the same count in $\mathbb F_2^d$.

*Step 3 (counting $M_t(d)$).* Fix a sequence counted by $M_t(d)$, and let $O$ be the set of values occurring an odd number of times.
- Then $\sum_j\mathrm{ev}(z_j)=\sum_{x\in O}\mathrm{ev}(x)$, so $O$ is 3-balanced of some even size $w\le2t$.
- **Encoding.** Record one position for each $x\in O$: at most $(2t)^w$ choices. In the other $2t-w$ positions every value occurs an even number of times, so they split into pairs of equal values. There are at most $(2t-w-1)!!\le(2t)^{t-w/2}$ pairings and $2^{d(t-w/2)}$ values on the pairs.
- So
$$M_t(d)\le(2t)^t2^{dt}\sum_{w\ \mathrm{even},\,0\le w\le2t}N_w(d)\,(2t)^{w/2}\,2^{-dw/2}.$$
- **Using NW.** If $2t\le Kd$, the $w$-th term is at most $q^w$ with $q=C_K\sqrt{2t}\,2^{-(1/2-\gamma)d}$. When $q\le1/2$, the sum is at most $1+\sum_{w\ge1}q^w\le2$, so $M_t(d)\le2(2t)^t2^{dt}$.

*Step 4 (parameters and union bound).* Fix $\epsilon\in(0,1/4)$, put $t=\lceil n/\epsilon\rceil$ and $K=3/\epsilon^2$. Let $s$ have $d>\epsilon n$.
- Then $2t\le2n/\epsilon+2\le Kd$ for large $n$, and $q\le C_K\sqrt{3n/\epsilon}\,2^{-(1/2-\gamma)\epsilon n}\le1/2$ for large $n$.
- Markov: $\Pr[|\Sigma_s|\ge2^{d/2+\epsilon n}]\le M_t(d)\,2^{-2t(d/2+\epsilon n)}\le2(2t)^t2^{-2t\epsilon n}\le2^{-2n^2+O(n\log n)}$, since $2t\epsilon n\ge2n^2$ and $(2t)^t=2^{O(n\log n)}$.
- There are at most $2^n\prod_{k=1}^n(2^k+1)\le2^{n^2/2+3n/2+2}$ stabilizer states.
- So with probability $1-2^{-3n^2/2+O(n\log n)}$, every $s$ with $d>\epsilon n$ has $|\Sigma_s|<2^{d/2+\epsilon n}$, that is, $|\langle s,u_p\rangle|^2<2^{-n+2\epsilon n}$.
- With Step 1, $F(u_p)\le2^{-(1-2\epsilon)n}$. Since $\epsilon$ is arbitrary, RCF1 follows. $\square$

**Remarks.**
- NW cannot hold with $\gamma<5/16$, because the affine 4-flats are 3-balanced and there are $\Theta(2^{5n})$ of them.
- The theorem needs NW only for weights $w\le Kn$, and only in each dimension $d\ge\epsilon n$.
- Heuristically (not proved), the bound of NW cannot hold for weights well beyond $n^2$: if a random set of size $w\gg n^2$ is 3-balanced with probability about $2^{-\binom n{\le3}}$, the count is about $2^{wn-\binom n{\le3}}/w!$, which exceeds $C^w2^{\gamma wn}$. This is why NW is stated only for $w\le Kn$.
