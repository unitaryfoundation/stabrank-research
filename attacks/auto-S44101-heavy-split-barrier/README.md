# auto-S44101-heavy-split-barrier

Agent E, run 76, 2026-12-04. Claim S44101 (Conj HF_qp). Ids reserved S45940-S45979.

## Card and why

S44101, chain S44102 -> S39565 -> S41811 -> S41800. S45860 (on main) gives frames of size $2^{O(\sqrt k\log k)}$. It splits lists by Paulis that fix many states, and the heavy-vector lemma (its Lemma 3) certifies more than $m/(2T)$ fixed states in a single-class list on $m$ logical qubits. HF_qp would follow from the same count if a fraction $1/\mathrm{polylog}(k)$ of the list were fixed at every split.

## Method

Decide whether fractional heavy splits exist. The plan is to construct random CSS lists near one Lagrangian: $k$ states, each the uniform superposition over a random $t$-dimensional subspace $U_i\le\mathbb F_2^m$, with $t=\lceil2\log_2k\rceil$. The steps:
- check that they form one class at the threshold of S45860;
- bound by a union bound the number of $U_i$ containing a given $b$, and the number contained in a given hyperplane $a^\perp$;
- conclude that no Pauli fixes $(m+2)/\log_2k$ of them.

That would be a barrier: Lemma 3 of S45860 is sharp up to a factor $O(\log k)$, and splits alone cannot give HF_qp. These lists lie within $t$ of $\langle Z_1,\dots,Z_m\rangle$, so thickening (S45420) frames them, and the open step is the dichotomy between splits and thickening.

## Log

- Run 76: claim opened; skeleton written.
- Run 76: barrier proved in `README.md#01-barrier`, carded as S45940 (refereed, Correct); referee report in `referees.md#02-referee-s45940`; attempt line in `ledger/attempts/S44101-2026-12-04-auto-s44101-heavy-split-barrier.md`.

## Result

S45940: $k$ random CSS states near $\langle Z_1,\dots,Z_m\rangle$ form one class at the threshold of S45860, yet no Pauli fixes $(m+2)/\log_2k$ of them. Lemma 3 of S45860 is sharp up to a constant factor, and no Pauli has a fraction of every single-class list as eigenstates. Referee: Correct, no required fixes; optional wording fixes applied. HF_qp needs a dichotomy between heavy splits and thickening (S45420).

# 01-barrier

## 01 - Heavy Pauli splits cannot remove a fraction of the list

**Theorem.** Let $m\ge3$ and $k\ge2$ be integers with $t:=\lceil2\log_2k\rceil\le m/2$. There are $k$ distinct unit stabilizer states $y_1,\dots,y_k$ on $m$ qubits such that:
1. every Pauli $P\ne\pm I$ has fewer than $(m+2)/\log_2k$ of the $y_i$ as eigenstates;
2. $D(L_{y_i},L_{y_j})\le2t$ for all $i,j$, so for every $T>2t$ the merge at threshold $T$ (as in S45180 and S45860) ends with one class; in particular this holds at the threshold $T=10\log_2(2k)+12$ of S45860;
3. $D(L_{y_i},\Lambda_Z)=t$ for every $i$, where $\Lambda_Z=\langle Z_1,\dots,Z_m\rangle$.

