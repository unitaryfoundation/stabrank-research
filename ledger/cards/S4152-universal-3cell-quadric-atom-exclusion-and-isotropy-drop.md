---
id: S4152
aliases: [S4152]
kind: theorem
title: Universal 3-cell quadric-atom exclusion and isotropic dimension drop for almost pure 3-cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S2240, S2342, S2403, S2860, S3681, S3684, S3680]
assumes: []
concludes: []
related: [S2861, S3680, S3683, S3689]
proofs: [attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md, attacks/round36-referee/referee-N13.md]
referees: [attacks/round36-referee/referee-N81.md]
superseded_by:
tags: [round36, deep-3-cell, symplectic-rank-obstruction, quadric-atom, 4-overlap-forcing, isotropic-subflat]
lean:
statement_sha: 6990d566a6dc3086
---

## Statement

In the setting of `S2240`, `S2342` and `S2860`, let $l_1 \ne l_2 \in H_{=E}$ ($E \ge e_{\mathrm{sh}} + 3$) be $\varpi^3$-normalized deep pieces ($c_{l_j} = \varpi^{-E}(1 + \varpi^3 r_{l_j})$, so $\zeta_{12} = -1$) with relative symplectic rank $2r_{12}$ on $A_{12} = A_{l_1} \cap A_{l_2}$, and put $\gamma := \mathrm{codim}_{W_{12}}(W_{12}^0) \in \{0, 1\}$. Let $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ have depth $e_3$, gap $\delta := E - e_3$ and non-empty $A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3}$, and put $c := \mathrm{codim}_{A_{12}}(A_{123})$ and $X := C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$. Then $A_{123} \setminus X = A_{123} \cap (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}))$, and:
1. **(Atom exclusion.)** If $\delta \le 0$ then $X = \emptyset$. If $\delta \ge 1$ there are $a_\delta, b_\delta \in \{0, 1\}$ and an affine-linear $\ell'_\delta : A_{12} \to \mathbb{F}_2$ with
   $$X \subseteq \bigl\{x \in A_{123} : \ell_{12}(x) = a_\delta \text{ and } \beta_{12}(x) \oplus \ell'_\delta(x) = b_\delta\bigr\},$$
   where $X \subseteq Q_{12}(-1)$ for $\delta \ge 3$, $X \subseteq Q_{12}(+1)$ for $\delta = 2$, and for $\delta = 1$ one has $a_1 = 1$ and $\ell'_1$ is any affine extension to $A_{12}$ of the parity of $\bar{\tau}_{l_1}\tau_{l_3}$ on $A_{123}$. In every regime at least one of $Q_{12}(+1) \cap A_{123}$, $Q_{12}(-1) \cap A_{123}$ is disjoint from $X$.
2. **(Forcing when $c < r_{12}$.)** If $c < r_{12}$, at least a fraction $\frac{1}{2}(1 - 2^{-(r_{12}-c)}) \ge \frac{1}{4}$ of $A_{123}$ when $\ell_{12}|_{A_{123}}$ is constant, and at least $\frac{1}{2} + \frac{1}{4}(1 - 2^{-(r_{12}-c)}) \ge \frac{5}{8}$ when it is non-constant, lies outside $X$. In particular
   $$\bigl|A_{123} \cap \bigl(U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})\bigr)\bigr| \ge \frac{1}{2}\bigl(1 - 2^{-(r_{12} - c)}\bigr)|A_{123}| \ge \frac{1}{4}|A_{123}|,$$
   and the left side is at least $\frac{3}{8}|A_{123}|$ whenever $r_{12} \ge c + 2$.
3. **(Isotropic drop.)** If $|A_{123} \setminus X| < \frac{1}{4}|A_{123}|$, then $\ell_{12}|_{A_{123}}$ is constant, $\operatorname{dir}(A_{123})$ is a totally isotropic subspace of $(W_{12}^0, B_{\beta_{12}})$, and
   $$\mathrm{codim}_{A_{12}}(A_{123}) \ge r_{12} + \gamma, \qquad \dim A_{123} \le \dim A_{12} - r_{12}.$$

## Description

Successor of refuted S2861. Sealed clause 3 has hypothesis $|A_{123} \setminus C^{\mathrm{deep}}| < \frac{1}{4}|A_{123}|$, and $C^{\mathrm{deep}}$ counts points of $U_{\le T_*}$, which carry no lock. Counterexample in `attacks/round36-referee/referee-N13.md`: three deep pieces on $\mathbb{F}_2^4$, $k = 3$, all sixteen points in $U_{\le T_*}$, so $A_{123} = C^{\mathrm{deep}}$ while $\ell_{12} = x_1$ is non-constant. The hypothesis now reads on $X$. S3684 made the same remark and has the right form.

The sealed side condition "$e_3 \ge e_{\mathrm{sh}} + 2$ or $\delta \ne 2$, or restrict to the outside-layer locus" is dropped: at $E \ge e_{\mathrm{sh}} + 3$ the regime $\delta = 2$ needs nothing more (S2403(1), S3681). So every deep third piece is allowed, which is what S4154(1) needs.

Proof. For $\delta \le 0$: S2403(1). For $\delta \ge 1$ the triple is a leader-pair 3-cell in the sense of S3680, and normalizing $l_3$ as well, S3681 with $m = 3$ gives $\beta_{12} = 1$ for $\delta \ge 3$, $\beta_{12} = 0$ for $\delta = 2$, and $\beta_{12} \oplus \ell_{13} = 0$ for $\delta = 1$, with $\ell_{12} = m_1 \bmod 2$. Undoing the normalization of $l_3$ only shifts $b_1$. Clause 2: if $\ell_{12}|_{A_{123}}$ is the wrong constant, $X = \emptyset$; otherwise combine clause 1 with S2860(3) on the fibre, which is route Theorem 2.1(2). Clause 3 is S3684 at $T = \{l_1, l_2, l_3\}$. The direct congruence is in N13, S2861 note.

`uses`: S2241, S2340, S2341 are never invoked. S2401 and S2402 are replaced by S2403 and S3681, so this card does not rest on S2401(4), whose density claim is false; only the constancy of $\beta_{12} \oplus \ell_{13}$ is used. The floor $E \ge e_{\mathrm{sh}} + 3$ cannot be lowered: S3689.

## Evidence

Route 29 Theorem 2.1. Clauses that stand and repair: `attacks/round36-referee/referee-N13.md`, sections 2 and 4.

## History

- 2026-10-30 created in round 36 by agent Z8 as the successor of S2861.
- 2026-10-30 Created as successor of S2861: isotropy clause now has its hypothesis on the punctured cell; rests on S3681, S3684; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N81.md`): Minor. Every clause rederived from the balance mod $\varpi^3$. Slips: $\ell_{12}=m_1\bmod 2$ is S3680, not S3681, and clause 3 at $\delta\le0$ is left unsaid; there $X=\emptyset$ makes it vacuous. |
- 2026-10-31 Per attacks/round36-referee/referee-N81.md, S3680 gives the equation $\ell_{12}=m_1\bmod2$ for $\delta\ge1$, now reached only through S3681 and S3684.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
