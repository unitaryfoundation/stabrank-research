# Referee report: S45901

Card: `ledger/cards/S45901-Barnes-Wall-vectors-of-norm-at-most-3-2-are-stabilizer-or-two-term-and-satisfy-BWX-with-A-1.md`.
Proof: `attacks/auto-S45100-short-vectors/README.md`, sections 02 and 03 (Theorem 3.1, Corollary 3.2).
Taken as given: the Statements of S45900, S45101, S45740, S45741, and Nebe (arXiv:2603.23133, Thm 3.3): no squared norm of $L_n$ in $(1,3/2)$.

## Part 1 ($N=1$)

- By S45900(1), $t_\pm=\|\varphi P_\pm b\|^2$ is $0$ or a norm of $L_n$, hence in $\{0\}\cup[1,\infty)$ by S45101(1), and $t_++t_-=2$. If $t_+\ge1$ and $t_-\ge1$ then both equal $1$. So $(t_+,t_-)\in\{(0,2),(1,1),(2,0)\}$ and $q_Q=(t_+-t_-)/2\in\{0,\pm1\}$. Checked.
- Parseval, S45900(4): $\sum_{Q\ne I}q_Q^2=(2^n-1)N^2=2^n-1$, each term $0$ or $1$, so exactly $2^n-1$ Paulis (up to sign) have $|q_Q|=1=N$. I rechecked the identity: $\{Q/2^{n/2}\}$ is an orthonormal Hilbert–Schmidt basis, so $\sum_Q|\mathrm{tr}(Q\,bb^*)|^2=2^n\|bb^*\|_{HS}^2=2^nN^2$, and $q_I=N$. Checked.
- S45900(5): $b=c\,s$ with $c\in\mathbb Z[i]$ and $s\in L_n$ a lattice phase of a unit stabilizer state, so $|c|^2=N=1$ and $c$ is a unit. Then $b$ is a stabilizer vector in the sense of S45740 ($b\in L_n$, $b=\theta\sigma$, $|\theta|=1$). Checked.
- $n=0$: no Paulis, $L_0=\mathbb Z[i]$, and $b$ is a unit. Trivially fine.
- Nebe's gap is not used here, as the card says. Checked.

## Part 2 ($N=3/2$)

**Split list.** $t_++t_-=3$, each $t_\pm\in\{0,1\}\cup[3/2,\infty)$ by S45101(1) and the gap. Enumerating:
- $t_+=0\Rightarrow t_-=3$; $t_+=1\Rightarrow t_-=2$ (allowed);
- $t_+\ge3/2$: then $t_-=3-t_+\le3/2$, and $t_-\in\{0,1\}\cup\{3/2\}$ gives $t_+\in\{3,2,3/2\}$;
- $t_+\in(0,1)\cup(1,3/2)$ is excluded directly.

So $(t_+,t_-)\in\{(0,3),(1,2),(3/2,3/2),(2,1),(3,0)\}$ and $q_Q\in\{\mp3/2,\mp1/2,0\}$, as stated. The proof file's case check ($t_+\in(3/2,2)$, $(1,3/2)$, $(2,3)$) covers the same ground. Checked.

**Parseval count.** If no $|q_Q|=1/2$, then $q_Q^2\in\{0,9/4\}=\{0,N^2\}$, and $\sum_{Q\ne I}q_Q^2=(2^n-1)\cdot9/4$ forces exactly $2^n-1$ Paulis with $|q_Q|=N$. S45900(5) then makes $N=|c|^2$ with $c\in\mathbb Z[i]$, an integer, but $N=3/2$. Contradiction. Checked.

**Descent.** Some $Q$ has $|q_Q|=1/2$; replacing $Q$ by $-Q$ (still a Hermitian Pauli, it swaps $P_\pm$) gives $q_Q=1/2$, so $(t_+,t_-)=(2,1)$ and both halves are nonzero. S45900(2) gives $p=(I+\eta R)P_-b\in L_n$ with $\|p\|^2=t_-=1$ for every anticommuting $R$ and every $\eta$, and S45900(3) picks $R,\eta$ with $\|b-p\|^2<3/2$. I rechecked the norm formula: $b-p=P_+b-\eta RP_-b$, both terms in $V_+$, with $\|RP_-b\|=\|P_-b\|$, so $\|b-p\|^2=\|P_+b\|^2+\|P_-b\|^2-2\mathrm{Re}(\eta\langle P_+b,RP_-b\rangle)=N-2\mathrm{Re}(\eta w_R)$; and $\eta$ rotates the inner product into $|\arg|\le\pi/4$, so the real part is positive.

**Use of the gap.** $b-p\in L_n$, and $b-p\ne0$ because $\|b\|^2=3/2\ne1=\|p\|^2$. So $\|b-p\|^2\in[1,3/2)$ by S45101(1), hence $=1$ by the gap. The gap is used exactly twice in part 2: in the split list and here. Checked.

**Two-term.** $p$ and $r=b-p$ are lattice vectors of norm $1$; part 1 makes them stabilizer vectors, so $b=p+r$ is two-term in the sense of S45740. Checked.

