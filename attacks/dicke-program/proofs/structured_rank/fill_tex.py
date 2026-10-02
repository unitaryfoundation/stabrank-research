r"""Fill the placeholder macros of structured_rank.tex from the records in results/:
\ORBITS{44}, \ORBITS{35} (orbits_4_4.json, orbits_3_5.json), \CHECK{33} (the six-qubit
filter count in orbits_4_4.json), \NDEC{34}, \NORB{34} (analysis_psi34.json), \NDEC{44},
\NORB{44}, \DROPS{44} (analysis_psi44.json), \RESULT{45} (avlift_gg_3_4.json). Missing
records leave the placeholder macro (which prints TBD) in place; filled placeholders are
replaced by their text in the source, so the script is idempotent."""
import os, json, re
import sr

TEX = os.path.join(sr.HERE, "structured_rank.tex")


def load(name):
    fn = os.path.join(sr.RESULTS, name)
    return json.load(open(fn)) if os.path.exists(fn) else None


def fmt(n):
    return f"{n:,}".replace(",", r"\,")


def main():
    vals = {}
    o44, o35 = load("orbits_4_4.json"), load("orbits_3_5.json")
    if o44:
        vals[("ORBITS", "44")] = f"${fmt(o44['orbits'])}$"
        vals[("CHECK", "33")] = f"${fmt(o44['six_qubit_states_supported_on_odd_odd_for_(3,3)'])}$"
    if o35:
        vals[("ORBITS", "35")] = f"${fmt(o35['orbits'])}$"
    a34, a44 = load("analysis_psi34.json"), load("analysis_psi44.json")
    if a34:
        vals[("NDEC", "34")] = f"${fmt(a34['count'])}$"
        vals[("NORB", "34")] = f"${fmt(a34['orbits'])}$"
    if a44:
        vals[("NDEC", "44")] = f"${fmt(a44['count'])}$"
        vals[("NORB", "44")] = f"${fmt(a44['orbits'])}$"
        cs = sorted(set(r["drops"]["largest_c"] for r in a44["rows"] if r["drops"]))
        dl = sorted(set(r["drops"]["drop_L"] for r in a44["rows"] if r["drops"]))
        dr = sorted(set(r["drops"]["drop_R"] for r in a44["rows"] if r["drops"]))
        vals[("DROPS", "44")] = ("drop (L) in $\\{" + ", ".join(map(str, dl)) + "\\}$, drop (R) in $\\{"
                                 + ", ".join(map(str, dr)) + "\\}$, largest $c$ in $\\{"
                                 + ", ".join(cs) + "\\}$ over the orbits")
    l34 = load("avlift_oneup_gg_3_4.json")
    if l34:
        if l34["base_complete"] and l34["count"] == 0:
            vals[("RESULT", "45")] = (f"$\\gamma(4,5) \\geq 5$, hence $\\gamma(4,5) \\in \\{{5, 6\\}}$: the "
                                      f"{fmt(l34['lift_patterns'])} lift patterns of the {fmt(l34['base_count'])} "
                                      f"optimal decompositions of $\\psi_{{4,4}}$ along a qubit of $R$ solve no "
                                      f"slice equation (record \\texttt{{avlift\\_gg\\_3\\_4.json}}).")
        elif l34["count"] > 0:
            vals[("RESULT", "45")] = (f"$\\gamma(4,5) = 4$: {fmt(l34['count'])} four-term decompositions of "
                                      f"$\\psi_{{4,5}}$ were found (record \\texttt{{avlift\\_gg\\_3\\_4.json}}).")
    s = open(TEX).read()
    for (macro, arg), text in vals.items():
        s = s.replace("\\" + macro + "{" + arg + "}", text)
    open(TEX, "w").write(s)
    print("filled", sorted(vals))


if __name__ == "__main__":
    main()
