# auto-S44540-subcube-lists

Agent E, run 83, claim S44540 (IN-FID). Reserved ids S46340-S46379 (S46300-S46339 belong to PR 188).

## 01 Setting

Product lists whose letters on every qubit lie in $\{|0\rangle,|1\rangle,|{+}\rangle\}$. The state with letter $|{+}\rangle$ on $P\subseteq[n]$ and $|x_q\rangle$ on $q\notin P$ is $2^{-|P|/2}\mathbf 1_Q$, the normalised indicator of the subcube $Q=\{y:y_q=x_q\ (q\notin P)\}$. So these lists are lists of subcubes, and their spans are spans of subcube indicators.

## 02 Three missing points

This section proves card S46340: IN-FID ([[S44540]]) and IN-SPAN ([[S43822]]) have negative answers, already on product lists with letters $|0\rangle,|1\rangle,|{+}\rangle$.

**Construction.** Let $n\ge2$, write $x=(x_1,\dots,x_n)\in\mathbb F_2^n$ and $e_i$ for the unit vectors. Define the subcubes
- $A_i=\{x:x_1=\dots=x_{i-1}=0,\ x_i=1\}$ for $3\le i\le n$ ($n-2$ pieces);
- $B_j=\{x:x_1=1,\ x_2=\dots=x_{j-1}=0,\ x_j=1\}$ for $2\le j\le n$ ($n-1$ pieces);
- $C_j=\{x:x_1=0,\ x_2=1,\ x_3=\dots=x_{j-1}=0,\ x_j=1\}$ for $3\le j\le n$ ($n-2$ pieces).

Call these $3n-5$ subcubes the pieces. For a subcube $Q$ let $\psi_Q=|Q|^{-1/2}\mathbf 1_Q$. It is the product state with letter $|{+}\rangle$ on the free coordinates of $Q$ and $|a\rangle$ on a coordinate fixed to $a$. The list is $L=(\psi_{\mathbb F_2^n})\cup(\psi_P)_{P\text{ a piece}}$. It has $k=3n-4$ states, pairwise distinct because their supports are. Let $W=\mathrm{span}\,L$.

**Lemma 1.** The pieces are pairwise disjoint, and their union is $\mathbb F_2^n\setminus\{0,e_1,e_2\}$.

*Proof.* $A$-pieces have $x_1=x_2=0$, $B$-pieces have $x_1=1$, and $C$-pieces have $x_1=0,x_2=1$, so pieces of different families are disjoint. Within a family, the piece is determined by the least index $\ge3$ (for $A$, $C$) or $\ge2$ (for $B$) of a coordinate equal to $1$, so pieces of one family are disjoint too. Let $x\notin\{0,e_1,e_2\}$.
- If $x_1=x_2=0$, then $x\ne0$. With $i\ge3$ the least index such that $x_i=1$, $x\in A_i$.
- If $x_1=1$, then $x\ne e_1$. With $j\ge2$ the least index such that $x_j=1$, $x\in B_j$.
- If $x_1=0$ and $x_2=1$, then $x\ne e_2$. With $j\ge3$ the least index such that $x_j=1$, $x\in C_j$.

Finally $0,e_1,e_2$ lie in no piece.
- $0$ has no coordinate equal to $1$, and every piece requires one.
- $e_1$ has $x_1=1$, so only a $B$-piece could contain it, but every $B_j$ requires $x_j=1$ for some $j\ge2$.
- $e_2$ has $x_1=0,x_2=1$, so only a $C$-piece could contain it, but every $C_j$ requires $x_j=1$ for some $j\ge3$. $\square$

**Lemma 2.** Let $g=\mathbf 1_{\{0,e_1,e_2\}}$ and $u=g/\sqrt3$. Then $W=\mathrm{span}\{\mathbf 1_P\}\oplus\mathbb Cg$, an orthogonal sum. Every stabilizer state $s\in W$ with $\langle s|u\rangle\ne0$ has support $\mathbb F_2^n$, and then $|\langle s|u\rangle|^2=3\cdot2^{-n}$.

*Proof.*
- By Lemma 1, $\mathbf 1_{\mathbb F_2^n}=\sum_P\mathbf 1_P+g$, so $g\in W$ and $W=\mathrm{span}\{\mathbf 1_P\}+\mathbb Cg$. The sum is orthogonal because $g$ is supported off the pieces.
- Write $s=\sum_Pc_P\mathbf 1_P+cg$. Then $\langle u|s\rangle=\sqrt3\,c$, so $c\ne0$, and $s$ takes the value $c$ on $0,e_1,e_2$ and the value $c_P$ on each piece $P$.
- The support of a stabilizer state is an affine subspace, on which its modulus is constant (Dehaene–De Moor). The support of $s$ contains $0$, so it is a linear subspace. It contains $e_1$ and $e_2$, hence $e_1+e_2\in B_2=\{x:x_1=x_2=1\}$. So $c_{B_2}\ne0$ and $B_2$ lies in the support.
- For $j\ge3$, $e_1+e_2+e_j\in B_2$, so $e_j$ is in the support. Hence the support is $\mathbb F_2^n$.
- Then $|s(x)|=2^{-n/2}$ everywhere, in particular $|c|=2^{-n/2}$ and $|\langle s|u\rangle|^2=3|c|^2=3\cdot2^{-n}$. $\square$

