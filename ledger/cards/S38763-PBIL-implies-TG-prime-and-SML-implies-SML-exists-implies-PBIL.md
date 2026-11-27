---
id: S38763
aliases: [S38763]
kind: theorem
title: chain lemma - SML (S38725) implies SML_exists (S38762) implies PBIL (S38761) implies TG' (S38190) with delta = min(1, c0/4), same eps, m0' = max(m0, 4), by restart telescoping
status: proved
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: [S38761]
concludes: [S38190]
related: [S38762, S38725, S38726, S37704, S38191, S0023]
proofs: [attacks/round59-bk-star/05-referee-04.md]
referees: []
superseded_by:
tags: [reduction, W-tower, partial-block, telescoping]
lean:
statement_sha: e4f3b0cc9126f912
---

## Statement

(a) If Conjecture S38761 (PBIL) holds with constants $c_0,\epsilon,m_0$, then TG$'$ (S38190) holds with $\delta=\min\{1,\frac{c_0}4\}$, the same $\epsilon$, and $m_0'=\max(m_0,4)$. (b) S38725 (SML) with constants $c_0,\epsilon,m_0$ implies S38762 (SML$_\exists$) with the same constants, and S38762 implies S38761 with the same constants.

## Description

Proof (referee 05, `05-referee-04.md` §1.6).

(b) An optimal decomposition is linearly independent of size $f(c)\le2g$, so SML gives SML$_\exists$. Given $B$, $r$, $M$ from SML$_\exists$, the nonzero $Mb$ are stabilizer states spanning a space that contains $\kappa\Psi\otimes W_{c-r}$, so $f(c-r)\le\dim\mathrm{span}\{Mb\}\le f(c)-c_0rg/m$.

(a) Take a window step of TG$'$ with $K=f(m)<(1+\delta)g\le2g$. Put $b_0=m$. While $b_i\ge\frac m2+1$, monotonicity gives $f(b_i)\le f(m)\le2g$ (Lemma D0(i) of S37700: contracting one block qubit with $\langle0|$ maps $\Psi\otimes W_c$ to $\Psi\otimes W_{c-1}$). PBIL gives $r_i$ with $f(b_i-r_i)\le f(b_i)-c_0r_ig/m$, and we set $b_{i+1}=b_i-r_i\ge1$. At the first $b_s<\frac m2+1$, we have $m-b_s>\frac m2-1$. Then $g\le f(b_s)$, by contracting the partial block with $\langle e_1|$, and $f(b_s)\le K-\frac{c_0g}m(m-b_s)<K-c_0g(\frac12-\frac1m)\le K-\frac{c_0g}4$ for $m\ge4$. So $K>(1+\frac{c_0}4)g\ge(1+\delta)g$, a contradiction. Steps above the cap satisfy TG$'$ trivially. The $j$-range of TG$'$ lies inside PBIL's (all $j\ge1$ below the cap). Then [[S38191]] gives [[S0023]].

Same restart telescoping as S37704 (round 57). With S38726 (SML ⇒ TG$'$ directly) this is consistent.

## Evidence

`attacks/round59-bk-star/05-referee-04.md` §1.6 (lemma and proof).

## History

- 2026-11-23 carded by the round-59 coordinator; proof by referee 05.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
