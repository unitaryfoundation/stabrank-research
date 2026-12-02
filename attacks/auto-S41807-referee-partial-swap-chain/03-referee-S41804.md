# Referee report: S41804

Referee: fresh-context subagent, 2026-12-02. Not the prover.

## Card and statement

S41804, "Preparing a partial-swap character sector from $m(2K+L)$ T states". $C_0\subseteq\mathbb F_2^L$ has all weights divisible by $8$, $H\subseteq C_0^m$ is a subspace, coordinate $i$ of a block selects $b_i\ge1$ disjoint pairs, $K=\sum_ib_i$, $k=mK$. For a character $\sigma$ of $H$, $\mathcal S_\sigma$ is the set of Bell labels $v\in\mathbb F_2^{2k}$ of the $\sigma$-eigenspace of the swaps $S_h$, $h\in H$. Claim: a Clifford circuit with stabilizer ancillas and Pauli postselection maps $T^{\otimes m(2K+L)}$, up to a common nonzero scalar, to $\widetilde U_\sigma=\sum_{v\in\mathcal S_\sigma}t_v|B_v\rangle_{AB}|v\rangle_C$ with $|t_v|=1$ and register widths $(k,k,2k)$.

## What I read

- The card `ledger/cards/S41804-preparing-a-partial-swap-character-sector-from-T-states.md`.
- Its `uses`: `ledger/cards/S0001-stabilizer-rank.md` (definition of $\chi$ and $|T\rangle=(|0\rangle+\omega|1\rangle)/\sqrt2$, $\omega=e^{i\pi/4}$).
- `attacks/round65-exponent/exponent-proof.md`: preamble (lines 1-12), sections S41802 and S41803 for notation (lines 13-61), section S41804 (lines 62-81).

## Step-by-step check

Throughout, $i$ ranges over all $mL$ groups in all blocks, $l_i=2b_i+1$, and $T^{\otimes N}=2^{-N/2}\sum_w\omega^{|w|}|w\rangle$.

1. **Resource count.** $\sum_{\text{groups}}l_i=m\sum_{i=1}^L(2b_i+1)=m(2K+L)$. Matches the statement.

2. **Parity encoding.** For $w_i\in\mathbb F_2^{l_i}$ put $z_i=\sum w_i$ (parity) and $p_i=w_i+z_i\mathbf 1$. Since $l_i$ is odd, $|p_i|=l_i-|w_i|$ is even when $z_i=1$, so $p_i\in E_i$ (even-weight subspace, dimension $2b_i$). The map $w_i\mapsto(p_i,z_i)$ is $\mathbb F_2$-linear with inverse $(p,z)\mapsto p+z\mathbf 1$, hence a bijection $\mathbb F_2^{l_i}\cong E_i\times\mathbb F_2$, realised on basis states by a CNOT circuit once a basis of $E_i$ is fixed. Verified.

3. **Projection onto $z\in H$.** $z\in H$ iff $c\cdot z=0$ for all $c$ in a basis of $H^\perp\subseteq\mathbb F_2^{mL}$. Since $c\cdot z(w)$ is the parity of $w$ on the union of the groups with $c_i=1$, each condition is the $+1$ outcome of a $Z$-type Pauli; these commute. Pauli postselection. Verified.

4. **Formula (3).** If $z_i=0$ then $|w_i|=|p_i|$. If $z_i=1$ then $|w_i|=l_i-|p_i|$, and with $|p_i|=2a$: $\omega^{l_i-2a}$ versus $\omega^{2a}\omega^{l_i}(-1)^{a}$; the ratio is $\omega^{4a}(-1)^a=(-1)^a(-1)^a=1$. So the amplitude of $|w\rangle$ is $\omega^{\sum|p_i|}\omega^{\sum l_iz_i}(-1)^{\sum z_iQ_i(p_i)}$ with $Q_i(p)=|p|/2\bmod2$. Verified.

5. **Removing the middle factor.** On control qubit $z_i$ apply $\mathrm{diag}(1,\omega^{1-l_i})=\mathrm{diag}(1,i^{-b_i})$, a power of the phase gate $S$, hence Clifford (this uses that $l_i-1=2b_i$ is even). The factor becomes $\omega^{\sum_iz_i}=\omega^{|z|}$. For $z\in H\subseteq C_0^m$, $|z|$ is the sum of the weights of $m$ codewords of $C_0$, each divisible by $8$, so $\omega^{|z|}=1$. Verified; nonuniform $b_i$ cause no trouble.

