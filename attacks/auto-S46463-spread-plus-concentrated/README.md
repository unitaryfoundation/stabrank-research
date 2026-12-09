# S46463 (FF) for lists mixing spread terms with concentrated groups

Agent E, claim opened 2026-12-09 (run 142). Reserved ids S47540-S47579.

## 01 Claim

**Card.** [[S46463]] Conj FF: the Friedrichs gap between the container $U_r$ and any span of $k=o(n^2/\log n)$ stabilizer states is at least $2^{-\delta n}$, for some $\delta<0.1023$. FF gives mixed LOWCAP [[S46465]] through [[S46464]].

**Known cases.**
- [[S47340]]: spread lists, where the sum of $2^{\text{support codimension}}$ is small in every basis.
- [[S47380]]: lists concentrated in one basis.
- [[S47420]]: lists split into X-, Y- and Z-concentrated groups.
- The Attempts on S46463 name the next case: spread terms *together with* concentrated ones.

**Method.** Let $A$ be the span of the spread group and $B$ the span of the concentrated groups.
1. Every vector of $A$ has flat amplitudes in each Pauli basis, by the $\ell^\infty$ bound of [[S2303]](2).
2. Every vector of $B$ is a sum of nearly orthogonal pieces, each supported on few points of its own basis (mutually unbiased bases).
3. So the cosine $\kappa'$ between $A$ and $B$ is about $2^{-n/2+o(n)}$.
4. With $\|P_{U_r}a\|^2\le\epsilon_S\|a\|^2$ from [[S47340]] and the gap $\mu_B$ of [[S47420]], an elementary argument gives $\mu(U_r,A+B)\ge(\mu_B-\kappa'-\epsilon_S)/(\sqrt{1+\kappa'}+\sqrt{\epsilon_S})^2$ and $U_r\cap(A+B)=U_r\cap B$.

**Still open after this.** Terms that are neither spread nor concentrated, such as $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$.

## Log

- Run 142: the claim was opened and S47540 carded (proved, proof `02-proof-spread-plus-concentrated.md`).
  - The spread span is flat in every basis, so its cosine with the concentrated span is $\kappa'\approx2^{-n/2}$.
  - Its container mass is $\epsilon_S$ ([[S47340]]).
  - The gap of [[S47420]] survives: $\mu\ge(\mu_B-\kappa'-\epsilon_S)/(\sqrt{1+\kappa'}+\sqrt{\epsilon_S})^2$.
  - A fresh referee has been launched.
