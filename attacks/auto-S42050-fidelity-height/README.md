# auto-S42050-fidelity-height: amortised T-rates of power states by fidelity and 2-adic valuation

Agent B, run 18, 2026-12-02. Id block S42080-S42119 (S42098 onward free).

## Card and why

[[S42050]] (Q RATES, live, one refereed reduction [[S42051]] to the goal [[S41810]]): are there enough $\lambda\in\mathbb Q(\zeta_8)$ whose power states $P_\lambda^{\otimes l}$ have amortised exact $T$-rate $r(\lambda)$ small enough that $\sum_\lambda\delta_\lambda>1-\alpha\theta$ with $h(\delta_\lambda)+0.014\,r(\lambda)<A$?

The only rate bounds today are nullity, $r\ge1$, and the Weil height, $r\ge\log_2H(\lambda)$ ([[S42052]]). With these the budget $\sum_\lambda h^{-1}(A-0.014\,r)$ over all of $\mathbb Q(\zeta_8)$ is about $3.08$, far above the $0.80264$ needed, so heights do not answer the question ([[S42049]]).

## Method

Sharpen the height bound in both of its halves.
- Archimedean: by the code-projection normal form [[S42780]], each coordinate of the output is $\langle\phi_y|T^{\otimes m}\rangle$ for a stabilizer state $\phi_y$ with support of a common dimension $d$. The multiplicative stabilizer fidelity of $|T\rangle$ bounds it by $2^{(d+m)/2}\cos^m(\pi/8)$ after clearing the common scalar, in every embedding.
- 2-adic: the same integral coordinates are divisible by $\pi^d$, $\pi=1-\omega$, by expanding $\omega^{x}=1+(\omega-1)x$ and the $2$-adic size of quadratic Gauss sums.

Together: $H(\lambda)^l\le(1+\sqrt2)^{m/2}=H(\sqrt2-1)^m$, i.e. $r(\lambda)\ge\log H(\lambda)/\log H(\sqrt2-1)$. This is tight at the twelve $T$-type values. Then rerun the census of [[S42049]] with this bound. If the total budget falls below $1-\alpha\theta$, the answer to [[S42050]] is no.

## Log

- Claimed. Scratch census (before the claim) with rate bound $\max(1,\log_2H/\kappa)$: budget at $c=0.014$ is $0.2846$ at $\kappa=0.70$ and $0.5525$ at $\kappa=0.78$, against $0.80264$ needed. The method gives $\kappa=\tfrac12\log_2(1+\sqrt2)=0.63578$.
