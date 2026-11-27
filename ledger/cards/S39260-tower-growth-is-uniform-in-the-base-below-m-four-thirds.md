---
id: S39260
aliases: [S39260]
kind: theorem
title: tower growth is uniform in the base below m^(4/3) - chi(W_m (x) Psi) >= (1+delta) chi(Psi) for every Psi with chi(Psi) <= m^(4/3) 2^(-C sqrt(log m))
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38760]
assumes: []
concludes: []
related: [S37700, S38190, S38721, S39261, S39265]
proofs: [attacks/round59-bk-star/18-uniformity-in-Psi.md]
referees: [attacks/round59-bk-star/20-referee-18.md]
superseded_by:
tags: [W-tower, uniformity, descent, NORM-BASED]
lean:
statement_sha: bd8a668f269d0457
---

## Statement

For every $\delta>0$ there are $C=C(\delta)$ and $m_0=m_0(\delta)$ such that for every integer $m\ge m_0$, every finite qubit set $R$ and every $\Psi\ne0$ on $R$ with $\chi(\Psi)\le m^{4/3}2^{-C\sqrt{\log m}}$,
$$\chi(W_m\otimes\Psi)\ \ge\ (1+\delta)\,\chi(\Psi).$$

## Description

This is the stall form of the composite descent, stated for an arbitrary base $\Psi$. Line 04 §1.2(a) gave it for towers; referee 05 §1.2 checked it. Proof:
- Let $g=\chi(\Psi)$ and suppose $K=\chi(W_m\otimes\Psi)<(1+\delta)g$ with $T$ optimal. Then $T$ is linearly independent and $K\le\frac{mg}4$ for $m\ge4(1+\delta)$.
- [[S38760]], which holds for every $\Psi$, gives an admissible $F$ with $F(W_m\otimes\Psi)=2^{-s}\Psi$ killing at least $\frac{m^2g}{32KD_K}$ terms.
- At least $g$ terms survive, since the images span $\Psi$. So $m^2<32\delta(1+\delta)gD_K\le32\delta(1+\delta)^{3/2}g^{3/2}2^{C_1\sqrt{\log(mg)}}$.
- This is impossible for $g\le m^{4/3}2^{-C\sqrt{\log m}}$ with $C>2C_1$ and $m$ large.

Reading. The descent reads only two facts, and every $W_m\otimes\Psi$ has both:
- the block-local vanishing (zero where the new block has weight $\ge2$);
- block reach ($\langle e_i|_C\Phi=\Psi$ for every $i$).

So the only proved growth mechanism is uniform in the base. It is the lower calibration of the uniform conjecture UTG ([[S39261]]): only $\chi(\Psi)\in(m^{4/3-o(1)},m^{2+\epsilon})$ is open there.

NORM-BASED: Theorem CC ([[S37384]]), Lemma Q ([[S36820]]), [[S2303]](2), all through S38760.

## Evidence

`attacks/round59-bk-star/18-uniformity-in-Psi.md` §1.2 (Theorem 1); `04-calibration-adversary.md` §1.2(a); `05-referee-04.md` §1.2.

## History

- 2026-11-23 created in round 59 by line 18 (uniformity in Psi).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/20-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
