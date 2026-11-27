---
id: S4104
aliases: [S4104]
kind: theorem
title: High-deep truncated cell and affine-phase-cell layer slicing for all mu_0 >= 1 with true Smith ceilings
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0004, S0041, S0047, S0420, S2240, S2260, S4170, S4240]
assumes: []
concludes: []
related: [S2580, S2149, S2150, S2243, S4063, S0425, S2161, S2162, S2221]
proofs: [attacks/round31-argon/15-referee-round30-waves22-31.md#4-general-mu_0-high-deep-slicing-theorem-s2580, attacks/round36-referee/referee-N03.md]
referees: [attacks/round36-referee/referee-N89.md]
superseded_by:
tags: [Dicke, 2-adic, cell-closure, slicing, general-k, deep-multiplicity]
lean:
statement_sha: 4aad1b81ce42eccf
---

## Statement

Let $n \ge k \ge 3$, $N = \binom{n}{k}$, $a_N = \lceil\log_2 N\rceil$, $R=\mathbb{Z}_{(2)}[i]$, $\varpi=1+i$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$ with $c_l\in\mathbb{Q}(i)$ and $\mu_4$-valued $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$ as in [[S2260]]. Fix integers $\mu_0 \ge 1$ and $e_{\mathrm{sh}} \ge 0$.

**Ceilings.** For a nonsingular square matrix $N'$ over $R$ let $d_{\mathrm{top}}(N')$ be its last invariant factor. For $m\ge1$ let $s_{\mu_4}(m)$, resp. $s_{\mathbb{R}}(m)$, be the maximum of $v_\varpi(d_{\mathrm{top}}(N'))$ over nonsingular $r\times r$ matrices $N'$ with $r\le m$ and entries in $\mu_4$, resp. in $\{\pm1\}$. Then $s_{\mu_4}(1)=s_{\mathbb{R}}(1)=0$, and for $m\ge2$,
$$s_{\mu_4}(m)\le\lceil m\log_2m\rceil-(m-2),\qquad s_{\mathbb{R}}(m)\le\lceil m\log_2m\rceil-2(m-2).$$
Let $\hat s_{\mu_4}\ge s_{\mu_4}(\mu_0)$ and $\hat s_{\mathbb{R}}\ge s_{\mathbb{R}}(\mu_0)$ be any integers, and set $e_{\mathrm{cell}} := e_{\mathrm{sh}} + \hat s_{\mu_4}$, $e_{\mathrm{acell}} := e_{\mathrm{sh}} + \hat s_{\mathbb{R}}$. Fix $e_* \in \{e_{\mathrm{cell}}, e_{\mathrm{acell}}\}$ and set $T_*(\mu_0) := a_N + \lceil \frac{k}{2}(e_* + 3)\rceil$.

**Cells.** Let $L = \{l : \dim A_l \le T_*(\mu_0)\}$, $H_{\mathrm{sh}} = \{l : \dim A_l > T_*(\mu_0),\, v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}$, $H_{\mathrm{deep}} = \{l : \dim A_l > T_*(\mu_0),\, v_\varpi(c_l) \le -(e_{\mathrm{sh}}+1)\}$, $U_{\le T_*(\mu_0)} = \bigcup_{l\in L} A_l$, $T_{\mathrm{deep}}(x)=\{l\in H_{\mathrm{deep}}:x\in A_l\}$, $C_T=\{x:T_{\mathrm{deep}}(x)=T\}$, $\mathrm{Ov}_{\mu_0+1} = \{x : |T_{\mathrm{deep}}(x)| \ge \mu_0+1\}$ and $\Omega_{\mu_0} := \mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)} \cup \mathrm{Ov}_{\mu_0+1})$. For $T\subseteq H_{\mathrm{deep}}$ with least element $l_T$ and $a\in\mathbb{F}_2^{T\setminus\{l_T\}}$ let $A_{T,a}=\{x\in A_T:\lambda_l(x)+\lambda_{l_T}(x)=a_l\ \forall l\in T\setminus\{l_T\}\}$ and $C_{T,a}=C_T\cap A_{T,a}$. There are at most $2^{|T|-1}$ non-empty $A_{T,a}$, and on each one every ratio $\bar\tau_{l_T}\tau_l$ is a constant in $\mu_4$ times a $\{\pm1\}$-valued function. Then:

