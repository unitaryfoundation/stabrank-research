---
id: S3501
title: Pure-CZ simultaneous full-support reduction theorem with isotropic dichotomy
kind: theorem
status: deprecated
priority: high
tags: [Dicke, Clifford, stabilizer-rank, walsh-hadamard, full-support]
uses: [S2320, S2322, S3500]
related: [S2323, S2545, S0001, S0004]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4284
statement_sha: 4b831a5ec43e1006
---

## Statement

Let $|s\rangle \in (\mathbb{C}^2)^{\otimes n}$ be any $n$-qubit stabilizer state with phase-free stabilizer group $S_0 \le \overline{\mathcal{P}}_n$, initial support codimension $t_0$ ($|S_0 \cap \mathcal{Z}_n| = 2^{t_0}$), and $X$-projection $U = \pi_X(S_0)$ of dimension $d = n - t_0$. Define $N_{\mathrm{iso}}(S_0) := |\{[a,b] \in S_0 \setminus \mathcal{Z}_n : a \cdot b = 0\}|$. Then under $B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))$:
1. The expected post-Hadamard support factor is
   $$
   \mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))}\big[2^{t(H^{\otimes n} D_B |s\rangle)}\big] = 1 + 2^{1-n} N_{\mathrm{iso}}(S_0).
   $$
2. On $S_0$, the map $[a,b] \mapsto a \cdot b \pmod 2$ descends to an $\mathbb{F}_2$-linear functional $f(a) = a \cdot (Q_0 a) = \mathrm{diag}(Q_0) \cdot a \pmod 2$ on $U$. Either:
   - (Case A, isotropic/real phase on $U$): $f \equiv 0$, $N_{\mathrm{iso}}(S_0) = 2^n - 2^{t_0}$, and $\mathbb{E}_{B \in \mathrm{Alt}_n}[2^t] = 3 - 2^{1 + t_0 - n} < 3$; or
   - (Case B, non-isotropic phase on $U$): $f \not\equiv 0$, $N_{\mathrm{iso}}(S_0) = 2^{n-1} - 2^{t_0}$, and $\mathbb{E}_{B \in \mathrm{Alt}_n}[2^t] = 2 - 2^{1 + t_0 - n} < 2$.
3. For any $M$ stabilizer states $|s_1\rangle, \dots, |s_M\rangle$ (with $M_{\mathrm{real}}$ in Case A), there exists a pure-$CZ$ circuit $D_B$ ($B \in \mathrm{Alt}_n(\mathbb{F}_2)$) such that $\sum_{l=1}^M 2^{t(H^{\otimes n} D_B |s_l\rangle)} \le 2M + M_{\mathrm{real}} - 1 \le 3M - 1$, embedding $H^{\otimes n} D_B |D^n_k\rangle$ (with strictly integer-valued unnormalized amplitudes $F_{B,k}(z) \in \mathbb{Z}$) into the span of at most $3M - 1$ full-support stabilizer states on $\mathbb{F}_2^n$.

## Proof

By `S2320` and `S2321`, $2^{t(H^{\otimes n} D_B |s\rangle)} = 1 + \sum_{[a,b] \in S_0 \setminus \mathcal{Z}_n} \mathbf{1}[B a = b]$. Taking expectations over $B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))$ via `S3500` yields $1 + 2^{1-n} N_{\mathrm{iso}}(S_0)$. Since $b \in Q_0 a + U^\perp$ for $a \in U$ and $a \cdot u^\perp = 0$ for all $u^\perp \in U^\perp$, $a \cdot b = a \cdot (Q_0 a) \pmod 2$ is linear on $U$, giving either $|\ker(f)| = 2^d$ (Case A) or $|\ker(f)| = 2^{d-1}$ (Case B), with $2^{t_0}$ lifts per $a \in \ker(f)$. Linearity of expectation over $l=1,\dots,M$ and `S2322` yield Claim 3.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13): verdict Minor: claims 1-2 verified; claim 3 should assume the $s_l$ decompose $D^n_k$; counting identity is S2322's Status unchanged.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N97.md`): Overclaimed. Claim 3 omits the hypothesis that the Dicke state lies in the span of the $s_l$, and $k$ is unbound. The route proves only the span of the $H^{\otimes n}D_Bs_l$. Claims 1, 2 and the inequality hold. |
- 2026-10-31 Per attacks/round36-referee/referee-N97.md, S2321 is never invoked: $\mathrm{Alt}_n$ needs S3500, and the count is in S2322's Description.
- 2026-10-31 Round 36: Overclaimed (attacks/round36-referee/referee-N97.md): the Dicke clause lacked a span hypothesis and left $k$ unbound; corrected in S4284, see attacks/round36-referee/Y12-report.md.
