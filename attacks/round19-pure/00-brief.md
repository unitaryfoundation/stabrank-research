# Round 19 brief: settle round 18's open leads by proof, plus new ideas (2026-09-19)

**Rule (from the user, still in force): no computation at all.** No Python, no C++, no shell arithmetic, no numerical tools. Run commands only to read repo files and to write your own report. The user's words: "try to prove the questions using math only. you can also try new stuff."

**Goal.** Beat $\alpha=\log_23/4\approx0.3963$ in $\chi(T^{\otimes n})=O(2^{\alpha n})$ (Qassim–Pashayan–Gosset). Failing that, *decide* the open questions of round 18 by proof (either direction counts). Failing that, new mechanisms, new exact bounds, or clean caps.

**Read first:**
1. `attacks/round18-pure/README.md`: the coordinator entries and **the synthesis at the end** (open leads 1–5, errata).
2. `attacks/round18-pure/00-brief.md`: conventions, known values, how to report. Everything there applies here.
3. The round-18 report(s) behind your route: `attacks/round18-pure/NN-*.md`.
4. Background as needed: `attacks/round16-ideas/README.md` (synthesis), `writeup/tclass/note.tex`.

**Key round-18 facts you may use** (cite them; re-check anything you depend on heavily):
- Heterogeneous recursion (Prop 1.1).
- Projection bound: $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(n-2)$ for all $Q\notin\{I,Z^{\otimes n}\}$ (Lemma 3.1, route 05 singlet gadget, referee Lemma 3.2').
- Descent (routes 03, 05).
- Irreducible winners have all savings $\ge4$ and $\ge3$ terms (route 03, Thm 1).
- Galois span lemma and pencil theorem (route 12).
- Unit accounting $\nu(T^{\otimes n})\le\sum\nu(T^{\otimes m_j})$ (route 02).
- Parity bump (route 08).
- Thm S and Thm B3 for cats (route 07).

**Report.** `attacks/round19-pure/NN-slug.md` (number and slug in your prompt). Create it immediately with title and plan, then append dated entries after each significant step. Label every claim **Proved** / **Sketch** / **Heuristic** / **Conjecture**. Be adversarial with yourself. LaTeX math only (`$...$`, `\lvert` in tables). End with **Verdict** and confidence. Final message to the coordinator at most 250 words.
