---
id: S2580
aliases: [S2580]
kind: theorem
title: unconditional high-deep truncated cell and affine-phase-cell layer slicing for all mu_0 >= 1
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0004, S0041, S0052, S0420, S0425, S0623, S2100, S2102, S2161, S2162, S2221, S2240, S2243, S2260]
assumes: []
concludes: []
related: [S2104, S2105, S2106, S2149, S2150, S2263, S4063]
proofs: [attacks/round31-argon/15-referee-round30-waves22-31.md#4-general-mu_0-high-deep-slicing-theorem-s2580]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: S4104
tags: [Dicke, 2-adic, cell-closure, slicing, general-k, deep-multiplicity, round31]
lean:
statement_sha: a974147e331b4fd3
---

## Statement

Let $n \ge k \ge 3$, $N = \binom{n}{k}$, $a_N = \lceil\log_2 N\rceil \le k\log_2 n + 1$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$. Fix an integer $\mu_0 \ge 1$ and a shallow valuation threshold $e_{\mathrm{sh}} \ge 0$ (default $e_{\mathrm{sh}} = 2$). Let $s_{\mu_4}(\mu_0)$ and $s_{\mathbb{R}}(\mu_0)$ denote the single-flat row-submatrix Smith ceilings of [[S0420]] (so $s_{\mu_4}(\mu_0) = 4$ for $2 \le \mu_0 \le 5$ by [[S0425]], [[S2161]] and $s_{\mu_4}(\mu_0) \le \lceil\mu_0\log_2\mu_0\rceil - (\mu_0-2)$ for all $\mu_0 \ge 2$; $s_{\mathbb{R}}(1)=0$, $s_{\mathbb{R}}(\mu_0) = 2\lceil\log_2\mu_0\rceil$ for $2 \le \mu_0 \le 7$ by [[S0425]], [[S2162]], $s_{\mathbb{R}}(8) = 10$ by [[S2221]], and $s_{\mathbb{R}}(\mu_0) \le \lceil\mu_0\log_2\mu_0\rceil - 2(\mu_0-2)$ for all $\mu_0 \ge 2$). Set
$$e_{\mathrm{cell}}(\mu_0) := e_{\mathrm{sh}} + s_{\mu_4}(\mu_0), \qquad e_{\mathrm{acell}}(\mu_0) := e_{\mathrm{sh}} + s_{\mathbb{R}}(\mu_0),$$
and for $e_* \in \{e_{\mathrm{cell}}(\mu_0), e_{\mathrm{acell}}(\mu_0)\}$ set the dimension threshold
$$T_*(\mu_0) := a_N + \left\lceil \frac{k}{2}(e_* + 3)\right\rceil.$$
Partition $[M]$ into $L = \{l : \dim A_l \le T_*(\mu_0)\}$, $H_{\mathrm{sh}} = \{l : \dim A_l > T_*(\mu_0),\, v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}$, and $H_{\mathrm{deep}} = \{l : \dim A_l > T_*(\mu_0),\, v_\varpi(c_l) \le -(e_{\mathrm{sh}}+1)\}$, and let $U_{\le T_*(\mu_0)} = \bigcup_{l\in L} A_l$ and $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) = \{x\in\mathbb{F}_2^n : |T_{\mathrm{deep}}(x)| \ge \mu_0+1\}$. Then on the punctured domain $\Omega_{\mu_0} := \mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)} \cup \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$:

