# 01 Syndrome splits and capture certificates

## Notation

- $v=|T\rangle^{\otimes n}$, $F=\cos^2\frac\pi8$, $\xi=1/F$.
- $f^*(d)$ is as in [[S42940]]. It is finite and nondecreasing ([[S42942]](1),(2)).
- A *stabilizer span* is a subspace spanned by stabilizer states.
- For a signed abelian Pauli group $A$ of rank $r$ with $-I\notin A$ and generators $a_1,\dots,a_r$, and for $\sigma\in\{\pm1\}^r$, let $P_\sigma=\prod_j\frac{I+\sigma_ja_j}2$. The $2^r$ projectors $P_\sigma$ are orthogonal and sum to $I$.

**Definition (certificate).** Let $W$ be a stabilizer span of dimension $d$ and $C\ge1$. A *$C$-certificate* for $W$ is one of the following.
- (a) *Frame.* A list $B$ of unit stabilizer states, each in $W$, spanning $W$, with $|B|/\lambda^+(G_B)\le d^C$. Here $\lambda^+$ is the least nonzero eigenvalue of the Gram matrix $G_B$.
- (b) *Hull.* A stabilizer code of dimension $2^D$ containing $W$, with $\xi^D\le d^C$.
- (c) *Split.* A group $A$ as above such that $\dim P_\sigma W<d$ for every $\sigma$, and $\sum_\sigma(\dim P_\sigma W)^C\le d^C$.

**Conjecture SYN_C (S43900 at $C=16$).** There is $d_0$ such that every stabilizer span of dimension $d\ge d_0$, on any number of qubits, has a $C$-certificate.

## Lemma 1 (syndrome images)

Let $W$ be a stabilizer span and $A$ a group as above. Then:
1. each $P_\sigma W$ is a stabilizer span;
2. $W\subseteq\bigoplus_\sigma P_\sigma W$, and the sum is orthogonal;
3. for every vector $u$, $\|P_Wu\|^2\le\sum_\sigma\|P_{P_\sigma W}u\|^2$.

*Proof.*
1. $P_\sigma=P_{H_\sigma}$ is the code projector of the signed group $H_\sigma=\langle\sigma_1a_1,\dots,\sigma_ra_r\rangle$. If $-I\in H_\sigma$, then $P_\sigma=0$. For a stabilizer state $s$, $P_\sigma s$ is $0$ or a nonzero multiple of a stabilizer state, because a product of Pauli projections is a Clifford times one code projector ([[S4554]](1)). Equivalently, apply the one-Pauli measurement rule once per generator. So if $W$ is spanned by stabilizer states $s_i$, then $P_\sigma W$ is spanned by the nonzero vectors $P_\sigma s_i$.
2. The ranges of the $P_\sigma$ are pairwise orthogonal, $P_\sigma W\subseteq\mathrm{range}\,P_\sigma$, and $w=\sum_\sigma P_\sigma w$ for every $w$.
3. Write $U=\bigoplus_\sigma P_\sigma W$. Then $W\subseteq U$ gives $P_W\preceq P_U=\sum_\sigma P_{P_\sigma W}$. $\square$

## Lemma 2 (frame and hull bounds; NORM-BASED)

Let $W$ be a stabilizer span of dimension $d$ with a $C$-certificate of type (a) or (b). Then $\|P_Wv\|^2\le d^CF^n$.

