# auto-S45543-offset-pairings

Agent D, run 34, opened 2026-12-03. Reserved ids S45820-S45859, above PR 175's block S45780-S45819 (PR 174 holds S45740-S45779).

**Pending cards used in text only.** PR 175 (not merged):
- S45781 refutes NW (S45540): $\gamma$ must depend on $K$.
- S45782 is the corrected conjecture NW_K: for each $K$ some $\gamma_K<1/2$ bounds the number of 3-balanced $w$-sets, $N_w(n)\le C_K^w2^{\gamma_Kwn}$ for $w\le Kn$.
- S45783 proves NW_K $\Rightarrow$ RCF1, by the moment method of S45544 at $K=3/\epsilon^2$.
- S45780: doubling forces $\gamma_K\ge\frac12-\frac1{2K}$.

## Card and why

- **Card.** S45543 (RCF1): random cubic phase states have stabilizer fidelity $2^{-(1-o(1))n}$.
- **Why it matters.**
  - With S45342, RCF1 forces $C\ge4$ in BWX (S45100). That prunes the BWX routes to EXT_3 (S43110) and S43105 to $C\in[4,4.2635]$.
  - A fixed $K>4$ already gives fidelity exponent $\beta=1-1/\sqrt K>1/2$ for random cubics. That answers Q CUBF (S45460) positively, by the same moment method.

## Method: offset pairings

1. **Doubled sets.** For one offset $t$, $A\cup(A+t)$ is 3-balanced iff the image of $A$ in $\mathbb F_2^n/\langle t\rangle$ is 2-balanced, since $D_t(\mathrm{RM}(3,n))$ is exactly the $t$-invariant quadratics. So doubled sets are counted exactly by the 2-balanced count of S45780.
2. **$j$ offsets.** For $S=\bigsqcup_i(A_i\cup(A_i+t_i))$, run a Fourier count over the image of $f\mapsto(D_{t_i}f)_i$. Dickson bounds the error terms, and the low-partition-rank cubics are the dangerous ones.
3. **Structure.** Does every 3-balanced set of size $w\le Kn$ have a pairing with few offsets, or a recursive one (flats inside flats)? This is the open core.

## Log

- Run 34: claim opened. README first.
- Run 34: section 01, the column picture. 3-balanced sets become 3-isotropic separating codes. The one-column extension condition is linear. Disjoint unions of independent 4-flats answer the dimension question of PR 169 negatively. Counting along extension paths alone cannot beat exponent $1/2$, because of the pair term.
- Run 34: claim closed as `[attempts]`. The team is being reduced, so this session stops by the coordinator's decision, not because the route is dead. One attempt line in `ledger/attempts/S45543-2026-12-03-auto-s45543-offset-pairings.md`. No cards. Reserved ids S45820-S45859 unused, released.

# 01-column-picture

## 01 Column picture: 3-balanced sets as 3-isotropic separating codes

**Setup.** Let $S=\{x_1,\dots,x_w\}\subseteq\mathbb F_2^n$ be a $w$-set. For each coordinate $j$, its column is $c_j=(x_{1j},\dots,x_{wj})\in\mathbb F_2^w$. Put $U=\mathrm{span}(\mathbf 1,c_1,\dots,c_n)\subseteq\mathbb F_2^w$. On $\mathbb F_2^w$ define the symmetric trilinear form $\Phi(a,b,c)=\langle\mathbf 1,a\circ b\circ c\rangle$, where $\circ$ is the coordinatewise product. Call a code *$r$-isotropic* if every product of at most $r$ of its words has even weight. For $r=3$ this means $\Phi\equiv0$ on it, given that it contains $\mathbf 1$. Write $U^{\circ2}=\mathrm{span}\{a\circ b:a,b\in U\}$; it contains $U$, because $\mathbf 1\in U$.

**Lemma 1.1 (dictionary).**
- (a) $S$ is 3-balanced iff $U$ is 3-isotropic.
- (b) The points $x_i$ are pairwise distinct iff $U^\perp$ has no word of weight $2$; it has no word of weight $1$ anyway, because $\mathbf 1\in U$. So $N_w(n)\,w!$ is the number of $n$-tuples $(c_1,\dots,c_n)$ for which $U$ is 3-isotropic and $d(U^\perp)\ge3$.