1. **(Punctured Cell and Affine-Phase-Cell Replacement):** Every 1-cell $C_{\{l\}}(H_{\mathrm{deep}}) \cap \Omega_{\mu_0}$ is empty ([[S2240]](2)). For every $T \subseteq H_{\mathrm{deep}}$ with $2 \le |T| \le \mu_0$, there is a stabilizer combination $\tilde{g}_T = \sum_{l\in T} \tilde{c}_{T,l}\tau_l|_{A_T}$ on the flat $A_T$ with $v_\varpi(\tilde{c}_{T,l}) \ge -e_{\mathrm{cell}}(\mu_0)$ that agrees with $\sum_{l\in T} c_l\tau_l$ at every point of $C_T(H_{\mathrm{deep}}) \cap \Omega_{\mu_0}$. Likewise, on each affine-phase sub-cell $A_{T,a}$ of [[S2260]] ($2 \le |T| \le \mu_0$, at most $2^{|T|-1}$ non-empty sub-flats per $T$), there is a real-ratio combination $\tilde{g}_{T,a} = \sum_{l\in T} \tilde{c}_{T,a,l}\tau_l|_{A_{T,a}}$ on $A_{T,a}$ with $v_\varpi(\tilde{c}_{T,a,l}) \ge -e_{\mathrm{acell}}(\mu_0)$ that agrees with $\sum_{l\in T} c_l\tau_l$ on $C_{T,a}(H_{\mathrm{deep}}) \cap \Omega_{\mu_0}$.
2. **(Truncated Möbius Flat Recombination Off $\Omega_{\mu_0}^c$):** Expanding $\mathbf{1}_{C_T(H_{\mathrm{deep}})}(x) = \sum_{T\subseteq S\subseteq H_{\mathrm{deep}},\, |S|\le \mu_0} (-1)^{|S\setminus T|} \mathbf{1}_{A_S}(x)$ on $\Omega_{\mu_0}$ ([[S2102]], [[S2260]]) and collecting terms by the flat $A_S$ (resp. $A_{S,b}$) yields an explicit stabilizer web $\widetilde{G}_H^{(\mu_0)}$ of global $\varpi$-adic depth at most $e_*$ supported on $\{A_l\}_{l\in H_{\mathrm{sh}}}$ together with the flats $\{A_S\}_{2\le |S|\le \mu_0}$ (at most $\sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}$ flats, or $\sum_{j=2}^{\mu_0} 2^{j-1}\binom{|H_{\mathrm{deep}}|}{j}$ flats $A_{S,b}$ in the affine-phase split) such that $\widetilde{G}_H^{(\mu_0)}(x) = \mathbf{1}_{\Lambda_k}(x)$ for every $x \in \Omega_{\mu_0}$.
3. **(Unconditional General-$\mu_0$ Layer Slicing Bound and Completion of [[S2150]]):** For any subset $E_{\mathrm{ov}} \subseteq \mathbb{F}_2^n$ containing $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}$, splitting the intersection flats of $\widetilde{G}_H^{(\mu_0)}$ at dimension $T_*(\mu_0)$ and applying [[S0052]] to the flats of dimension $> T_*(\mu_0)$ gives unconditionally:
   $$\binom{n}{k} \le \left(|L| + \sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}\right) D_k(T_*(\mu_0)) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n) \qquad (e_* = e_{\mathrm{cell}}(\mu_0)),$$
   and with $e_* = e_{\mathrm{acell}}(\mu_0)$ and $2^{j-1}\binom{|H_{\mathrm{deep}}|}{j}$ in place of $\binom{|H_{\mathrm{deep}}|}{j}$. In particular, if [[S2149]] holds for any $\mu_0 \ge 1$ and $k > 2\mu_0$, then $\chi(D^n_k) \ge n^{2+\epsilon}$ for all $0 < \epsilon < \frac{k}{2\mu_0}-1$ and large $n$, unconditionally proving [[S0622]] and [[S0023]] for every $\mu_0 \ge 1$.

## Description

Extends the $\mu_0 = 2$ unconditional pair-web slicing reduction of [[S2243]] and [[S2244]] to **every** multiplicity cutoff $\mu_0 \ge 1$, completing the proof of [[S2150]] (`S2149` $\implies$ `S0622` and `S0023`) for arbitrary $\mu_0 \ge 1$ without using the deprecated `S2144(3)` or the open conjecture [[S1908]].