1. **(Punctured Cell and Affine-Phase-Cell Replacement):** Every $C_{\{l\}} \cap \Omega_{\mu_0}$ is empty. For every $T \subseteq H_{\mathrm{deep}}$ with $2 \le |T| \le \mu_0$ there is a combination $\tilde{g}_T = \sum_{l\in T} \tilde{c}_{T,l}\tau_l|_{A_T}$ with $v_\varpi(\tilde{c}_{T,l}) \ge -e_{\mathrm{cell}}$ that agrees with $\sum_{l\in T} c_l\tau_l$ at every point of $C_T \cap \Omega_{\mu_0}$. Likewise for each $a$ there is $\tilde{g}_{T,a} = \sum_{l\in T} \tilde{c}_{T,a,l}\tau_l|_{A_{T,a}}$ with $v_\varpi(\tilde{c}_{T,a,l}) \ge -e_{\mathrm{acell}}$ that agrees with $\sum_{l\in T} c_l\tau_l$ on $C_{T,a} \cap \Omega_{\mu_0}$.
2. **(Truncated Moebius Recombination):** For $x\in\Omega_{\mu_0}$ and $T\subseteq H_{\mathrm{deep}}$ with $|T|\le\mu_0$, $\mathbf{1}_{C_T}(x) = \sum_{T\subseteq S\subseteq H_{\mathrm{deep}},\, |S|\le \mu_0} (-1)^{|S\setminus T|} \mathbf{1}_{A_S}(x)$. Collecting terms by flat gives a stabilizer web $\widetilde{G}^{(\mu_0)}$ with $\widetilde{G}^{(\mu_0)}(x) = \mathbf{1}_{\Lambda_k}(x)$ for every $x \in \Omega_{\mu_0}$, of $\varpi$-adic depth at most $e_*$, supported on $\{A_l\}_{l\in H_{\mathrm{sh}}}$ together with: for $e_*=e_{\mathrm{cell}}$, the flats $A_S$, $2\le |S|\le \mu_0$, at most $\sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}$ of them; for $e_*=e_{\mathrm{acell}}$, the flats $A_{S,b}$, at most $\sum_{j=2}^{\mu_0} 2^{j-1}\binom{|H_{\mathrm{deep}}|}{j}$ of them.
3. **(Layer Slicing Bound):** For any $E_{\mathrm{ov}} \subseteq \mathbb{F}_2^n$ containing $\mathrm{Ov}_{\mu_0+1} \setminus U_{\le T_*(\mu_0)}$,
   $$\binom{n}{k} \le \left(|L| + \sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}\right) D_k(T_*(\mu_0)) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n) \qquad (e_* = e_{\mathrm{cell}}),$$
   and the same with $2^{j-1}\binom{|H_{\mathrm{deep}}|}{j}$ in place of $\binom{|H_{\mathrm{deep}}|}{j}$ when $e_* = e_{\mathrm{acell}}$.

## Description

Successor of [[S2580]]. Same mechanism, three changes.

(a) The ceilings. S2580 sealed $s_{\mu_4}(\mu_0)=4$ for $2\le\mu_0\le5$, citing [[S0425]] and [[S2161]]. Those bound $a_{\max}$, which [[S0420]] places below $v(d_M)$, so the citation runs the wrong way. The matrix ceiling at order 4 is 5: the explicit $\mu_4$ matrix $N'$ of `attacks/round36-referee/referee-N03.md` has Smith exponents $(0,1,1,5)$, and a legal decomposition at $n=24$, $k=3$, $\mu_0=4$, $e_{\mathrm{sh}}=0$ forces $\tilde c=c$ at depth 5 on four points of $\Omega_{\mu_0}$. So clause 1 is false with $4$ at $\mu_0=4,5$. The sealed real value $s_{\mathbb{R}}(7)=6$ is unproved and disagrees with [[S2162]](1). Now the ceilings are defined as what the proof needs, and any proved upper bound may be used: the displayed formulas for all $m$, or sharper ones such as $s_{\mu_4}(4)\le5$ ([[S0425]]), $s_{\mathbb{R}}(7)\le8$ ([[S2162]](1)), $s_{\mathbb{R}}(8)\le10$ ([[S2221]](1)). The formulas are [[S0420]] with Hadamard: $v(\det N')\le r\log_2r$, $d_1=1$, and $v(d_j)\ge1$ (resp. $2$) for $j\ge2$.

