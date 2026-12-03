# 02 The window for Q under S43101 (S44022)

**Theorem.** Assume [[S43101]]. Then every witness of [[S43146]] has $32Q\ge35P$. With S44020 this means $\lceil35P/32\rceil\le Q\le3P-1$ and $P\ge7$.

*Facts used.* $\phi$ is a spectral point on $\{A,B,C\}$ as in [[S41561]], and $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$.
- (a) **$0\le t_A\le1$.**
  - The scalar tensor $1$ is a restriction of $E_{BC}$: apply $\langle0|$ at $B$ and at $C$. With $\phi(1)=1$ and monotonicity under restriction, $\phi(E_{BC})\ge1$.
  - Applying $\langle0|+\langle1|$ at $A$ to $|000\rangle+|111\rangle$ gives $E_{BC}$. So $\phi(E_{BC})\le\phi(\langle2\rangle)=2$, where $\langle r\rangle=\sum_{g\le r}|ggg\rangle$ is a direct sum of $r$ copies of $1$ and has $\phi(\langle r\rangle)=r$ by additivity.
- (b) **Value of the target.** $M_{P,Q}$ is the tensor product of $P$ copies of $E_{AB}$, $P$ of $E_{AC}$ and $Q$ of $E_{BC}$. Reordering the factors at each party is an invertible local map, so $\phi$ is unchanged. Multiplicativity gives $\log_2\phi(M_{P,Q})=P(t_B+t_C)+Qt_A$.
- (c) **Value of the configuration tensor.** $\Lambda_G\psi=(L\otimes1\otimes1)\langle|G|\rangle$ with $L:|g\rangle\mapsto P_g\psi$, so $\phi(\Lambda_G\psi)\le|G|$.
- (d) **Degenerations.** A degeneration does not raise $\phi$: this is F4' of `attacks/auto-S43146-configuration-tensors/README.md#04-reduction`, Section 0. The proof there takes a Vandermonde combination of $(W+\sum_j\epsilon_l^jW_j)^{\otimes N}$ and then $N$-th roots.

*Proof.* Let $(P,Q,G)$ be a witness, and let $\phi$ be the point of S43101 at $k=1$: $t_A+t_B+t_C\ge\frac94$. By (b), (c), (d) and the witness condition,
$$P(t_B+t_C)+Qt_A\ \le\ \log_2|G|\ \le\ Q+\tfrac{37}{32}P.$$
Substitute $t_B+t_C\ge\frac94-t_A$. The left side is at least $\frac94P+(Q-P)t_A$.
- **Case $Q<P$.** The coefficient $Q-P$ is negative, and $t_A\le1$ by (a), so the left side is at least $\frac54P+Q$. Then $\frac54P\le\frac{37}{32}P$, which is false for $P\ge1$. So this case does not occur.
- **Case $Q\ge P$.** Since $t_A\ge0$ by (a), the left side is at least $\frac94P$. Then $Q\ge\frac94P-\frac{37}{32}P=\frac{35}{32}P$. $\square$

*Remarks.*
1. **$k=1$ is the best point of S43101 here.** For $k\in(\frac12,1]$ the same argument gives $Q\ge P(1+k+\frac1{4k}-\frac{37}{32})$ when $Q\ge kP$. The function $k+\frac1{4k}$ is increasing on $(\frac12,1]$, so its maximum is at $k=1$.
2. **Comparison with the Description of S43146.** That Description uses the claimed bound at exponents $k>1$, outside S43101, and gets $Q\ge\frac85P$. The present bound uses only S43101, at $k=1$.
3. **The resulting window.** The smallest admissible pair is $P=7$, $Q\ge8$, and $|G|\ge255\cdot2^Q$. The Pauli budget is $|G|\le2^{28}$, so $Q\le20$.
