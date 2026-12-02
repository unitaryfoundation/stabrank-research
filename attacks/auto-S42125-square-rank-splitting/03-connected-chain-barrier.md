# 03: the psi-chain - a connected list with no heavy Pauli and linear span extent (run 16)

Notes 01 and 02 reduce single-Pauli splitting to a heavy-Pauli statement at the non-leaf nodes: a cluster of
the close graph that is too large to be a leaf must have a Pauli fixing many of its states. Note 02 cites the
compressed chain $\Phi$ of [[S40641]] against it, but $\Phi$ is not a cluster: for independent $\ell$'s consecutive
$B_{k-1},B_k$ are orthogonal. Here is a list that is one cluster at every threshold below $2^{-1/2}$.

## Setting

Notation of [[S40641]]: $\psi_0=1$, $\psi_k(x)=\prod_{j\le k}i^{\ell_j(x)}$, $B_k=\psi_{k-1}(-i)^{\ell_k}$, $\Phi=(1,B_1,\dots,B_L)$,
with $\ell_j(x)\in\{0,1\}$ read as integers. Fix $L\ge2$, $n\ge9\log_2(2L)+14$ and $\ell_1,\dots,\ell_L$ as given by [[S42820]]:
$\Phi$ has properties (1)-(3) of [[S40641]] and $\xi(v)\le\frac43(L+1)\|v\|^2$ on $\mathrm{span}\,\Phi$. Put $\Psi=(\psi_0,\dots,\psi_L)$.
Each $\psi_k$ is a full-support $\mathbb Z_4$-quadratic phase, i.e. a stabilizer state (same reason as for $B_k$).

## Theorem (S42821)

(1) $\mathrm{span}\,\Psi=\mathrm{span}\,\Phi$ and $\Psi$ is linearly independent.
(2) $|\langle\psi_{k-1},\psi_k\rangle|=2^{-1/2}\|\psi_{k-1}\|\|\psi_k\|$ for $1\le k\le L$.
(3) Every non-identity Hermitian signed Pauli $g$ satisfies $g\psi=\pm\psi$ for at most $4n+1$ of the $\psi_k$.
(4) $\xi(v)\le\frac43(L+1)\|v\|^2$ for every $v\in\mathrm{span}\,\Psi$.

## Proof

Write $[\ell]$ for the indicator of $\ell(x)=1$. Then $i^{\ell}=1+(i-1)[\ell]$ and $(-i)^\ell=1+(-i-1)[\ell]$, so
$i^\ell=(1+i)-i(-i)^\ell$ (check at $\ell=0$: $1+i-i=1$; at $\ell=1$: $1+i-1=i$). Multiplying by $\psi_{k-1}$,
$$\psi_k=(1+i)\,\psi_{k-1}-i\,B_k\qquad(1\le k\le L).\tag{*}$$

(1) By induction on $k$, (*) gives $\psi_k\in\mathrm{span}(1,B_1,\dots,B_k)$, and conversely $B_k=-i\big((1+i)\psi_{k-1}-\psi_k\big)$
lies in $\mathrm{span}(\psi_0,\dots,\psi_k)$. So the two spans agree, and they have dimension $L+1$ by (1) of [[S40641]];
hence the $L+1$ vectors of $\Psi$ are independent.

(2) First, $\ell_k\ne0$: if $\ell_k=0$ then $B_k=\psi_{k-1}\in\mathrm{span}(1,B_1,\dots,B_{k-1})$ by (1), contradicting
independence of $\Phi$. All phases have modulus one, so $\|\psi\|^2=2^n$ and
$\langle\psi_{k-1},\psi_k\rangle/2^n=\mathbb E_x\,i^{\ell_k(x)}=\frac{1+i}2$, of modulus $2^{-1/2}$.

(3) For a full-support phase $\phi$ and $g=\theta X^aZ^b$, $g\phi=\pm\phi$ holds iff $\phi(x+a)\overline{\phi(x)}=c(-1)^{b\cdot x}$
for a constant $c$; this is the eigen-condition used for $\Phi$ in [[S40641]]. If $\ell\cdot a=0$ then $\ell(x+a)=\ell(x)$;
if $\ell\cdot a=1$ then $\ell(x+a)=1-\ell(x)$, so $i^{\ell(x+a)-\ell(x)}=i\,(-1)^{\ell(x)}$ and $(-i)^{\ell(x+a)-\ell(x)}=-i\,(-1)^{\ell(x)}$.
Hence, with $v_k(a)=\sum_{j\le k}(\ell_j\cdot a)\,\ell_j\in\mathbb F_2^n$ and constants $c,c'$,
$$\psi_k(x+a)\overline{\psi_k(x)}=c\,(-1)^{v_k(a)\cdot x},\qquad B_k(x+a)\overline{B_k(x)}=c'\,(-1)^{v_k(a)\cdot x}.$$
So for $k\ge1$, $\psi_k$ is a $\pm$-eigenvector of $g$ iff $v_k(a)=b$ iff $B_k$ is; and $\psi_0=1$ is the first entry of
$\Phi$ as well. The bijection $\psi_k\leftrightarrow k$-th entry of $\Phi$ preserves the set of states fixed by $g$, so
(3) of [[S40641]] gives the bound $4n+1$.

(4) is the extent bound of [[S42820]] on $\mathrm{span}\,\Phi=\mathrm{span}\,\Psi$. $\square$

## Consequence for splitting

Let $\epsilon\in(0,1)$ and $s=L+1=\lfloor n^{2-\epsilon}\rfloor$; for large $n$, $n\ge9\log_2(2L)+14$ holds. Then $\Psi$ is a list of
$s$ stabilizer states on $n$ qubits in the MESO rank regime such that:
- its close graph at any threshold $\eta<2^{-1/2}$ (in particular $\frac1{2t}$ of [[S2300]]) contains the path
  $\psi_0-\psi_1-\dots-\psi_L$, and so does that of every consecutive sublist; it is one cluster;
- no Pauli fixes more than $4n+1=O(s^{1/(2-\epsilon)})$ of its states. This is $o(s^{1-\gamma})$ for every
  $\gamma<\frac{1-\epsilon}{2-\epsilon}$, and below $n^{1+\delta}$ for every $\delta>0$ once $n$ is large, so the condition of
  note 02 (a Pauli fixing $m^{1+\delta}$ states at $m$ qubits) fails at the root;
- and still every $v$ in its span has $\xi(v)\le\frac43s\|v\|^2$.

So the step "a connected cluster of $r$ states on $m$ qubits has a Pauli fixing $\omega(m)$ of them", which
note 02 shows single-Pauli splitting needs to reach MESO, is false; and it fails on a list that MESO itself
does not care about (extent linear in $s$). A splitting proof of MESO must therefore certify such clusters as
leaves by a re-basis of the span (here (*) maps $\Psi$ to $\Phi$ and S42820 re-bases $\Phi$ to the $u_k$), not by
a Pauli or a code: by (3) any stabilizer code containing $q$ of the $\psi_k$ with $q>4n+1$ is the whole space.
