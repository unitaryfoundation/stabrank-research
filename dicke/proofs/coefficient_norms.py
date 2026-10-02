"""Coefficient norms of every exact decomposition we hold.

For each decomposition psi = sum_j a_j s_j (unit target, unit stabilizer
terms) the script reports r, ||a||_2^2, ||a||_2^2 / r, ||a||_1^2, the exact
stabilizer fidelity F(psi), the product r ||a||_2^2 F (at least 1 by the
coefficient-norm inequality of Note 7), and for the Dicke layers the ratio
r ||a||_2^2 C_k / binom(n,k) with the constants C_1 = 9/4, C_2 = 8,
C_3 = 93^2/256, C_4 = 562^2/2^11 (the maximum of 2^{-d}(sum_{j<=4}
binom(d,j))^2, attained at d = 11).

Sources: the Dicke and W decompositions of Appendix A of main.tex and the
board witnesses (qubit_H, qubit_T, m <= 6) through
conditioning_of_decompositions.py; the W_a (x) W_b witnesses of
w_tensor_w_data/*.npz.  Fidelities: layer_fidelity.json (exact flat
enumeration, n <= 8) for the Dicke layers and the bipartite layers with a + b
<= 8; 9/(4n) for W_n (Note 7); 81/(16ab) for W_a (x) W_b with a, b >= 3
(Note 6c); for the magic states the single-qubit values cos^2(pi/8) and
(1 + 1/sqrt 3)/2 raised to the m-th power, using the multiplicativity of the
stabilizer fidelity for products of single-qubit states (Bravyi, Browne,
Calpin, Campbell, Gosset, and Howard, 2019).  Data only; nothing here is a
proof.  Output: markdown on stdout and a LaTeX table body in
coefficient_norms_table.tex.
"""
import json
import os
import sys
from fractions import Fraction
from math import comb

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import conditioning_of_decompositions as cd  # noqa: E402

C_K = {1: Fraction(9, 4), 2: Fraction(8), 3: Fraction(93 * 93, 256), 4: Fraction(562 * 562, 1 << 11)}


def wvec(m):
    v = np.zeros(1 << m, dtype=complex)
    for i in range(m):
        v[1 << i] = 1
    return v


def ww_decompositions():
    D = {}
    folder = os.path.join(HERE, "w_tensor_w_data")
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".npz"):
            continue
        parts = fn[:-4].split("_")
        a, b = int(parts[1]), int(parts[2])
        z = np.load(os.path.join(folder, fn))
        terms = [np.asarray(z[k], dtype=complex) for k in sorted(z.files, key=lambda s: int(s.split("_")[1]))]
        for order, tgt in (("a,b", np.kron(wvec(a), wvec(b))), ("b,a", np.kron(wvec(b), wvec(a)))):
            S = np.array([t / np.linalg.norm(t) for t in terms]).T
            psi = tgt / np.linalg.norm(tgt)
            coef, *_ = np.linalg.lstsq(S, psi, rcond=None)
            if np.linalg.norm(S @ coef - psi) < 1e-9:
                D[f"W_{a} x W_{b} ({len(terms)} terms)"] = (tgt, terms, f"best known {len(terms)}", ("ww", a, b))
                break
        else:
            raise RuntimeError(f"{fn}: no target order fits")
    return D


def dicke_meta(name):
    if name.startswith("W_"):
        n = int(name.split()[0][2:])
        return ("dicke", n, 1)
    if name.startswith("D("):
        n, k = map(int, name[2:name.index(")")].split(","))
        return ("dicke", n, k)
    if name.startswith("qubit_"):
        orbit = name.split()[0]
        m = int(name.split()[1][2:])
        return (orbit, m, None)
    raise ValueError(name)


