# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s45940

## Referee report on S45940

Verdict: Correct

Fresh-context referee, 2026-12-04. Read: the card, the proof `README.md#01-barrier`, the statements of S0001 and S44620, the card S45180, and S45860 as given in `attacks/auto-S44101-heavy-splits/README.md#01-sqrt-frames` (merging, Lemmas 2 and 3). The S45860 card file is not yet in the generated index of this worktree; I checked against its proof section, which is what item 2 and the Description cite.

### Checks

- **Hypotheses.** $t=\lceil2\log_2k\rceil\ge2$ for $k\ge2$, so $t\le m/2$ forces $m\ge4$; the hypothesis $m\ge3$ is implied (harmless). $k=2$: $t=2$, $m\ge4$. $k=3$: $2\log_23\approx3.17$, $t=4$, $m\ge8$. $t\le m$, so $t$-dimensional subspaces exist.
- **The states.** $Z(a)X(b)|U\rangle=\sum_{x\in U}(-1)^{a\cdot(x+b)}|x+b\rangle$. If $b\notin U$ the support $U+b$ is disjoint from $U$, so $|U\rangle$ is not an eigenstate. If $b\in U$ it is an eigenstate iff $x\mapsto a\cdot x$ is constant on $U$, i.e. $a\in U^\perp$. So the set of vectors of Paulis having $|U\rangle$ as eigenstate is exactly $U^\perp\times U$, of dimension $m$; this is $L_U$, and $X(b)$, $Z(a)$ commute there since $a\cdot b=0$. In particular $p=(a,b)\in L_U$ forces $b\in U$, and for $b=0$, $p\in L_U$ iff $a\in U^\perp$ iff $U\subseteq a^\perp$. $|U\rangle$ has support $U$, so distinct $U$ give distinct rays (and distinct Lagrangians).
- **Item 3.** $\Lambda_Z=\{(a,0)\}$, $L_U\cap\Lambda_Z=U^\perp\times\{0\}$ of dimension $m-t$, so $D=t$. Holds for every choice.
- **Item 2, distance.** $L_{U_i}\cap L_{U_j}=(U_i^\perp\cap U_j^\perp)\times(U_i\cap U_j)$, dimension $m-\dim(U_i+U_j)+\dim(U_i\cap U_j)\ge m-2t$. So $D=2t-2\dim(U_i\cap U_j)\le2t$.
- **Item 2, merge.** For Lagrangians, the left kernel of the pairing $L\times L'$ is $L\cap L'^{\perp}=L\cap L'$, so $a(L,L')=m-\dim(L\cap L')=D(L,L')$. For classes $Q\ni L$, $Q'\ni L'$, $K_Q\subseteq L$ and $K_{Q'}\subseteq L'$, and the pairing matrix of the subspaces is a submatrix, so $a(K_Q,K_{Q'})\le a(L,L')\le2t<T$. The rule of S45860 merges while some pair has $a<T$; the process is finite, and it cannot stop with two classes, so it ends with one. The same monotonicity applies to the S45180 scheme, whose classes carry isotropic $K$ contained in each member Lagrangian. $2t\le2(2\log_2k+1)=4\log_2k+2<10\log_2(2k)+12$, so $T=10\log_2(2k)+12$ qualifies.
- **Probabilities.** For a uniform $t$-subspace and fixed $b\ne0$, $\Pr[b\in U]=(2^t-1)/(2^m-1)$ (transitivity of $GL_m$ on nonzero vectors). $\le2^{t-m}$ since $2^m(2^t-1)\le2^t(2^m-1)\iff2^t\le2^m$; $\le2^{-t}$ since $2t\le m$. For $a\ne0$, $U^\perp$ is a uniform $(m-t)$-subspace, so $\Pr[a\in U^\perp]=(2^{m-t}-1)/(2^m-1)\le2^{-t}\iff2^m-2^t\le2^m-1$, true. $2^{-t}\le2^{-2\log_2k}=k^{-2}$.
- **$b\ne0$ versus $b=0$.** For $b\ne0$, $N(p)\le N'(b)=\#\{i:b\in U_i\}$, the bound uses only $b$ and is uniform in $a$. For $b=0$, $N(p)=N'(a)$. Values of $c$: $(2^m-1)+(2^m-1)=2^{m+1}-2<2^{m+1}$. Bounding all $N'(c)\le h-1$ bounds all $N(p)$, $p\ne0$.
- **Tail.** The $k$ indicators for fixed $c$ are independent (the $U_i$ are). $\Pr[N'(c)\ge h]\le\binom kh q^h$ (union over $h$-sets) with $q\le k^{-2}$; $\binom kh\le k^h$ gives $\le k^{-h}$; $h\ge(m+2)/\log_2k$ gives $k^{-h}\le2^{-(m+2)}$. If $h>k$ the probability is $0$ (e.g. $k=2,3$: $h\ge m+2>k$, item 1 is trivial). Total failure $\le(2^{m+1}-2)2^{-m-2}<\frac12$. Then $N(p)\le h-1<(m+2)/\log_2k$ since $h=\lceil x\rceil$ gives $h-1<x$.
- **Subspace count.** $\binom mt_2=\prod_{i=0}^{t-1}\frac{2^{m-i}-1}{2^{t-i}-1}$, and each factor is $\ge2^{m-t}$ (equivalent to $2^{m-t}\ge1$). So $\ge2^{t(m-t)}\ge2^{tm/2}$ as $t\le m/2$.
- **Distinctness.** $\Pr[U_i=U_j]\le2^{-tm/2}\le2^{-m\log_2k}=k^{-m}$. Union over $\binom k2\le k^2/2$ pairs: $\le k^{2-m}/2\le1/4$ for $m\ge3$, $k\ge2$ (and $m\ge4$ in fact). Both failure probabilities are below $\frac12$, so a good choice exists.
- **Description, sharpness.** Lemma 3's proof gives $|Q|>S/2\ge m/(2T)$, so "more than" is supported. Item 1 gives fewer than $(m+2)/\log_2k$. Ratio $2T(m+2)/(m\log_2k)\le3(10\log_2(2k)+12)/\log_2k\le96$ for $m\ge4$, $k\ge2$: sharp up to a constant, so "up to $O(\log k)$" is true but weak. No common vector once $k\ge(m+2)/\log_2k$: a common $p$ would lie in all $k$ Lagrangians, against item 1. Correct; the range $4\log_2k+2\lesssim m\le k\log_2k-2$ is nonempty for large $k$ (empty for $k=2$).
- **Description, fractions.** Fraction fixed $<(m+2)/(k\log_2k)$; with $k\ge m^{1+\epsilon}$ this is $O(k^{-\epsilon/(1+\epsilon)}/\log k)$, below any $1/\mathrm{polylog}(k)$ for large $k$. Correct as an asymptotic claim. See Optional 1 for the word "remove".
- **Description, thickening.** $2^t\le2^{2\log_2k+1}=2k^2$; the union of supports has at most $k\cdot2k^2=2k^3$ basis vectors, an orthonormal stabilizer frame containing every $y_i$ in its span (directly, and as S45420 with $L=1$, $d=t$). Correct.

### Issues

- **Optional 1 (title and Description wording).** "Pauli splits alone cannot remove a fraction of every list" and "no split that removes a fraction ... exists" go slightly beyond item 1. In S45860 Lemma 1(2), $|Y_\pm|\le|Y|-a_\mp$ is an inequality: distinct non-eigenstates can project to the same ray, which also shrinks a child. Item 1 bounds only the eigenstate count, i.e. exactly what S45860's counting uses, so the second sentence of the Description ("the counting of S45860 cannot be pushed ... by better choice of Paulis alone") is fully supported. Either say "the eigenstate count of a Pauli split" in the title and first sentence, or add the no-collision fact: if $\Pi_+y_i\propto\Pi_+y_j$ then both lie in one Lagrangian $M$ containing hyperplanes of $L_i$ and $L_j$, so $D(L_i,L_j)\le2$; here $D=2t-2\dim(U_i\cap U_j)$, so it suffices that $\dim(U_i\cap U_j)\le t-2$ for all $i\ne j$. For fixed $U_i$ at most $(2^t-1)(2^{m-t+1}-1)<2^{m+1}$ subspaces meet it in dimension $\ge t-1$, so this fails with probability $<k^2 2^{m-tm/2}$, small for $k\ge3$ (e.g. $\le9\cdot2^{-8}<0.04$ at $k=3$, $t=4$, $m\ge8$) but not for $k=2$ ($t=2$ gives the useless bound $4$).
- **Optional 2.** "Sharp up to a factor $O(\log k)$" can be strengthened to "up to a constant factor" (at most $96$), by the ratio computed above.
- **Optional 3.** "Pauli $P\ne\pm I$" should be read as Hermitian (or "with nonzero vector"): $\pm iI$ has every state as eigenstate. The proof file already states "vector $p\ne0$". The hypothesis $m\ge3$ is implied by $t\le m/2$.

### Summary

The proof establishes all three items, distinctness, and the existence claim exactly as stated, under the stated hypotheses; every inequality checks, including $k=2,3$, both cases of the union bound, the Gaussian binomial bound and the merge stopping rule. The Description's claims are supported, with one wording overreach about "removing" (Optional 1) and a sharpness claim that is weaker than what holds (Optional 2). No required fixes.
