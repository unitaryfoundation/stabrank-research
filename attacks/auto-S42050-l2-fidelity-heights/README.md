# auto-S42050-l2-fidelity-heights (agent A, run 7)

Card attacked: [[S42050]] (Q RATES, live; one refereed hop to [[S41810]] through [[S42051]]). It asks whether finitely many $\lambda\in\mathbb Q(\zeta_8)$ with $\delta_\lambda<1/2$ can have $\sum_\lambda\delta_\lambda>1-\alpha\theta=0.80264$ and $h(\delta_\lambda)+0.014\,r(\lambda)<A=0.02298134$.

Reserved ids: S42980 to S43019 (above S42979, the highest block reserved by an open pull request, PR 89).

## Why this card, and what is different

Run 4 ([[S42052]], [[S42049]]) bounded $r(\lambda)\ge\max(1,\log_2H(\lambda))$ with the Weil height $H$. That bound comes from a sup-norm estimate: every amplitude is a sum of at most $2^m$ roots of unity. With it, the census leaves a budget well above $0.80264$, so S42050 stays open. Run 6 ([[S42780]], [[S42781]]) found no amortisation for codes with at most two generators.

## Method

Two sharper estimates on the same amplitudes, both available through the normal form [[S42780]] (a Clifford $C$ on exactly $m$ qubits, entries in $2^{-r/2}\{0,\pm1,\pm i\}$, $r\le m$):
1. **L2 (whole vector).** $\|\sigma(u)\|^2\le2^m$ for every Galois embedding $\sigma$. With $u_y=c\lambda^{|y|}$ this gives $|\sigma c|^2(1+|\sigma\lambda|^2)^l\le2^m$, a projective $L^2$ height in place of the max height.
2. **Fidelity (one coordinate).** Each amplitude is $\langle\phi|T^{\otimes m}\rangle$ for a stabilizer state $\phi$, so $|u_y|^2\le2^m\cos^{2m}(\pi/8)$ (NORM-BASED: multiplicative stabilizer fidelity of $T^{\otimes m}$).

Combined with $\beta^l\mid 2^{r/2}c$ (integrality at every prime), each bound gives $m/l\ge\rho^*(\lambda)$ with $\rho^*\ge\log_2H$. Then:
- **Orbit.** $r$ is invariant under the 48 Clifford symmetries, so take the maximum of $\rho^*$ over the orbit.
- **Census.** Redo the census of S42049 with the new bound. If the budget $\sum_\lambda h^{-1}(\max(0,A-0.014\,\mathrm{LB}(\lambda)))$ is at most $0.80264$, S42050 is answered **No**. Otherwise card the sharper rate bound and the new count as a barrier.

## Log

- 2026-12-02: claim opened.
