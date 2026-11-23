# Round 59, wave 2: per-stage growth and the W-specific input (2026-11-23)

Read `00-brief.md` (wave 1 brief, rules) and `README.md` (wave 1 record and referee verdicts) first. The goal is unchanged: **TG$'$** (round 57 `attacks/round57-layer-three/cards-16/S38190-Conj-TG-prime-capped-tower-growth.md`), hence S0023.

## What wave 1 settled (refereed)

1. **Collapse witnesses are the growth statement at stalls.** A spanning set of size $<(1+\delta)\chi(\Psi)$ never collapses below $\chi(\Psi)$, so at a stall step BK$^*$, BK$^*_{\dim}$, BK$^*_\theta$, SK$_\theta$ and BK$^*_{\dim,\ell}$ are TG$'$ (or PG$_\theta$, TG$''$) themselves. They overshoot only at high steps (S38721, referees 05, 06, 07). Do not brief or prove witness forms; prove growth.
2. **Usable per-stage target: PBIL** (`cards-05/S38761-Conj-PBIL-partial-block-increment-law.md`), with $f(c)=\chi(W_m^{\otimes j}\otimes W_c)$ and $g=\chi(W_m^{\otimes j})$. When $\frac m2+1\le c\le m$ and $f(c)\le2g$, some $r$ has $f(c)-f(c-r)\ge c_0rg/m$.
   - Its move form is SML$_\exists$ on some optimal decomposition (`cards-05/S38762-...`).
   - The chain SML ⇒ SML$_\exists$ ⇒ PBIL ⇒ TG$'$ is proved (`cards-05/S38763-...`).
   - The content is the small-$r$ end: a drop of $\approx g/m$ per coordinate, restarting from a fresh optimal decomposition at each stage.
   - PBIL holds below $g\approx m^{4/3}$ (S37700/S37704).
   - Above $g\approx m^2$ one move on $O(1)$ block qubits must remove $\gg m$ dimensions. Single Pauli clusters certify at most $m/2$ (S37853), so moves must be *shared* by many clusters.
3. **What a stall looks like** (S38609, S38683, S38640).
   - The optimal span is a near-magic skeleton across every block, like $\mathrm{span}\{TT,ZT\,ZT\}$ for $T^{\otimes2}$ (S38608).
   - Every rank-preserving admissible map, including maps acting on $R$, is $\Delta$-injective on it.
   - Products across $C|R$ grow by $\frac32$ (S38724).
   - Pauli-symmetric twisting collapses (S38722).
   - Linear kernel law: S38820, which supersedes S38604.
4. **Heredity** (S38641). A stall makes the same terms nearly absorb $W_l$ for every $l\le m$, so growth under any fixed $W_l$ gives TG$'$. A proof must use $\omega(1)$ units of the new block at once.
5. **Mod-4 wall** (S38645). $f_4=\sum_{|x|\equiv1\,(4)}|x\rangle=\frac14\sum_{k=0}^3i^{-k}(|0\rangle+i^k|1\rangle)^{\otimes m}$ has rank $\le4$ and equals $W_m$ on all weights $\le4$. Every round-58 kill argument reads weights $\le3$ only. So the W-specific input must be one of:
   - the vanishing at weight $\ge5$;
   - a large-$m$ scalar property, as in RB's $\Pr[\sigma\perp W_m]\le\frac{40}m$.
6. **Open targets with refereed or proved reductions.**
   - CG (S38646 ⇒ S38647): a weight-local relaxed rank still grows. Its risk is that the imitation rank $\iota_r(m)$ is $O(1)$.
   - PG$_\theta$ (round 58 S38299).
   - TG$''$ (S38297).
   - PBIL, SML$_\exists$.

Card files of wave 1 are listed in the Hand-back sections of files 01–07 and in `README.md`. Card names in `cards-05/` are exactly:
- `S38760-composite-descent-corrected-for-N-at-most-mg-over-2-one-map-kills-on-one-decomposition.md`
- `S38761-Conj-PBIL-partial-block-increment-law.md`
- `S38762-Conj-SML-exists-move-law-on-some-optimal-partial-block-decomposition.md`
- `S38763-PBIL-implies-TG-prime-and-SML-implies-SML-exists-implies-PBIL.md`

## Lines

| line | file | ids | task |
|---|---|---|---|
| 09 | `09-imitation-rank.md` | S38940–S38979 | **Imitation rank** $\iota_r(m)=\min\{\chi(\varphi):\varphi(x)=W_m(x)\ \forall|x|\le r\}$; we know $\iota_4\le4$ and $\iota_m=\lceil m/2\rceil$. Decide whether $\iota_5(m)$ is bounded or grows, then $\iota_r(m)$ for fixed $r$ and for $r=r(m)\to\infty$. Use symmetric stabilizer states (which see $\lvert x\rvert$ only mod 4) and non-symmetric imitators. Settle whether CG (S38646) is a viable target, and how many weights an argument must read. |
| 10 | `10-shared-moves.md` | S38980–S39019 | **PBIL / SML$_\exists$ at the top of the window.** Find a move on $O(1)$ block qubits (possibly composed with a Clifford or Pauli projector on $R$) whose kernel on some optimal span of $W_m^{\otimes j}\otimes W_c$ has dimension $\ge c_0g/m\gg m$ when $f(c)\le2g$. Use S38820 at partial blocks, the operator lemma S38682, stall rigidity, and the freedom to pick the optimal decomposition at each stage. Otherwise prove a barrier: moves on $O(1)$ qubits drop $\le m\cdot g^{o(1)}$ on such spans, and say which $r$ PBIL then needs. |
| 11 | `11-weight-five.md` | S39020–S39059 | **Beyond the mod-4 wall.** Prove a gain law (kills, kernel dimension, uncertainty, counting) that uses the vanishing of new-block slices at weights $5,\dots,r_0$ (or all weights). It should prove TG$'$, PBIL or CG in a regime of the window, or force structure that near-magic skeletons (S38608, S38613) lack. Arguments reading only weights $\le4$ must fail for $f_4$; all must fail for $T\otimes T$. Use twist coordinates S38642, S38643, heredity S38641. |
| 12 | `12-large-m-scalars.md` | S39060–S39099 | **Large-$m$ scalars.** $W_m$ has stabilizer fidelity $O(1/m)$ and $\Pr[\sigma\perp W_m]\le\frac{40}m$, while $T$ has constant fidelity. Find a growth law (norm, extent or fidelity arguments are allowed; 2-adic depth is not) whose W-input is such a large-$m$ scalar and which still bites on near-magic skeleton spans, where RB and S38252 give nothing. Multi-block steps (PG$_\theta$, TG$''$: add $m^\theta$ blocks at once) are allowed. Known caps: amplitude accounting $\chi\ge\lambda_{\min}(G)\xi$ reduces to Gram conditioning, and no target-independent conditioning bound exists (round 7). Restricted extent can be exponential while rank is polynomial (round 51). Aim at a *relative* (constant-factor) statement, not an absolute one. |

Referees of wave 2: files 13–16, ids S39100–S39219, 30 each.

## Rules and output

Same as `00-brief.md`. In particular:
- No Bash, Glob or Grep. Read, Write and Edit only, with exact paths.
- Write a skeleton first; every write is at most 80 lines.
- No ledger edits. Put cards in your own `cards-NN/` (NN = your line number).
- Use PROVED/SKETCH/OPEN labels, and NORM-BASED where it applies.
- Restatement-check every open card, including against item 1 above: a "witness" target that is the growth statement at stalls is not progress.
