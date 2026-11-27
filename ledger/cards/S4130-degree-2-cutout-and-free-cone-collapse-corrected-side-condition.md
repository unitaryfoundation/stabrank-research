---
id: S4130
aliases: [S4130]
kind: theorem
title: Degree-2 cut-out and free-cone collapse versus lower-shell incidence on 1-, 2-, 3-cells, corrected side condition
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S2142, S2560, S2562, S2740, S2741]
assumes: []
concludes: []
related: [S2742, S2421, S2568, S2746, S3041, S4135]
proofs: [attacks/round31-argon/23-lower-weight-shells-pinning.md, attacks/round36-referee/referee-N08.md, attacks/round35-repair/referee-R13.md]
referees: [attacks/round36-referee/referee-N34.md]
superseded_by:
tags: [round36, Dicke, degree-2-polynomial, free-cone-collapse, lower-shell-incidence]
lean:
statement_sha: 1aa1a6ac41c4d076
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 3$), fix $T_* \ge k$, and let $H = \{l \in [M] : \dim A_l > T_*\}$ and $U_{\le T_*} = \bigcup_{l \notin H} A_l$. Let $T \subseteq H$ have size $|T| \in \{1, 2, 3\}$ with $0 \in A_T$ and free coordinate cone $C_0(A_T) = \bigcap_{l \in T} C_0(A_l)$ ([[S2560]]) of size $s_0 = s_0(A_T)$. Put $g_T^H(y) := \sum_{l \in T} c_l \tau_l(y)$ on $A_T$, $C_T^H := A_T \setminus \bigcup_{l' \in H \setminus T} A_{l'}$, $\mathcal{Q}_0(A_T) := \mathbb{F}_2^{C_0(A_T)} \times \{0\} \cong \mathbb{F}_2^{s_0}$, $Z_T := \{y \in \mathcal{Q}_0(A_T) : g_T^H(y) = 0\}$, $\Lambda_k^{\mathrm{cone}}(A_T) := \mathcal{Q}_0(A_T) \cap \Lambda_k$ and $\Lambda_k^{\mathrm{rest}}(A_T) := (A_T \cap \Lambda_k) \setminus \Lambda_k^{\mathrm{cone}}(A_T)$. Then:

1. **(Degree-$\le 2$ cut-out):** There exist $r \le |T|$ polynomials $P_{T,1}, \dots, P_{T,r} : \mathcal{Q}_0(A_T) \to \mathbb{F}_2$ of $\mathbb{F}_2$-degree at most $2$ such that $Z_T = \{y \in \mathcal{Q}_0(A_T) : P_{T,1}(y) = \dots = P_{T,r}(y) = 0\}$. The same holds for the zero locus of $g_T^H$ on all of $A_T \cong \mathbb{F}_2^{\dim A_T}$, and there the hypothesis $0 \in A_T$ is not needed. If $g_T^H|_{\mathcal{Q}_0(A_T)} \not\equiv 0$, then $|\{y \in \mathcal{Q}_0(A_T) : g_T^H(y) \ne 0\}| \ge \frac{1}{4} 2^{s_0}$.

2. **(Free-cone layer bound by weight-1 and weight-2 external punctures):** For $w \in \{0, 1, 2\}$ let
   $$W_w^{\mathrm{ext}}(A_T) := \Big|\big(\mathcal{Q}_0(A_T) \cap \Lambda_w\big) \cap \Big(U_{\le T_*} \cup \bigcup_{l' \in H \setminus T} A_{l'}\Big)\Big|.$$
   - At $k = 5$, unconditionally, even if $W_0^{\mathrm{ext}}(A_T) = 1$:
     $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_5^{\mathrm{cone}}(A_T)\big| \le W_1^{\mathrm{ext}}(A_T) \binom{s_0 - 1}{4} + W_2^{\mathrm{ext}}(A_T) \binom{s_0 - 2}{3}.$$
   - At $k = 3$, whenever $0 \in C_T^H \setminus U_{\le T_*}$, i.e. $W_0^{\mathrm{ext}}(A_T) = 0$:
     $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_3^{\mathrm{cone}}(A_T)\big| \le W_1^{\mathrm{ext}}(A_T) \binom{s_0 - 1}{2} + W_2^{\mathrm{ext}}(A_T) (s_0 - 2).$$

3. **(Complete free-cone collapse):** Suppose $W_1^{\mathrm{ext}}(A_T) = W_2^{\mathrm{ext}}(A_T) = 0$, and in addition $W_0^{\mathrm{ext}}(A_T) = 0$ if $k \equiv 0, 3 \pmod 4$. Then $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k^{\mathrm{cone}}(A_T) = \emptyset$, and hence
   $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k\big| \le \big|\Lambda_k^{\mathrm{rest}}(A_T)\big| \le \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right) s_{\max}(A_T)\right) D_{k-1}(\dim A_T).$$

## Description

Successor of S2742. Clause 3 of S2742 asked for $W_0^{\mathrm{ext}}(A_T) = 0$ only at $k = 3$ and is false at $k = 4$: N08 gives a 13-flat decomposition on $\mathbb{F}_2^5$ with $W_1^{\mathrm{ext}} = W_2^{\mathrm{ext}} = 0$ whose cell meets all 5 points of $\Lambda_4$. The side condition is corrected to $k \equiv 0, 3 \pmod 4$, the exact condition under which the proof needs the origin. Clauses 1 and 2 are unchanged, except that clause 1 now says outright that on $A_T$ the origin is not needed (R13), which is how S3042 uses it. Symbols left undefined in S2742 are defined here.

Proof. Clause 1: on $A_T$ the relative phases are $\mathbb{Z}_4$-quadratic (S2142), the low bit has degree $\le 1$ and the high bit degree $\le 2$, and S2741(1) lists the cases. N08 repairs one slip: for $|T| = 3$ with a single solution there are four equations, and $\ell_1 = \ell_2 = 0$ is the single equation $\ell_1 + \ell_2 + \ell_1\ell_2 = 0$ of degree 2, so $r = 3$. The density is Reed-Muller distance. Clause 2: a point of $\mathcal{Q}_0(A_T) \cap \Lambda_w$, $w \le 2$, with $g_T^H \ne 0$ is externally covered; apply S2741(3) at $k = 5$ and S2741(2) at $k = 3$. Clause 3: the same step by S2741(3) when $k \equiv 1, 2 \pmod 4$ and by S2741(2) when $W_0^{\mathrm{ext}}(A_T) = 0$; the last bound is S2562(1) minus $|\Lambda_k^{\mathrm{cone}}(A_T)| = \binom{s_0}{k}$.

$\mathcal{Q}_0(A_T) \subseteq A_T$ follows from S2560(1), so S2568 is not needed. S0047 and S2421 are never invoked (N08).

## Evidence

- `attacks/round31-argon/23-lower-weight-shells-pinning.md`, Theorem 3.1.
- `attacks/round36-referee/referee-N08.md`, sections 2 and 4 (S2742): clauses that stand, counterexample, repair of clause 1.
- `attacks/round35-repair/referee-R13.md`, S3042 note: the origin is not needed on a coset.

## History

- 2026-10-30 created in round 36 by agent Z6, successor of S2742.
- 2026-10-30 Successor of S2742 with the side condition of clause 3 corrected to $k$ congruent to 0, 3 mod 4; attacks/round36-referee/Z6-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N34.md`): Correct. $r \le 3$ by OR-ing two linear equations; clause 2 from S2741(2),(3); side condition $k \equiv 0, 3$ is exactly when S2741(3) is unavailable; last bound is S2562(1). |