*Proof.*
- (a) Let $S:\mathbb C^B\to W$ be the synthesis map. Then $SS^*$ and $G_B=S^*S$ have the same nonzero eigenvalues, and $\mathrm{range}\,SS^*=W$, so $\|S^*w\|^2\ge\lambda^+\|w\|^2$ for $w\in W$. Take $w=P_Wv$. Since $b\in W$, $\langle b,w\rangle=\langle b,v\rangle$ for every $b\in B$. Hence $\lambda^+\|P_Wv\|^2\le\sum_{b\in B}|\langle b,v\rangle|^2\le|B|F^n$. The last step uses $|\langle b,v\rangle|^2=\|P_{H_b}v\|^2\le F^n$, which is [[S4550]] for the stabilizer group $H_b$ of $b$, of rank $n$.
- (b) The code $\mathcal C$ is the code space of a signed group of rank $\ell=n-D$, so $\|P_Wv\|^2\le\|P_{\mathcal C}v\|^2\le F^{n-D}=\xi^DF^n$ by [[S4550]]. (The deprecated [[S42040]] stated the same bound.) $\square$

## Theorem 3 (S43901)

1. If SYN_C holds, then $f^*(d)\le d^C$ for every $d\ge1$.
2. If IN-SPAN ([[S43822]]) holds with constants $A,C'$, then SYN_C holds for every $C>C'+1$.
3. Hence SYN_16 implies CAP_16 ([[S42941]]), and IN-SPAN with $C'<15$ implies CAP_16.

*Proof of (1).* Let $A_0=\max(1,\max_{d<d_0}f^*(d))$, which is finite by [[S42942]](1). We show $f^*(d)\le A_0d^C$ by induction on $d$.
- For $d<d_0$ this holds by the choice of $A_0$.
- Let $d\ge d_0$, let $W$ be a $d$-dimensional stabilizer span on $n$ qubits, and take a $C$-certificate.
  - Types (a) and (b) give $\|P_Wv\|^2\le d^CF^n\le A_0d^CF^n$ by Lemma 2.
  - For type (c), put $x_\sigma=\dim P_\sigma W<d$. By Lemma 1, $\|P_Wv\|^2\le\sum_\sigma\|P_{P_\sigma W}v\|^2$. Each $P_\sigma W$ is a stabilizer span of dimension $x_\sigma$, so its term is $0$ if $x_\sigma=0$ and at most $f^*(x_\sigma)F^n\le A_0x_\sigma^CF^n$ by induction otherwise. The sum is at most $A_0F^n\sum_\sigma x_\sigma^C\le A_0d^CF^n$.
- Taking the supremum over $n$ and $W$ gives $f^*(d)\le A_0d^C$.

Then [[S42942]](4) removes the constant: $f^*(d)\le d^C$.

*Proof of (2).* IN-SPAN gives a basis $B\subseteq W$ of $d$ unit stabilizer states with $\lambda_{\min}(G_B)\ge A^{-1}d^{-C'}$. Then $|B|/\lambda^+\le Ad^{C'+1}\le d^C$ once $d\ge d_0:=\lceil A^{1/(C-C'-1)}\rceil$, which is certificate (a).

*Proof of (3).* At $C=16$, (1) gives $f^*(d)\le d^{16}$, which is [[S42941]] with $A=1$. For the second claim, apply (2) with $C=16>C'+1$. $\square$

## Remarks

1. **One Pauli.** For $A=\langle g\rangle$, put $x_\pm=\dim P_\pm W=d-\dim(W\cap E_\mp(g))$, where $E_\pm(g)$ are the eigenspaces of $g$. If $\dim(W\cap E_\pm(g))\ge\alpha d$ for both signs, with $\alpha=1-2^{-1/C}$, then $x_\pm\le2^{-1/C}d$ and $x_+^C+x_-^C\le d^C$. At $C=16$, $\alpha=0.0424$: a *two-sided heavy Pauli* is a split certificate.
2. **Invariant spans.** If $gW=W$, then $W=(W\cap E_+)\oplus(W\cap E_-)$ and the split costs nothing: $x_++x_-=d$. If the span is not invariant, the terms that are not eigenstates of $g$ are counted in both halves. This duplication is the only loss.
3. **SYN_C against IN-SPAN.** SYN_C is weaker than IN-SPAN at matching degree (Theorem 3(2)). It also admits spans with no good frame, provided they have a hull of dimension $2^{O(\log d)}$ or a balanced split.
