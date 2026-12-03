# 01 Necessary conditions for CONF (S44020, S44021, S44022)

Notation as in [[S43146]] and [[S41561]]: $b=2P$, $\Lambda_G\psi=\sum_{g\in G}(P_g\psi)_A\otimes|g\rangle_B\otimes|g\rangle_C$, and $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$. A *witness* is a triple $(P,Q,G)$ with $P\ge1$, $Q\ge0$, $G$ a set of pairwise non-proportional $2P$-qubit Paulis, $M_{P,Q}$ a degeneration of $\Lambda_G(|T\rangle^{\otimes2P})$, and $32\log_2|G|\le32Q+37P$. The border rank $\underline R(W)$ is the least $r$ such that $W$ is a limit of tensors of rank at most $r$.

## 1. S44020: the Koszul floor

**Theorem.** Every witness has $|G|\ge(2^{P+1}-1)\,2^Q$. Consequently $P\ge7$ and $Q\le3P-1$.

*Step 1: border rank at most $|G|$.* Let $W$ be a degeneration of $V=\Lambda_G\psi$, with $W+\sum_{j=1}^e\epsilon^jW_j=(X_\epsilon\otimes Y_\epsilon\otimes Z_\epsilon)V$ for every $\epsilon\ne0$. Since $V$ is a sum of $|G|$ product tensors, so is each right side. Letting $\epsilon\to0$, $W$ is a limit of tensors of rank at most $|G|$. So $\underline R(W)\le|G|$.

*Step 2: $M_{P,Q}$ is a matrix multiplication tensor.* Write $|x\rangle$ for the computational basis. Then
$$M_{P,Q}=\sum_{x,y\in\{0,1\}^P,\ z\in\{0,1\}^Q}|y,x\rangle_A\otimes|x,z\rangle_B\otimes|z,y\rangle_C,$$
after reordering the tensor factors inside each party (an invertible local map), with $x$ from $E_{AB}^{\otimes P}$, $y$ from $E_{AC}^{\otimes P}$ and $z$ from $E_{BC}^{\otimes Q}$.
- Landsberg and Ottaviani (arXiv:1112.6007v3, Section 3) write $M_{\langle m,n,l\rangle}=\mathrm{Id}_M\otimes\mathrm{Id}_N\otimes\mathrm{Id}_L$ in $A\otimes B\otimes C$, with $A=M\otimes N^*$, $B=N\otimes L^*$, $C=L\otimes M^*$ and $\dim M,N,L=m,n,l$.
- In bases this is $\sum_{i,j,k}(u_i\otimes\nu_j^*)\otimes(\nu_j\otimes\lambda_k^*)\otimes(\lambda_k\otimes u_i^*)$.
- Matching $i\leftrightarrow y$, $j\leftrightarrow x$, $k\leftrightarrow z$ gives $M_{P,Q}\cong M_{\langle2^P,2^P,2^Q\rangle}$ under invertible local maps. Border rank is invariant under these maps.

*Step 3: the bound.* Their Corollary 1.2, equation (2), is the case $m=n$ of their Theorem 1.1 (hypothesis $n\le m$; any $l\ge1$): $\underline R(M_{\langle n,n,l\rangle})\ge2nl-l$. With $n=2^P$, $l=2^Q$ and Steps 1 and 2,
$$|G|\ \ge\ \underline R(M_{P,Q})\ \ge\ (2^{P+1}-1)\,2^Q.$$

*Step 4: $P\ge7$.* The witness condition gives $|G|\le2^{Q+37P/32}$, so $2^{P+1}-1\le2^{37P/32}$, that is $h(P):=2^P(2-2^{5P/32})\le1$.
- $h(1)=1.77$, $h(2)=3.03$, $h(3)=4.93$, $h(4)=7.32$, $h(5)=9.00$, $h(6)=5.43$ (to two decimals; $2^{5P/32}=1.1144,1.2419,1.3839,1.5422,1.7186,1.9152$).
- So $h(P)>1$ for $P\le6$, and no witness has $P\le6$.
- For $P\ge7$, $2^{5P/32}\ge2^{35/32}>2.13>2$, so $h(P)<0$ and the inequality holds. The Koszul bound excludes nothing at $P\ge7$.

