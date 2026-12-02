# The synthesis bound behind S41576, and the rate it gives

2026-12-02, run 12, coordinating agent. Unrefereed when written. This closes the point raised in `03-referee-S41576.md`, Remark 1: the Statement of [[S41576]] reaches [[S41800]] for a general witness only through a bound on the approximate $T$-count that was quoted from the literature and not carded. Proposition A is that bound, in a form that needs only the Solovay–Kitaev theorem. Proposition B is the resulting rate.

Throughout, a Clifford+$T$ circuit is a product of $H$, $S$, CNOT and $T$ gates, and its $T$-count is the number of $T$ gates. $\tau_\epsilon$ is as in [[S41577]].

## Proposition A (approximate synthesis up to a phase)

For every $q\ge1$ there is a constant $A_q$ such that for every unit vector $\Psi$ on $q$ qubits and every $0<\epsilon\le\frac12$ there are a real $\theta$ and a Clifford+$T$ circuit $C$ on $q$ qubits, with at most $A_q\log_2^4(1/\epsilon)$ $T$ gates, such that $\|C|0^q\rangle-e^{i\theta}\Psi\|\le\epsilon$. In the notation of [[S41577]]: $\tau_\epsilon(e^{i\theta}\Psi)\le A_q\log_2^4(1/\epsilon)$ for some $\theta$.

*Proof.* (1) Choose a unitary $U$ with $U|0^q\rangle=\Psi$. By Barenco et al. (Phys. Rev. A 52 (1995) 3457), $U$ is exactly a product of $G\le G_q$ gates, each a CNOT or a one-qubit unitary, with $G_q$ depending only on $q$.

(2) Each one-qubit unitary is $e^{i\alpha}v$ with $v\in SU(2)$. The matrices $\tilde H=iH$ and $\tilde T=e^{-i\pi/8}T$ lie in $SU(2)$, have finite order (so their inverses are powers of themselves), and generate a dense subgroup of $SU(2)$ (Boykin, Mor, Pulver, Roychowdhury, Vatan, 1999). By the Solovay–Kitaev theorem (Dawson and Nielsen, arXiv:quant-ph/0505030: exponent $c<4$) there is a constant $K$ such that every $v\in SU(2)$ and every $0<\eta\le\frac12$ admit a word $\tilde W$ in $\tilde H,\tilde T$ of length at most $K\log_2^{4}(1/\eta)$ with $\|\tilde W-v\|\le\eta$ in operator norm. The same word $W$ in $H,T$ equals $\tilde W$ times a scalar of modulus one. So $\|W-e^{i\beta}v\|\le\eta$ for some real $\beta$, and the $T$-count of $W$ is at most its length.

(3) Take $\eta=\epsilon/G$ and replace each one-qubit gate of (1) by its word. A one-qubit gate acting on $q$ qubits has the same operator norm distance to its replacement, and for unitaries $\|\prod_iX_i-\prod_iY_i\|\le\sum_i\|X_i-Y_i\|$. So the resulting Clifford+$T$ circuit $C$ satisfies $\|C-e^{i\theta}U\|\le\epsilon$ with $\theta$ the sum of the phases, hence $\|C|0^q\rangle-e^{i\theta}\Psi\|\le\epsilon$.

(4) The $T$-count is at most $G\,K\log_2^4(G/\epsilon)\le G_qK(1+\log_2G_q)^4\log_2^4(1/\epsilon)$, using $\log_2(G/\epsilon)\le(1+\log_2G)\log_2(1/\epsilon)$ for $\epsilon\le\frac12$. Put $A_q=G_qK(1+\log_2G_q)^4$. $\square$

Corrections after the referee reports `05-referee-S42003.md` and `06-referee-S42004.md`. (i) In step (1) take $G\ge1$ (insert an identity gate if the decomposition is empty), and note $A_q\ge1$ since $G_q,K\ge1$; Proposition B uses $A_{3j}\ge1$ to get $N\le m$. (ii) The sentence that stood here said the phase $\theta$ cannot be removed. That is wrong for state preparation: one more word close to $\mathrm{diag}(e^{-i\theta},e^{i\theta})$ on the first qubit removes it at the cost of a larger constant. The phase is kept because it does not matter below: $\chi_\delta$ is invariant under phases.

## Proposition B (rate for a general witness)

Assume RG ([[S41575]]) holds with $j$, a unit vector $\Psi\in V_j$, $\rho>1$ and $0<\delta<1$. Put $A=A_{3j}(1+\log_2(2/\delta))^4$. Then for every $m\ge2$
$$\chi_{\delta/2}(T^{\otimes m})\ \ge\ \rho^{\lfloor m/(A\log_2^4m)\rfloor}.$$
In particular $\chi_{\delta/2}(T^{\otimes m})\ge m^{3}$ for all large $m$, which is [[S41800]].

*Proof.* Let $N=\lfloor m/(A\log_2^4m)\rfloor$. If $N=0$ there is nothing to prove. Otherwise $N\le m$ and $\epsilon_1=\delta/(2N)\le\frac12$. By Proposition A on $q=3j$ qubits there are $\theta$ and a circuit $C_1$ with at most $t_1=A_{3j}\log_2^4(2N/\delta)$ $T$ gates and $\|C_1|0\rangle-e^{i\theta}\Psi\|\le\delta/(2N)$. For unit vectors $\|a_1\otimes\dots\otimes a_N-b_1\otimes\dots\otimes b_N\|\le\sum_i\|a_i-b_i\|$, so $C=C_1^{\otimes N}$ has $\|C|0\rangle-e^{iN\theta}\Psi^{\otimes N}\|\le\delta/2$ and $Nt_1$ $T$ gates. Since $\log_2m\ge1$ and $N\le m$, $\log_2(2N/\delta)\le\log_2m+\log_2(2/\delta)\le(1+\log_2(2/\delta))\log_2m$, so $Nt_1\le NA\log_2^4m\le m$. Hence $\tau_{\delta/2}(e^{iN\theta}\Psi^{\otimes N})\le m$.

By [[S41577]] with $\psi=e^{iN\theta}\Psi^{\otimes N}$ and $\delta_1=\epsilon=\delta/2$: $\chi_{\delta/2}(T^{\otimes m})\ge\chi_\delta(e^{iN\theta}\Psi^{\otimes N})$. A phase does not change $\chi_\delta$ ([[S0040]]: capture is unchanged), and $\chi_\delta(\Psi^{\otimes N})\ge\rho^N$ by the first clause of [[S41576]].

For the last sentence: $N\ge m/(A\log_2^4m)-1$, and $m/(A\log_2^4m)-1\ge3\log_2m/\log_2\rho$ for all large $m$, so $\rho^N\ge m^3$. $\square$

## Remarks

1. With the Ross–Selinger bound $O(\log(1/\epsilon))$ in place of Solovay–Kitaev the exponent $4$ becomes $1$, as in the Description of [[S41576]]. Solovay–Kitaev is used here because it is unconditional and textbook.
2. For an exact Clifford+$T$ witness the third clause of [[S41576]] already gives $\rho^{\lfloor m/t\rfloor}$, with no logarithm.
3. Nothing here says anything about whether RG holds.
