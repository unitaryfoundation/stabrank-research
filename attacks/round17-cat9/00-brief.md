# Round 17: targeted computations after round 16 (2026-09-19)

Computation is allowed again (user, 2026-09-19: "go ahead with round 17, items 2 and 4"). Background: `attacks/round16-ideas/README.md` (synthesis at the end), `writeup/tclass/note.tex` Sections 9-10.

## Workstreams
| # | file | target |
|---|---|---|
| A | `A-cat9-mu8.md` | 8-term decomposition of $\mathrm{cat}_9$ with coefficient phases in $\mu_8$ (Lemma P of `round16-ideas/23-cat-structure.md`) $\Rightarrow\chi(\mathrm{cat}_{10})\le8$, $\alpha\le0.375$. Also: any 8-term (or 7-term) $\mathrm{cat}_9$; any 8-term $\mathrm{cat}_{10}$. |
| B | `B-s3-young.md` | $T^{\otimes12}$ in the Young model $S_3^4$: rank $\le26$ beats QPG (known $21\le\rho\le36$, `round16-ideas/18-young-grid.md`). |
| C | `C-edge-d5.md` | $\mathrm{cat}_{10}$ in the intransitive edge-$D_5$ model (`round16-ideas/22-asym-groups.md`, 68 invariant classes): rank 8? |

## Rules
- Python via `uv run python` (from `stabrank/` when the package is needed). No GNU `timeout`.
- This is a laptop shared by three workstreams: **at most 3 worker processes and 5 GB RSS per workstream**; chunk big numpy broadcasts; never run the old `nu_exact` binary.
- Always run a positive control (planted / known solution recovered) before trusting a negative; report negatives with residual floors and effort.
- Any hit must be verified exactly (stabilizer test on each term + exact solve over $\mathbb Q(\omega)$ or to $10^{-12}$ with the amplitudes snapped), and saved to a file.
- Log progress continuously in your report file (dated entries); math in LaTeX `$...$`, no Unicode math, `\lvert` in tables. Scripts and logs live in `attacks/round17-cat9/<A|B|C>/`.
- Final message to coordinator: at most 250 words.