(b) The implication is removed. The last sentence of S2580 clause 3, that [[S2149]] gives [[S0622]] and [[S0023]] "unconditionally", is not proved: the proof needs a Hilbert bound $h_{E_{\mathrm{ov}}}(k)\le\frac12\binom nk$ on the overlap in $\mathbb{F}_2^n$, while [[S2149]] bounds multiplicity on layer points. That step stays open in [[S2150]]; see [[S4063]].

(c) The sub-flats are the relative-parity ones, as the proof always used; the $2^{r_\lambda(T)}$ of [[S2260]] counts absolute parities. On $A_{T,a}$ the ratio $i^{\lambda_l-\lambda_{l_T}}$ is $1$ if $a_l=0$ and $\pm i$ if $a_l=1$. For $S\supseteq T$ the sub-flats $A_{S,b}$ refine $A_S\cap A_{T,a}$, which is what the recombination needs.

Proof of clause 1: on $C_T\cap\Omega_{\mu_0}$, [[S2240]](1) gives $\sum_{l\in T}c_l\tau_l\in\varpi^{-e_{\mathrm{sh}}}R$. Take a maximal nonsingular $r\times r$ submatrix $N'$ of the value matrix, $r\le|T|\le\mu_0$, and solve on it: the valuation loss is at most $v_\varpi(d_{\mathrm{top}}(N'))$, and other rows follow by rank. 1-cells are empty by [[S2240]](2). Clause 2 is the Boolean identity of [[S2102]] at points with $|T_{\mathrm{deep}}(x)|\le\mu_0$. Clause 3 splits the flats at dimension $T_*(\mu_0)$ and applies [[S0052]], [[S0620]] off the union of the low flats and $E_{\mathrm{ov}}$, then [[S0047]] to count. The term $D_{k-1}(n)$ is slack, kept so that this is a drop-in display.

`uses`: [[S2100]], [[S2243]] were never invoked. [[S0620]], [[S0047]] were invoked and unlisted. [[S0623]] served only the removed implication. [[S0425]], [[S2161]], [[S2162]], [[S2221]] gave the old ceiling values and are now optional inputs, so they moved to `related`.

## Evidence

Route: `attacks/round31-argon/15-referee-round30-waves22-31.md`, Section 4, Theorem 4.1. Referee: `attacks/round36-referee/referee-N03.md`, Sections 2 and 4 (S2580): row-submatrix inversion, Moebius recombination and the [[S0052]] pairing checked; counterexample to the sealed ceiling.

## History

- 2026-10-30 created in round 36 by agent Z3 as successor of S2580.
- 2026-10-30 Successor of S2580, true ceilings, S2149 implication dropped; attacks/round36-referee/Z3-report.md.
- 2026-10-30 $k\ge3$: clause 3 is S4170(3); attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N89.md`): Correct. Ceilings re-derived (S0420 minors, Hadamard, monotone in $r$). Row-submatrix solve, Moebius identity, relative-parity refinement and S4170(3) off $U^{\mathrm{cell}}\cup E_{\mathrm{ov}}$ all check; $D_{k-1}(n)$ is slack. 
- 2026-10-31 Per attacks/round36-referee/referee-N89.md, S0620 concerns a span containing the layer, not a web equal to it off $E$; the step is S4170(3).
- 2026-10-31 Clause 2 uses the Boolean truncation identity only, kept in S4240; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