*Step 5: $Q\le3P-1$.* There are $4^{2P}$ classes of $2P$-qubit Paulis up to phase, so $|G|\le2^{4P}$. With Step 3 and $2^{P+1}-1>2^P$ (true for $P\ge1$): $2^{P+Q}<2^{4P}$, so $Q\le3P-1$. $\square$

## 2. S44021: the configuration of $T$ is a $\mathbb Z_4^b$-orbit

(The card is S44023, which supersedes S44021: the Statement now fixes $V_B=V_C=\mathbb C^S$ and calls the local maps $L_A,L_B,L_C$.)

**Lemma.** For $k\in\mathbb Z_4^b$ put $v_k=\bigotimes_{j=1}^b(|0\rangle+i^{k_j}|1\rangle)$ and, for $S\subseteq\mathbb Z_4^b$, $\Theta_S=\sum_{k\in S}(v_k)_A\otimes|k\rangle_B\otimes|k\rangle_C$ with $V_A=(\mathbb C^2)^{\otimes b}$ and $V_B=V_C=\mathbb C^S$. Let $\kappa$ be the letter map $I\mapsto0$, $Y\mapsto1$, $Z\mapsto2$, $X\mapsto3$, applied letter by letter. Then $g\mapsto\kappa(P_g)$ is a bijection from any set $G$ of pairwise non-proportional $b$-qubit Paulis onto $S=\kappa(G)$, and $\Lambda_G(|T\rangle^{\otimes b})$ equals $\Theta_S$ up to invertible local maps. Moreover $v_k=\Delta^{k_1}\otimes\dots\otimes\Delta^{k_b}\,v_0$ with $\Delta=\mathrm{diag}(1,i)$.

*Proof.* Put $\omega=e^{i\pi/4}$ and $|T\rangle=(|0\rangle+\omega|1\rangle)/\sqrt2$.
- **One qubit.** $Z|T\rangle=(|0\rangle-\omega|1\rangle)/\sqrt2$.
- $X|T\rangle=(\omega|0\rangle+|1\rangle)/\sqrt2=\omega(|0\rangle+\bar\omega|1\rangle)/\sqrt2$.
- $Y|T\rangle=(-i\omega|0\rangle+i|1\rangle)/\sqrt2=-i\omega(|0\rangle-\bar\omega|1\rangle)/\sqrt2$.
- Since $-\omega=\omega i^2$, $\bar\omega=\omega i^3$ and $-\bar\omega=\omega i$, each $\sigma\in\{I,X,Y,Z\}$ gives $\sigma|T\rangle=c_\sigma(|0\rangle+\omega i^{\kappa(\sigma)}|1\rangle)$ with $c_\sigma\ne0$.
- **Many qubits.** For a Pauli $P_g=\lambda\,\sigma_1\otimes\dots\otimes\sigma_b$ ($\lambda$ a phase), this gives $P_g|T\rangle^{\otimes b}=c_g\,D\,v_{\kappa(P_g)}$, with $c_g\ne0$ and $D=\mathrm{diag}(1,\omega)^{\otimes b}$ invertible.
- Two Paulis are proportional iff they have the same letters, so $\kappa$ is injective on $G$.
- **The tensor.** Hence $\Lambda_G(|T\rangle^{\otimes b})=(D\otimes C_G\otimes\Pi)\,\Theta_S$. Here $\Pi:\mathbb C^S\to\mathbb C^G$, $|\kappa(P_g)\rangle\mapsto|g\rangle$, is a bijection of bases, and $C_G=\mathrm{diag}(c_g)\,\Pi$ on $B$. All three maps are invertible, because $|S|=|G|$.
- **The orbit.** The last claim holds factor by factor, since $\Delta^{k}(|0\rangle+|1\rangle)=|0\rangle+i^k|1\rangle$. $\square$

**Consequence.** CONF holds iff there are $P\ge1$, $Q\ge0$ and $S\subseteq\mathbb Z_4^{2P}$ with $32\log_2|S|\le32Q+37P$ such that $M_{P,Q}$ is a degeneration of $\Theta_S$. This is because the two tensors have the same degenerations. If $S\subseteq S'$, then $\Theta_S$ is a restriction of $\Theta_{S'}$ (project $B$ and $C$ onto $\mathbb C^S$).