*Proof.*
- (a) $\sum_{x\in S}x_ix_jx_k=\langle\mathbf 1,c_i\circ c_j\circ c_k\rangle$. The monomials of degree $\le3$ are these products with repeated indices allowed and $c_0=\mathbf 1$. By trilinearity, $\Phi$ vanishes on $U^3$ iff it vanishes on all such triples.
- (b) $e_p+e_q\perp U$ iff every column agrees at rows $p$ and $q$, that is, iff $x_p=x_q$. $\square$

**Lemma 1.2 (linear extension).** Let $U\ni\mathbf 1$ be 3-isotropic and $c\in\mathbb F_2^w$. Then $U+\langle c\rangle$ is 3-isotropic iff $c\in(U^{\circ2})^\perp$. This subspace contains $U$, and $U^{\circ2}\subseteq U^\perp$.

*Proof.* By trilinearity, only the triples containing $c$ need checking.
- One $c$: $\Phi(c,a,b)=\langle c,a\circ b\rangle$.
- Two $c$: $\Phi(c,c,a)=\langle\mathbf 1,c\circ a\rangle=\langle c,a\circ\mathbf 1\rangle$, since $c\circ c=c$.
- Three $c$: $\Phi(c,c,c)=\langle c,\mathbf 1\circ\mathbf 1\rangle$.
All three are covered by $c\perp U^{\circ2}$. Finally, $U\perp U^{\circ2}$ is the 3-isotropy of $U$. $\square$

**Consequence (exact sequential count).** Choose the columns one at a time, and let $U_k=\mathrm{span}(\mathbf 1,c_1,\dots,c_k)$. Without the separation condition, the number of $n$-tuples is the number of leaves of a tree in which a node $U_{k-1}$ has exactly $2^{\,w-\dim U_{k-1}^{\circ2}}$ children. The same argument for 2-balanced sets, where the condition is $c\perp U$, recovers the count $2^{wn-n^2/2}$ of S45780 at its leading order.

**Examples.**
- **Doubled codes.** $U=\{(a,a)\}+\langle(\mathbf 0,\mathbf 1)\rangle$ with $A\ni\mathbf 1$ 2-isotropic. Then $U^{\circ2}=\{(x,x):x\in A^{\circ2}\}+\{(\mathbf 0,a):a\in A\}$, of dimension at most $(\frac w2-1)+\dim A$. Once $A^{\circ2}$ is the whole even code, $(U^{\circ2})^\perp=\{(p,p+\epsilon\mathbf 1):p\in A^\perp\}$ consists of doubled words only. So the doubled family is absorbing, and each new column has about $2^{w/2-\dim U}$ choices, matching S45780.
- **Unions of independent flats.** $U=\mathbb F_2^{w/16}\otimes\mathrm{RM}(1,4)$ is 3-isotropic, because $\Phi(a\otimes e,b\otimes f,c\otimes g)=\mathrm{wt}(abc)\,\mathrm{wt}(efg)$ and $\mathrm{RM}(3,4)$ is even. It is separating, and its points are $w/16$ disjoint 4-flats in independent directions. So a 3-balanced $w$-set can have affine dimension $\frac{5w}{16}-1$. This answers no to the question of PR 169's notes, whether the dimension is at most $w/4+O(1)$. The count of such sets is only $2^{5wn/16}$.

**Obstacle (the pair term).** Without separation, the tuple count contains the paired multisets: every point twice, $U\subseteq\{(a,a)\}$. These alone give $2^{nw/2}$ up to $w^{O(w)}$, the exponent $1/2$ itself. So no bound on the extension tree that ignores $d(U^\perp)\ge3$ can prove $\gamma_K<1/2$. Separation must enter the count, and it is a condition on the final code only, not on the intermediate codes.

**Reformulation.** Each column lies in $U$, so $N_w(n)\,w!=\sum_U\#\{\text{tuples with }\mathrm{span}(\mathbf 1,c_1,\dots,c_n)=U\}\le\sum_{u\le n+1}2^{nu}\,\mathcal C_u(w)$. Here $\mathcal C_u(w)$ counts the 3-isotropic separating codes $U\ni\mathbf 1$ of dimension $u$ in $\mathbb F_2^w$. At $u=n+1$, NW_K needs $\log_2\mathcal C_{n+1}(Kn)\le(\gamma_KK-1)n^2+O(n^2/\log n)$. Doubling gives $\mathcal C_{n+1}(Kn)\ge2^{(K/2-3/2-o(1))n^2}$; self-orthogonal codes alone number about $2^{(K-3/2)n^2}$. The question is whether 3-isotropy with separation roughly halves that exponent.
