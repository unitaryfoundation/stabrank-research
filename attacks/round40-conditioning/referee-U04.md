# Referee U04, round 40, line M02

Cards S4554, S4555, S4556. Proof note: `attacks/round40-conditioning/M02-note.md`, Sections 5, 6, 7. Referee U04 did not write these proofs.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4554 | Correct | yes | The anticommuting identity, kernel count, certificate step and translated union bound all rechecked. $W$ is Clifford, $WaW=-g'$. Threshold rechecked for real $t$ at $n=1,\dots,5$ and in general with the 2.4 repair. |
| S4555 | Correct | yes | Characters $1$ on $\{0,a\}$ and $\frac14$ otherwise, $N_m$, the gap sum, $\frac{11}{24}$, $2^{9/8}=2.18102<\frac{24}{11}=2.18182$, and the choice of $q$ all recomputed. No cited card is needed. |
| S4556 | Minor | yes, with "code" meaning the code of $\Pi$ in S4554(1) | Clause (2) is exact. Clause (1) omits that steps not changing $\Pi$ have ratio $1$; repair below. For noncommuting sequences the image code can change more than $n$ times. |

## Notes

### S4554

- (1) The base is $m=0$: $M=I$, $A$ trivial. It also covers $g=\pm I$: $g'\in A$ would give $M=0$, excluded, and $-g'\in A$ gives $\Pi_A$. If neither $\pm g'$ is in $A$ and $g'$ commutes with $A$, then $-I\notin\langle A,-g'\rangle$.
- Anticommuting case recomputed. $W^2=I$. $WpW$ is a signed Pauli for each Pauli $p$, so $W$ is Clifford. $WaW=-g'$, so $W\frac{I+a}2W=Q_{g'}$. $\frac{I+a}2g'\frac{I+a}2=0$. So $Q_{g'}\Pi_A=2^{-1/2}W\Pi_A$, using $\Pi_A=\frac{I+a}2\Pi_{A_0}$.
- Worked check, $n=1$. $Q_XQ_ZQ_X=\frac12Q_X$. The recursion gives $U=-H$, then $U=I$, $c=\frac12$, $\Pi=Q_X$.
- (2) The group $A$ only grows along $M_j=Q_{g_j}\cdots Q_{g_1}$, and $\ker M_j=\ker\Pi_{A_j}$, which grows only when the rank grows. "Partial products" must mean these $M_j$. The left tails $Q_{g_m}\cdots Q_{g_j}$ need not have nested kernels: $Q_X,Q_Z$ alternating.
- (3) Direct. The basis is in the Description of S2300, not in its Statement clause (1). It is the classical extension to a maximal commuting group.
- (4) $T:\phi\mapsto\phi(x_0+\cdot)/\phi(x_0)$ sends $\phi$ to $\phi\cdot(-1)^{x_0^TB_\phi y}$ by the identity in S4270. So it is a homomorphism, and $T^2=\mathrm{id}$. Restriction to $A_0$ is onto, so the form on $A_0$ is uniform. Lemma 0.1(b) of L01-note gives a nonzero sum when the matrix is invertible. Tests: $|1\rangle$ is never orthogonal; $(|01\rangle+|10\rangle)/\sqrt2$ is orthogonal with probability $\frac14$.
- Count. $T=\lfloor t\rfloor\ge\frac23n^2+2n+\frac73$ and $0.76\,T>\frac12n^2+\frac32n+1.27$. Direct values of $0.59^T\cdot\#\mathrm{stab}$ at $n=1,\dots,5$, $T=5,9,15,21,29$, are all below $0.6$.
- `uses`: add S4270 (refereed). The proof of (4) invokes the translation identity directly. S0001, S2300, S4455 are invoked and have the right status.
- Description is not sealed. Its arithmetic holds: $\sum_{j<n}(1+\frac{n-j}{2L})=n+\frac{n(n+1)}{4L}$, ratio $2/\beta=8.76$. The "cap" bounds the certified guarantee only, not any actual chain.

### S4555

