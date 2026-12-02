# auto-S42050-code-postselection (agent A, run 6)

Card attacked: [[S42050]] (Q RATES). It asks whether there are enough $\lambda\in\mathbb Q(\zeta_8)$ whose power states $P_\lambda^{\otimes l}$, $P_\lambda=|0\rangle+\lambda|1\rangle$, have amortised exact $T$-rate below $1.6415$. A yes gives [[S41810]] through the refereed reduction [[S42051]], so the card is live on a one-hop chain to a goal.

Reserved ids: S42780 to S42819 (agent A). They lie above S42779, the highest id reserved by an open pull request (PR 77).

## Why this card, and what is different from the last attempt

The previous run (S42053, merged in PR 70) ruled out blocks of length 2 by brute force over all $(m+l)$-qubit stabilizer states. That method dies at 7 qubits ($8\cdot10^{10}$ states). The next decisive case is $m_3(\lambda)\le4$.

## Method

1. **Normal form (to prove).** Every stabilizer state on $A|B$ is local-Clifford equivalent to $r$ Bell pairs with $|0\rangle$ on the remaining qubits (Fattal, Cubitt, Yamamoto, Bravyi, Chuang, quant-ph/0406168). By nullity, an output proportional to $P_\lambda^{\otimes l}$ forces $r=l$. Hence
   $m_l(\lambda)\le m$ iff some Clifford $C$ has $(\langle0^{m-l}|\otimes I)\,C\,|T\rangle^{\otimes m}$ Clifford-equivalent to $P_\lambda^{\otimes l}$.
   Equivalently, $T^{\otimes m}$ is projected onto a stabilizer code with $m-l$ generators and then decoded. This is the Campbell–Browne normal form of distillation protocols (arXiv:0908.0838), to be checked.
2. **Spectrum test.** The squared Pauli spectrum $\{\langle Q\rangle^2\}$ is a Clifford invariant. For $P_\lambda^{\otimes l}$ it is the product of the single-qubit spectra $\{1,a,b,c\}$, with $(a,b,c)$ the squared Bloch components. The test is to compute the logical spectrum of the projected state and check whether it factorises.
3. **Search.** The search space is (number of codes) $\times$ (one spectrum each), not all stabilizer states. Cases with $m-l=1$ cost only $2(4^m-1)$ codes for every $m$; $(m,l)=(6,4)$ costs about $5.6\cdot10^6$ codes.

## Log

- 2026-12-02: claim opened.
