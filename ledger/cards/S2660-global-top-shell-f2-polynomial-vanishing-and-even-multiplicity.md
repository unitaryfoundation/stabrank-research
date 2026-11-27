---
id: S2660
aliases: [S2660]
kind: theorem
title: "Global top-shell F2-polynomial vanishing and even active multiplicity on F2^n \\ U_<=T* including Lambda_k \\ U_<=T*"
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S2240]
assumes: []
concludes: []
related: [S0045, S0351, S0622, S2342, S2343, S2506, S2661, S2662]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N06.md]
superseded_by:
tags: [top-shell, residue-parity, F2-polynomial, even-multiplicity, dicke-state, round31]
statement_sha: bdd46e01ddd414a6
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ ($s_l = \tau_l \mathbf{1}_{A_l}$, $\tau_l : A_l \to \mu_4$, $c_l \in \mathbb{Q}(i)$) be a stabilizer decomposition on $\mathbb{F}_2^n$. Fix a dimension threshold $T_* \ge k$, set $L := \{l \in [M] : \dim A_l \le T_*\}$, $H := \{l \in [M] : \dim A_l > T_*\}$, $U_{\le T_*} := \bigcup_{l \in L} A_l$, and let $E_{\max} := \max_{l \in H}(-v_\varpi(c_l))$ and $H_{\max} := \{l \in H : -v_\varpi(c_l) = E_{\max}\}$ be the top valuation shell of $H$, with active top-shell set $T_{\max}(x) := \{l \in H_{\max} : x \in A_l\}$. Suppose $E_{\max} \ge 1$. Then:

1. **(Global Modulo-$\varpi$ Vanishing Including on $\Lambda_k \setminus U_{\le T_*}$):**
   Because $\varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x) \in \varpi^{E_{\max}} R \subseteq \varpi R$ vanishes modulo $\varpi R$ at every point of $\mathbb{F}_2^n$ (including all in-layer points $x \in \Lambda_k$), the top-shell $\mathbb{F}_2$-shadow polynomial
   $$P_{\max}(x) := \sum_{l \in H_{\max}} \mathbf{1}_{A_l}(x) \pmod 2 \in \mathbb{F}_2[x_1, \dots, x_n]$$
   vanishes identically on $\mathbb{F}_2^n \setminus U_{\le T_*}$ ($\operatorname{supp}(P_{\max}) \subseteq U_{\le T_*}$), and every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ (both inside and outside $\Lambda_k$) has even active top-shell multiplicity:
   $$|T_{\max}(x)| \in \{0, 2, 4, 6, \dots\} \qquad \forall x \in \mathbb{F}_2^n \setminus U_{\le T_*}.$$
2. **(Global Emptiness of Odd Top-Shell Multiplicity Loci Off $U_{\le T_*}$):**
   For every integer $r \ge 0$, $\operatorname{Ov}_{2r+1}(H_{\max}) \setminus U_{\le T_*} = \operatorname{Ov}_{2r+2}(H_{\max}) \setminus U_{\le T_*}$. In particular, $\bigcup_{l \in H_{\max}} A_l \setminus U_{\le T_*} = \operatorname{Ov}_2(H_{\max}) \setminus U_{\le T_*}$ and $\operatorname{Ov}_3(H_{\max}) \setminus U_{\le T_*} = \operatorname{Ov}_4(H_{\max}) \setminus U_{\le T_*}$.
3. **(Restricted $\mathbb{F}_2$-Polynomial Identity on Each Top-Shell Flat):**
   For every $l \in H_{\max}$, the restriction $P_{\max}|_{A_l}(x) = 1 + \sum_{l' \in H_{\max}\setminus\{l\}} \mathbf{1}_{A_l \cap A_{l'}}(x) \pmod 2$ satisfies $\operatorname{supp}(P_{\max}|_{A_l}) \subseteq A_l \cap U_{\le T_*}$ of size $\le |L| \cdot 2^{T_*}$. Whenever $\dim A_l \ge T_* + \lceil\log_2(|L|+1)\rceil + 1$ and no $l' \in H_{\max}\setminus\{l\}$ satisfies $A_l \subseteq A_{l'}$, $A_l$ cannot be covered modulo $2$ off $U_{\le T_*}$ by a single proper subflat $A_l \cap A_{l'}$: there exist at least two distinct partners $l'_1 \ne l'_2 \in H_{\max}\setminus\{l\}$ meeting $A_l$.

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 1 (Theorem 1.1). Highlights that when $E_{\max} \ge 1$, multiplying $\sum_{l \in H} c_l s_l(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0,1\}$ by $\varpi^{E_{\max}}$ kills the target value $\mathbf{1}_{\Lambda_k}(x)$ modulo $\varpi R$ even on $\Lambda_k \setminus U_{\le T_*}$ itself, forcing $P_{\max}(x) = \sum_{l \in H_{\max}} \mathbf{1}_{A_l}(x) \pmod 2$ to be supported entirely inside $U_{\le T_*}$.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §1 (Theorem 1.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: route 19 never names S2344 for this theorem; even multiplicity is S2400, already in uses.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N06.md`): Correct. Reduction mod $\varpi$ gives even multiplicity off $U$; (2) is parity; in (3), $\lvert L\rvert2^{T_*}<\frac12\lvert A_l\rvert$ and one proper partner would leave half of $A_l$ in the support. |
- 2026-10-30 Round 36: uses trimmed per referee N06; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
