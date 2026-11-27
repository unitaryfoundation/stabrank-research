---
id: S35121
aliases: [S35121]
kind: theorem
title: layer-constant records from products - c*_4 <= (19/120)^2, c*_5 <= 19/1800, c*_6 <= (19/120)^3, and new records for k <= 10
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0310, S0312, S0334, S35120, S34761]
related: [S0309, S0313]
proofs: [attacks/round52-first-rungs/numerics/NC4-third-layer-upper.md, attacks/round52-first-rungs/numerics/nc4_consequences.py]
referees: [attacks/round52-first-rungs/numerics/NC4-referee.md]
superseded_by:
tags: [Dicke, layer-constant, upper-bound, tiling]
lean:
statement_sha: ad3092c44aee96db
---

## Statement

With $c^*_1=\frac12$, $c^*_2\le\frac{19}{120}$ (S35120), $c^*_3\le\frac1{15}$ (S34761) and $c^*_{a+b}\le c^*_ac^*_b$ (S0310): $c^*_4\le\frac{361}{14400}\approx0.02507$, $c^*_5\le\frac{19}{1800}\approx0.01056$, $c^*_6\le\frac{6859}{1728000}\approx0.003969$, $c^*_7\le\frac{361}{216000}\approx0.001671$, $c^*_8\le(\frac{19}{120})^4\approx6.285\cdot10^{-4}$, $c^*_9\le(\frac{19}{120})^3\frac1{15}\approx2.646\cdot10^{-4}$, $c^*_{10}\le(\frac{19}{120})^5\approx9.951\cdot10^{-5}$.

## Description

Products of the two tiles beat the S0312 records $\frac9{256},\frac1{64},\frac{27}{4096}$ at $k=4,5,6$ and the spanning-atom bound $\min_s4\cdot3^{(s-3)/4}/\binom sk$ of S0334 for $7\le k\le10$; from $k=11$ on the atoms are better, so the decay rate $1.6617$ of S0334 is unchanged (the product rate is $\frac12\log_2\frac{120}{19}=1.3295$ per layer). The hexad tile alone already gives $c^*_4\le c^*_1c^*_3=\frac1{30}$ and $c^*_5\le\frac3{16}\cdot\frac1{15}=\frac1{80}$, not noted in line 69. Table for $k\le16$: `nc4_consequences.py`.

Referee correction to the comparison (Statement unaffected). The previous best bounds at $k=4,\dots,9$ were products with the hexad tile S34761: $\frac1{30},\frac1{80},\frac1{225},\frac1{450},\frac1{1200},\frac1{3375}$. At $k=10$ the previous best was the atom $2\cdot3^{10}/\binom{41}{10}=1.0534\cdot10^{-4}$. The atoms should use the integer spanning bounds behind S0334: $S(4a+1)\le2\cdot3^a$, $S(4a+2)\le8\cdot3^{a-1}$, $S(4a)\le5\cdot3^{a-1}$, $S(4a+3)\le4\cdot3^a$, from S0333, S0332 and the lift, as in S0362. They are smaller than the real formula $4\cdot3^{(s-3)/4}$ off $s\equiv3$ (4); at $k=7$ the atom is $0.0028024$ ($s=29$), not above $\frac3{1024}$. With these atoms the conclusions stand: new records exactly at $k\in\{2,4,\dots,10\}$, atoms best for $11\le k\le24$ (computed), decay floor $\vartheta$ unchanged. See `numerics/NC4-referee.md` Section 2 and `numerics/nc4r_products.py`.

## Evidence

`numerics/NC4-third-layer-upper.md` Section 3; `python3 nc4_consequences.py` (run on the box, prints the three columns: S0312 with S0334, with S34761, with S35120).

## History

- 2026-11-22 created in round 52 by numerics task NC4.
- 2026-11-22 referee NC4R (`attacks/round52-first-rungs/numerics/NC4-referee.md`): Correct with fixes. Every value in the Statement was recomputed exactly (`numerics/nc4r_products.py`), and the direction and normalisation of S0310 were checked. Description fixed: previous records were the hexad products, and atoms are computed from the integer spanning bounds.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/numerics/NC4-referee.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