**Normal form and extent.** S45740(3) applied to $b$ gives $U,\theta,k\in\{3,4\}$ and $v\in\{v_*,\overline{v_*},b_0\}$ with $Ub=\theta\,v\otimes|0^{n-k}\rangle$. S45740(4) gives $\xi(v_*)=\xi(\overline{v_*})=18/5$ and $\xi(b_0)=4$. Transfer to $b$:
- Cliffords permute stabilizer states, and unit phases do not change $\ell_1$ costs, so $\xi(b)=\xi(v\otimes|0^{n-k}\rangle)$.
- $\xi(v\otimes|0\rangle)\le\xi(v)$: tensor a decomposition of $v$ with $|0\rangle$.
- $\xi(v)\le\xi(v\otimes|0\rangle)$: apply $I\otimes\langle0|$ to a decomposition $\sum_ic_i\phi_i$; each $(I\otimes\langle0|)\phi_i$ is $0$ or $\alpha_i\psi_i$ with $\psi_i$ a stabilizer state and $|\alpha_i|\in\{1,1/\sqrt2\}$, so the cost does not grow.

Both values refer to the unnormalized extent of S2301, consistent with $\|v_*\|^2=\|b_0\|^2=3/2$ (I checked $\|v_*\|^2=2+2\mathrm{Re}(e^{3\pi i/4}2^{-3/2})=3/2$). So $\xi(b)\in\{18/5,4\}$. Checked.

## Part 3 (products)

$b\ne0$ forces every $b_j\ne0$, so $\|b_j\|^2\ge1$ by S45101(1), and $\|b_j\|^2\le3/2$ with the gap leaves $\|b_j\|^2\in\{1,3/2\}$. Parts 1 and 2 make each $b_j$ a stabilizer vector or a two-term vector of $L_{n_j}$, which is exactly the hypothesis of S45741, and S45741 gives $\xi(b)\le\|b\|^{2C_2}$. Checked.

So part 3 uses the gap a third time, directly, to exclude factor norms in $(1,3/2)$; it also uses it through part 2. The proof file says this (input paragraph of section 03 and the sentence before the display). The card's Description (3) does not (see Required fixes). The Statement's closing sentence names only part 2 as resting on Nebe; it is not false (part 3 rests on it through part 2), but it is incomplete.

## Description

- (1): matches the proof. Correct.
- (2): correct. Two small omissions: "some $Q$ has $(t_+,t_-)=(2,1)$" is after replacing $Q$ by $-Q$; and "$0<\|b-p\|^2$" needs $b\ne p$, which holds since $\|b\|^2\ne\|p\|^2$. "Hence $=1$ by the gap" also uses the minimum S45101(1).
- (3): "By parts 1 and 2 every factor is a stabilizer vector or a two-term vector" skips the step that a factor of norm at most $3/2$ has norm exactly $1$ or $3/2$ (minimum plus gap). The conclusion is right; the sentence's justification is incomplete.
- "For BWX": part 3 does prove BWX with $A=1$, $C=C_2$ on that class, for every $n$; S45743 ($b_0^{\otimes m}\in L_{4m}$, norm $(3/2)^m$, extent $4^m$) shows $C_2$ cannot be lowered on that class, since $b_0^{\otimes m}$ is a product of lattice vectors of norm $3/2$. Correct.
- "A lattice vector that forces $C^*>C_2$ must have a tensor factor of norm at least $7/4$": the intended meaning is right. By part 3, such a vector is not a product of lattice vectors of norm at most $3/2$, so every factorization into lattice vectors has a factor of squared norm above $3/2$, hence at least $7/4$ by CHHY (norms in $(1,2)$ are $2-2^{-k}$). As worded, "has a tensor factor" is trivially true ($m=1$) and "factor" should be "lattice factor": a tensor factor of a lattice vector need not be a lattice vector. Optional rewording.
- "Part 1 is the known description of the minimal vectors (Nebe–Rains–Sloane; Kliuchnikov–Schönnenbeck)": consistent with what I know; I did not check the citations.
- Novelty and Evidence: consistent with section 04 of the proof file (two classes at norm $3/2$, fidelities $3/8$ and $5/12$). The fidelity values come from S45740(4) and its Evidence, not from part 2 itself; "as part 2 predicts" is slightly loose but harmless.

## Required fixes

1. Description (3): add that every nonzero lattice vector of squared norm at most $3/2$ has squared norm $1$ or $3/2$ (S45101(1) and Nebe's gap), before invoking parts 1 and 2. Also add one Description line saying that part 3, like part 2, rests on Nebe's theorem; the Statement's last paragraph names only part 2 and cannot be edited.

## Optional fixes

1. Description (2): say "replacing $Q$ by $-Q$" before $(t_+,t_-)=(2,1)$, and give the reason $b\ne p$ ($\|b\|^2\ne\|p\|^2$) for $\|b-p\|^2>0$.
2. Description (2): one line for the extent transfer under $v\mapsto v\otimes|0\rangle$ (tensoring a decomposition one way, $I\otimes\langle0|$ the other way), as the proof file's Corollary 3.2 does.
3. "For BWX": reword to "is not a tensor product of lattice vectors of norm at most $3/2$; in every factorization into lattice vectors some factor has squared norm at least $7/4$", and write "squared norm" throughout.
4. Evidence: "with fidelity $3/8$ and $5/12$, the two classes of S45740" instead of "as part 2 predicts".

Correct