- $\Pr E_1\le3(t-1)2^{-n}\le\frac3{16}$. Off $E_1$, $\mathbb E(-1)^{uv}=\frac12$.
- Fixing: $\psi(x+a)\psi(x)=\mathrm{const}\cdot(-1)^{b\cdot x}$ forces $B_ia=b$. $a=0$ fixes nothing for $g\ne I$, including $g=-I$. The argument works for any unimodular scalar.
- $c\cdot\theta=\alpha^T(ca^T+ac^T)\beta$ and $\mathbb E(-1)^{\alpha^TM\beta}=2^{-\mathrm{rk}M}$. The rank is $2$ for $c\notin\{0,a\}$. $N_m=2^{-n}(2+(2^n-2)4^{-m})$.
- $\sum_{m<t}N_m\le t2^{1-n}+\frac13\le\frac18+\frac13=\frac{11}{24}$, using $t\le2^{n-4}$.
- Let $x=\frac89(n+1+\log_2t)$, and let $q-1$ be the least integer above $x$. Then every Pauli fixes at most $q-1\le1+x$, which is the sealed bound. If $q>t$ the claim is trivial. $Y_0=0$ is included. Total failure probability is below $\frac12+\frac3{16}$.
- $n=5$, $t=2$: only legal $t$ there. The bound is trivial and the overlap holds.
- `uses`: S0001 is enough.
- Sharpness in the note needs $t\ge1+\lfloor(n-1)/2\rfloor$. "Cheapest scale that exists" in the Reading is true for real phases only: $|\langle1,i^{x}\rangle|=2^{-1/2}$. Neither is sealed.

### S4556

- (1), the repair. Write $w_j=M_jv=c_jU_j\Pi_{A_j}v$. If $-g'\in A_j$ then $w_{j+1}=w_j$. If $g'$ anticommutes with $A_j$ then $w_{j+1}=2^{-1/2}(U_jWU_j^\dagger)w_j$, by S4554(1). Either way $\Xi$ is unchanged, by scale and Clifford invariance. So the product of $\Xi_j/\Xi_{j+1}$ over the steps that change $\Pi$ is $F^{-n}$, and with $p\le n$ such steps the geometric mean is $F^{-n/p}\ge F^{-1}$. $p\ge1$ since $F^{-n}\ne1$.
- (1), the reading. The text says "the code", and the proof cites Theorem 5.1, so the code is that of $\Pi$. Under an image reading the count fails, and I do not call this Wrong because the card rests on S4554. Example, $n=2$: $Q_{X_1},Q_{Z_1},Q_{X_1},Q_{X_2}$ moves the image code four times, with $\Xi=F^{-2},F^{-1},F^{-1},F^{-1},1$. For commuting sequences the two readings agree. Users should cite the $\Pi$ reading.
- Endpoints. $\Xi(v)=F^{-n}$: $F_S(v)\le F^n$ by S4550, and $|\alpha_1|+|\alpha_2|=2\sqrt2\sin(\pi/8)=F^{-1/2}$. A vector in a one-dimensional code has $\Xi=1$. The word "falls" is overall: monotonicity is neither claimed nor needed.
- (2) $\langle X\rangle=2^{-1/2}$ on $T$, and the blocks are disjoint, so the mass formula holds. $|\langle+|T\rangle|^2=F$. Left bound: $\Phi(P_Av)\le F^n/\|P_Av\|^2$, attained by $u$. Right bound: the sum over $\sigma$ factors by blocks to $(2^{-m}+(1-2^{-m})2^{-1/2})^\ell$, and $(1+(\sqrt2-1)x^2)^2\le1+x$ on $[0,1]$ with equality at $x=1$, since $2(\sqrt2-1)x+(\sqrt2-1)^2x^3$ increases to $1$.
- Tests. $n=m=\ell=1$: left bound is $1=\Xi$, right bound is $F^{-1}$. $n=m=2$, $\ell=1$: mass $\frac34$, overlap ratio $0.9714$, so $1.0295\le\Xi\le1.1144$. $m=0$ or $\ell=0$ is consistent.
- `uses`: S4554 and S4550 are invoked. S4551 supplies the expansion of Theorem 2.3(4). S2300 supplies only the notation $\xi=\Lambda_S^2$.
- The Description's sentence on signs is a heuristic, not proved. The sign fact itself is right: two generators $-X^{B_i}$ have product $+X^{B_1\triangle B_2}$.

## Flags

- S4550 and S4551 are new cards of this round, cited by S4556 and taken as given. I only rechecked the $T$ expansion and the bound $F_S(v)\le F^n$ for product states at $\ell=n$.
- S4554 and S4556 are in this batch; S4556 cites S4554(1)(2).
- S4554(4) rests on S4455 with the T02 repair, which the note uses correctly.
- S4554 `uses`: add S4270.
- S4552 and S4553 are outside this batch and were not judged.