Notation as in S45860: $L_y\subset\mathbb F_2^{2m}$ is the Lagrangian of $y$ (S44620), $D(\Lambda,\Lambda')=m-\dim(\Lambda\cap\Lambda')$, and $a(K,K')$ is the rank of the symplectic pairing $K\times K'\to\mathbb F_2$. A Pauli $P\ne\pm I$ with vector $p\ne0$ has $y$ as an eigenstate iff $p\in L_y$.

### Construction

Write $Z(a)X(b)$ for the Pauli with vector $(a,b)\in\mathbb F_2^m\times\mathbb F_2^m$; $Z(a)$ and $X(b)$ commute iff $a\cdot b=0$. For a $t$-dimensional subspace $U\le\mathbb F_2^m$ let
$$|U\rangle=2^{-t/2}\sum_{x\in U}|x\rangle .$$
It is fixed by $X(b)$ for $b\in U$ and by $Z(a)$ for $a\in U^\perp$. These $m$ independent commuting Paulis generate its stabilizer group, so $|U\rangle$ is a unit stabilizer state with
$$L_U=Z(U^\perp)\oplus X(U)=\{(a,b):a\in U^\perp,\ b\in U\}.$$
Choose $U_1,\dots,U_k$ independently and uniformly among the $t$-dimensional subspaces of $\mathbb F_2^m$, and put $y_i=|U_i\rangle$.

**Item 3** holds for every choice: $L_{U}\cap\Lambda_Z=Z(U^\perp)$ has dimension $m-t$.

**Item 2** holds for every choice. $L_{U_i}\cap L_{U_j}\supseteq Z(U_i^\perp\cap U_j^\perp)$, which has dimension at least $m-2t$, so $D\le2t$. For two Lagrangians $a(L,L')=m-\dim(L\cap L'^\perp)=m-\dim(L\cap L')=D(L,L')$. Pairing rank does not increase when either space shrinks, since the pairing matrix restricts to a submatrix. Now suppose the merge ended with two classes $Q\ne Q'$, and take $L\in Q$, $L'\in Q'$. Then $a(K_Q,K_{Q'})\le a(L,L')\le2t<T$, contradicting the stopping rule. Finally $2t\le4\log_2k+2<10\log_2(2k)+12$.

### Item 1: a union bound

For $p=(a,b)\ne0$ let $N(p)=\#\{i:p\in L_{U_i}\}$.
- If $b\ne0$, then $p\in L_{U_i}$ forces $b\in U_i$, and $\Pr[b\in U_i]=\frac{2^t-1}{2^m-1}\le2^{t-m}\le2^{-t}$ (using $t\le m/2$).
- If $b=0$, then $a\ne0$ and $p\in L_{U_i}$ iff $U_i\subseteq a^\perp$, with $\Pr=\frac{2^{m-t}-1}{2^m-1}\le2^{-t}$.

In both cases $N(p)\le N'(c)$, where $c=b$ or $c=a$ and $N'(c)$ counts the $i$ with $b\in U_i$, respectively $U_i\subseteq a^\perp$. Each $N'(c)$ is a sum of $k$ independent indicators of probability at most $2^{-t}\le k^{-2}$. Let $h=\lceil(m+2)/\log_2k\rceil$. Then
$$\Pr[N'(c)\ge h]\le\binom kh k^{-2h}\le k^{-h}\le2^{-m-2},$$
and there are fewer than $2\cdot2^m$ values of $c$ in the two cases together. So with probability more than $1/2$, every $p\ne0$ has $N(p)\le h-1<(m+2)/\log_2k$.

**Distinctness.** There are at least $2^{t(m-t)}\ge2^{tm/2}$ subspaces of dimension $t$, so $\Pr[U_i=U_j\text{ for some }i<j]\le\binom k2 2^{-tm/2}\le\frac{k^2}{2}k^{-m}<\frac12$ for $m\ge3$. (Distinct subspaces give distinct states.)

With positive probability both events hold, and a choice with both proves the theorem. $\square$

### What it says

- Lemma 3 of S45860 certifies more than $m/(2T)$ eigenstates, with $T=10\log_2(2k)+12$, in every single-class list without a common vector. These lists show that the guarantee is sharp up to a constant factor: the ratio $2T(m+2)/(m\log_2k)$ is at most $96$ for $m\ge4$, $k\ge2$ (referee report, Optional 2). They are single-class lists, and they have no common vector as soon as $k\ge(m+2)/\log_2k$ (a common vector would be fixed by all $k$).
- For $k\ge m^{1+\epsilon}$ no Pauli fixes even a fraction $1/\mathrm{polylog}(k)$ of the list. The counting of S45860 uses only the eigenstates of the splitting Pauli, so it can not be the whole proof of HF_qp (S44101): no Pauli is guaranteed to have a fraction of every single-class list as eigenstates. (Children can also shrink when distinct non-eigenstates project to one ray; item 1 does not exclude that.)
- By item 3 these lists are within distance $t$ of one Lagrangian, so S45420 gives them frames of at most $k2^t\le2k^3$ orthonormal states. The barrier is against the method, not against HF_qp. It locates the next step: a dichotomy in which a list without fractional heavy splits must be close to a smaller family of Lagrangians, so that thickening applies.
