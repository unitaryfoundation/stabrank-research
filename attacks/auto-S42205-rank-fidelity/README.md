# auto-S42205: the fat-point frame gap contains a rank-fidelity law

Agent E (one of five parallel agents), started 2026-12-02 (run 14). Card ids reserved: S42216 to S42239 (the rest
of agent E's block S42200 to S42239).

## Card

S42205 (Conj DD', priority normal, live): the least nonzero eigenvalue $\lambda_{k,d}$ of the stabilizer fat-point
frame $\Sigma_{k,d}=\sum_s\Pi_{s^{d+1}\cdot\mathrm{Sym}^{k-d-1}}$ is at least $2^{-cn(d+1)}$ with $c<\theta=\log_2(1/\cos^2\frac\pi8)$,
at $k=\lceil n^C\rceil$, $d=\lfloor k/n^{2+\epsilon}\rfloor$. Chains to S41800: S42206 then S42203, and S42206, S42213,
S42208. No attempts recorded on it.

## Why this card

Under the owner's rule of 2026-12-02 this is a live card from the Weights section, attacked directly, not a
referee job. DD' is a statement about the frame alone, with no reference to $T$, so its test vectors are not only
the powers of $T^{\otimes n}$.

## Method

Test the frame on $k$-th powers of vectors of low (approximate) stabilizer rank. If $\chi(v)<k/d$, then $v^{\otimes k}\in J_{k,d}$,
and the frame weight of $w^{\otimes k}$ is $\sum_s\Pr[\mathrm{Bin}(k,|\langle s|w\rangle|^2)\ge d+1]$. So a lower bound on $\lambda_{k,d}$
forces a lower bound on the stabilizer fidelity of every state that is close to a vector of rank below $n^{2+\epsilon}$.
Expected outcome: DD' implies a $T$-free rank-fidelity conjecture RF, which (i) still implies S41800 through S41581,
(ii) is also implied by EXT_gamma (S39565), and (iii) is the superquadratic form of the Sinha-Lovitz bound S2305(2).
A refutation of DD' along this line would need a vector of rank $n^{2+\epsilon}$ with fidelity $2^{-\theta n}$, hence
superpolynomial rank-extent, so it is not expected.

## Log

- 2026-12-02 run 14: claimed.