Why the outside-layer obstruction of `S2144(3)` does not arise: instead of attempting to absorb the cell boundary $U_T = \bigcup_{T'\supsetneq T} A_{T'}$ into low-dimensional flats, we work directly on the punctured domain $\Omega_{\mu_0} = \mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)} \cup \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$. On $\Omega_{\mu_0}$:
- By [[S2240]](1), the deep sum $t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}(x)$ takes values in $\varpi^{-e_{\mathrm{sh}}} R$ everywhere on $\Omega_{\mu_0}$ (both on $\Lambda_k$ and outside $\Lambda_k$).
- On each punctured cell $C_T(H_{\mathrm{deep}}) \cap \Omega_{\mu_0}$ ($2 \le |T| \le \mu_0$), $t_{\mathrm{deep}}|_{C_T\cap\Omega_{\mu_0}} = \sum_{l\in T} c_l\tau_l|_{C_T\cap\Omega_{\mu_0}}$ is a linear combination of $|T|$ Clifford phases on the flat $A_T$ whose values on the subset of phase atoms $P_T^* \subseteq \mathcal{A}(B_T)$ meeting $C_T(H_{\mathrm{deep}}) \cap \Omega_{\mu_0}$ lie in $\varpi^{-e_{\mathrm{sh}}} R$. By the row-submatrix Smith bound [[S0420]] applied to $P_T^*$ (which requires no full-flat hypothesis and holds on any subset of atoms), there exists $\tilde{g}_T = \sum_{l\in T} \tilde{c}_{T,l}\tau_l|_{A_T}$ on the **entire** flat $A_T$ with $v_\varpi(\tilde{c}_{T,l}) \ge -(e_{\mathrm{sh}} + s_{\mu_4}(|T|))$ that agrees with $t_{\mathrm{deep}}$ on $C_T(H_{\mathrm{deep}}) \cap \Omega_{\mu_0}$.
- Substituting the truncated Boolean Möbius identity $\mathbf{1}_{C_T(H_{\mathrm{deep}})}(x) = \sum_{T\subseteq S\subseteq H_{\mathrm{deep}},\, |S|\le\mu_0} (-1)^{|S\setminus T|} \mathbf{1}_{A_S}(x)$ (which holds identically at every $x \in \Omega_{\mu_0}$ by [[S2102]]) expresses $t_{\mathrm{deep}}|_{\Omega_{\mu_0}}$ as a sum of flat-supported stabilizer pieces on $\{A_S\}_{2\le |S|\le\mu_0}$ with integer $\pm 1$ Möbius signs, preserving the $\varpi$-adic depth ceiling $e_{\mathrm{cell}}(\mu_0)$!
- Finally, any intersection flat $A_S$ with $\dim A_S \le T_*(\mu_0)$ contributes at most $D_k(T_*(\mu_0))$ layer points, while any intersection flat $A_S$ with $\dim A_S > T_*(\mu_0)$ has $\varpi$-adic depth $\le e_*$ and dimension exceeding the [[S0052]] threshold $T_*(\mu_0) = a_N + \lceil\frac{k}{2}(e_*+3)\rceil$, so [[S0052]] eliminates all high flats simultaneously.

## Evidence

`attacks/round31-argon/15-referee-round30-waves22-31.md` §4 (Theorem 4.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N03.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 15 to provide the explicit general-$\mu_0$ high-deep slicing bridge for [[S2150]], extending [[S2243]] and [[S2244]] from $\mu_0=2$ to all $\mu_0 \ge 1$.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: S2244 is the template only; $a_N$ here is layer-size. The display stands.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N03.md`): Wrong. Sealed $s_{\mu_4}(4)=4$ is false: an explicit $4\times4$ $\mu_4$ matrix has top exponent 5, and a legal decomposition forces $\tilde c=c$ at depth 5. The S2149 implication is also unproved. |
- 2026-10-30 Round 36: sealed $s_{\mu_4}=4$ fails at $\mu_0=4,5$, matrix ceiling 5; S4104 uses true ceilings and drops the S2149 implication. See attacks/round36-referee/Z3-report.md.