**Theorem.** $\max\{|\langle s|u\rangle|^2: s\text{ a unit stabilizer state in }W\}=3\cdot2^{-n}=3\cdot2^{-(k+4)/3}$. The maximum is attained by $|{+}\rangle^{\otimes n}=\psi_{\mathbb F_2^n}\in L$.

*Proof.* Stabilizer states of $W$ with $\langle s|u\rangle=0$ contribute $0$. The others give exactly $3\cdot2^{-n}$ by Lemma 2, and $\langle{+}^n|u\rangle=3\cdot2^{-n/2}/\sqrt3$. $\square$

**Corollary (IN-SPAN).** Every basis $b_1,\dots,b_D$ of $W$ made of unit stabilizer states lying in $W$ has Gram least eigenvalue at most $3D\,2^{-n}$, with $D=\dim W=3n-4=k$.

*Proof.* Write $u=\sum_ic_ib_i$, with $G$ the Gram matrix. Then
$$1=|\langle u|u\rangle|=\Big|\sum_i c_i\langle u|b_i\rangle\Big|\le\|c\|\Big(\sum_i|\langle b_i|u\rangle|^2\Big)^{1/2}\le\|c\|\,(3D\,2^{-n})^{1/2}.$$
Also $1=c^*Gc\ge\lambda_{\min}\|c\|^2$, so $\lambda_{\min}\le1/\|c\|^2\le3D\,2^{-n}$. $D=3n-4$ because the $3n-5$ disjoint pieces and $g$ are nonzero and pairwise orthogonal. $\square$

**Consequences.**
- For all constants $A,C$, $3\cdot2^{-(k+4)/3}<A^{-1}k^{-C}$ and $3k\,2^{-(k+4)/3}<A^{-1}k^{-C}$ once $k$ is large. So IN-FID and IN-SPAN both have negative answers, and so does any form with $2^{-o(k)}$ in place of $A^{-1}k^{-C}$.
- The vector $u$ itself has extent at most $3$: it is a sum of three basis states with coefficient $3^{-1/2}$. The orthonormal family $\{\psi_P\}\cup\{|0\rangle,|e_1\rangle,|e_2\rangle\}$ is a frame of $3n-2$ stabilizer states for $W$. So the example says nothing against polynomial rank-extent ([[S42120]]) or HF ([[S43742]]). It only shows that the stabilizer states needed to decompose $u$ cheaply lie outside the span.
- The reductions out of the two questions (S43823, S44541, S44542, S45381, S44222) have false hypotheses: the in-span routes to [[S42120]] are closed.

**Exact check** (`family.py`, kept in the session scratchpad only). It enumerates all stabilizer states ($60$, $1080$, $36720$, $2423520$ at $n=2,\dots,5$) and finds the in-span ones by projection, giving $3$, $24$, $39$ and $54$ of them. The maximum overlap with $u$ is $0.75$, $0.375$, $0.1875$ and $0.09375$, equal to $3\cdot2^{-n}$ each time. An independent hill-climbing search over random $0/1/{+}$ lists at $n=4$, $k=8$ (`probe.py`) reached worst in-span fidelity $0.047$, so random lists can be worse still at fixed $k$.

## 03 The one-qubit decomposition

This is the positive route planned in the claim, and where it broke. Group the list by its letter on qubit 1, so that $W=|0\rangle W_0+|1\rangle W_1+|{+}\rangle W_+$. Then $U=|0\rangle W_0\oplus|1\rangle W_1\subseteq W$, and its complement $W\ominus U=\{(P_{W_0^\perp}h,P_{W_1^\perp}h)/\sqrt2:h\in W_+\}$.

On $U$ the induction works without loss: if $s_0\in W_0$ is a stabilizer state, then $|0\rangle s_0\in W$ and $\langle 0,s_0|w\rangle=\langle s_0|u_0\rangle$, because the complement is orthogonal to $|0\rangle W_0$. On the complement, the obvious in-span states $|{+}\rangle s$, $s\in W_+$, have no controlled overlap. Bounding that overlap needs the Friedrichs angle between $W_0$ and $W_1$.

The example of section 02 shows that no such bound exists. At qubit 1 its complement is spanned by $u$ itself, and $u$ has no stabilizer state of $W$ near it.

## Log

- Run 83: claim opened.
- Run 83: the adversarial search at $n=4$ found in-span fidelity $0.047$ at $k=8$. Then the three-point construction of section 02 was found, proved, and checked exactly for $n\le5$.