6. **$Q_i$ as a quadratic form.** From $|p+p'|=|p|+|p'|-2|p\wedge p'|$ and evenness of all three weights, $Q_i(p+p')=Q_i(p)+Q_i(p')+p\cdot p'$ over $\mathbb F_2$. So the polar form is the dot product on $E_i$; it is alternating ($p\cdot p=|p|\bmod2=0$ on $E_i$). Its radical is $E_i\cap E_i^\perp=E_i\cap\langle\mathbf 1\rangle=\{0\}$ because $|\mathbf 1|=l_i$ is odd. A symplectic basis $e_{ij},f_{ij}$ ($j\le b_i$) exists, and in its coordinates $Q_i=\sum_jx_{ij}y_{ij}+\sum_j(x_{ij}Q_i(e_{ij})+y_{ij}Q_i(f_{ij}))$, i.e. $\sum_jx_{ij}y_{ij}$ plus a linear form $\lambda_i$. Choosing this basis in step 2 is a CNOT change of coordinates. Verified.

7. **Cancelling the linear term.** $(-1)^{z_i\lambda_i(p_i)}$ is a product of $(-1)^{z_ix_{ij}}$ and $(-1)^{z_iy_{ij}}$ factors, each removed by a CZ between control $z_i$ and the data qubit. Verified. The state is now proportional to $\sum_{z\in H}\sum_v\omega^{|p(v)|}(-1)^{z\cdot q(v)}|v\rangle|z\rangle$ with $v=(x_{ij},y_{ij})\in\mathbb F_2^{2k}$ and $q_i(v)=\sum_jx_{ij}y_{ij}$.

8. **Swap eigenvalues.** For one pair, the swap sends $\sum_e(-1)^{ye}|e,e+x\rangle$ to $\sum_e(-1)^{ye}|e+x,e\rangle=\sum_{e'}(-1)^{y(e'+x)}|e',e'+x\rangle$, eigenvalue $(-1)^{xy}$. Hence $S_h B_v=(-1)^{h\cdot q(v)}B_v$, the product Bell basis diagonalises every $S_h$, and with $\sigma(h)=(-1)^{s(h)}$ for a linear form $s$ on $H$: $v\in\mathcal S_\sigma$ iff $h\cdot q(v)=s(h)$ for all $h\in H$. Verified.

9. **Character projection.** Extend $s$ to $s(z)=a\cdot z$ on $\mathbb F_2^{mL}$ and postselect the control register on the $X$-basis outcome pattern $a$, i.e. apply $2^{-mL/2}\sum_z(-1)^{a\cdot z}\langle z|$ (single-qubit Pauli $X$ postselections). The coefficient of $|v\rangle$ becomes $\omega^{|p(v)|}\sum_{z\in H}(-1)^{z\cdot(a+q(v))}$, which is $|H|\omega^{|p(v)|}$ if $z\cdot q(v)=s(z)$ on $H$ and $0$ otherwise. By step 8 exactly $\mathcal S_\sigma$ survives, with $t_v=\omega^{|p(v)|}$, $|t_v|=1$, a function of $v$ alone since $p\leftrightarrow v$ is a linear bijection. The common scalar is a positive power of $2$ times $|H|$, nonzero. Verified.

10. **Copy and Bell transform.** CNOTs onto $2k$ fresh $|0\rangle$ ancillas give $\sum t_v|v\rangle|v\rangle$. On each pair, with $y$ on the $A$ qubit and $x$ on the $B$ qubit (a reordering), a Hadamard on $A$ then CNOT $A\to B$ gives $2^{-1/2}\sum_e(-1)^{ye}|e,e+x\rangle$, which is the stated $B_{(x,y)}$ with first factor in $A$. Widths: $A$ and $B$ get one qubit of each of the $k$ pairs, $C$ holds the $2k$-bit copy. Verified.

11. **Nonemptiness (side remark).** The statement does not need $\mathcal S_\sigma\ne\emptyset$, but it holds: $q$ is onto $\mathbb F_2^{mL}$ because every $b_i\ge1$, and every linear form on $H$ extends to $\mathbb F_2^{mL}$.

All gates used are CNOT, $H$, powers of $S$ and CZ; all postselections are on Pauli eigenvalues; ancillas are $|0\rangle$. The composite is a Clifford circuit with stabilizer ancillas and Pauli postselection, as claimed.

## Issues

- (minor) The statement says "the labels of its simultaneous eigenspace" without naming the operators; from context these are the swaps $S_h$ of the pairs selected by $h\in H$, as in S41802. It also says the pairs are disjoint within a group; disjointness across groups and blocks is implicit in $k=mK$ and the widths $(k,k,2k)$.
- (minor) The proof writes $\lvert T\rangle^{\otimes mT_0}$ with $T_0=2K_0+L$ from S41803, while the card writes $m(2K+L)$; same number.
- (minor) The proof leaves the phase $t_v=\omega^{|p(v)|}$ implicit ("the first factor"); it is explicit in step 9 above. Nothing downstream needs its value.

No essential issue. Every step, count and hypothesis checks out.

Verdict: Correct