def fidelity(meta, fid_json):
    kind, n, k = meta
    if kind == "dicke":
        if k == 1 and n >= 3:
            return Fraction(9, 4 * n), "9/(4n)"
        key = f"dicke_{n}_{k}"
        if key in fid_json:
            return Fraction(fid_json[key]["F"]), f"enumeration (d={fid_json[key]['dim']}, count={fid_json[key]['count']})"
        return None, "unknown"
    if kind == "ww":
        a, b = n, k
        key = f"bip_{a}_{b}"
        if a >= 3 and b >= 3:
            F = Fraction(81, 16 * a * b)
            if key in fid_json:
                assert Fraction(fid_json[key]["F"]) == F, (key, fid_json[key]["F"], F)
            return F, "81/(16ab)"
        if key in fid_json:
            return Fraction(fid_json[key]["F"]), "enumeration"
        return None, "unknown"
    if kind == "qubit_H":
        return None, "cos^{2m}(pi/8)"
    if kind == "qubit_T":
        return None, "((1+1/sqrt3)/2)^m"
    raise ValueError(kind)


def fidelity_float(meta, fid_json):
    F, how = fidelity(meta, fid_json)
    if F is not None:
        return float(F), how
    kind, m, _ = meta
    if kind == "qubit_H":
        return float(np.cos(np.pi / 8) ** (2 * m)), how
    if kind == "qubit_T":
        return float(((1 + 1 / np.sqrt(3)) / 2) ** m), how
    return None, how


def main():
    fid_json = json.load(open(os.path.join(HERE, "layer_fidelity.json")))
    rows = []
    allD = []
    for name, (target, terms, label) in cd.dicke_decompositions().items():
        allD.append((name, target, terms, label, dicke_meta(name)))
    for name, (target, terms, label, meta) in ww_decompositions().items():
        allD.append((name, target, terms, label, meta))
    for name, (target, terms, label) in cd.board_decompositions().items():
        allD.append((name, target, terms, label, dicke_meta(name)))
    for name, target, terms, label, meta in allD:
        a = cd.analyze(target, terms)
        assert a["resid"] < 1e-9 and a["rank"] == a["r"], name
        coef = a["coef"]
        a2 = float(np.vdot(coef, coef).real)
        a1sq = float(np.sum(np.abs(coef)) ** 2)
        F, how = fidelity_float(meta, fid_json)
        r = a["r"]
        n = int(np.log2(len(target)))
        kind, nn, k = meta
        ck_ratio = None
        if kind == "dicke":
            ck_ratio = r * a2 * float(C_K[k]) / comb(nn, k)
        rows.append(dict(name=name, label=label, n=n, r=r, a2=a2, a2_over_r=a2 / r, a1sq=a1sq,
                         F=F, how=how, rF=(r * a2 * F) if F else None, ck_ratio=ck_ratio,
                         maxb=a["fid"], lam_min=float(a["lam"][0])))
    print("| decomposition | status | n | r | ||a||^2 | ||a||^2/r | ||a||_1^2 | F | r||a||^2 F | r||a||^2 C_k/binom | max_i |<s_i|psi>|^2 | lambda_min |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for d in rows:
        ck = f"{d['ck_ratio']:.3f}" if d["ck_ratio"] is not None else ""
        rf = f"{d['rF']:.3f}" if d["rF"] is not None else ""
        Fs = f"{d['F']:.4f}" if d["F"] is not None else ""
        print(f"| {d['name']} | {d['label']} | {d['n']} | {d['r']} | {d['a2']:.4f} | {d['a2_over_r']:.4f} | "
              f"{d['a1sq']:.4f} | {Fs} | {rf} | {ck} | {d['maxb']:.4f} | {d['lam_min']:.4f} |")
    with open(os.path.join(HERE, "coefficient_norms_table.tex"), "w") as f:
        for d in rows:
            ck = f"{d['ck_ratio']:.2f}" if d["ck_ratio"] is not None else "--"
            rf = f"{d['rF']:.2f}" if d["rF"] is not None else "--"
            Fs = f"{d['F']:.3f}" if d["F"] is not None else "--"
            name = d["name"].replace("x", r"\otimes").replace("_", r"\_")
            f.write(f"{name} & {d['n']} & {d['r']} & {d['a2']:.3f} & {d['a2_over_r']:.3f} & "
                    f"{d['a1sq']:.2f} & {Fs} & {rf} & {ck} \\\\\n")
    json.dump(rows, open(os.path.join(HERE, "coefficient_norms.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
