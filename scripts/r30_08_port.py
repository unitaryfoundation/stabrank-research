"""r30_08_port.py -- numpy-version-free form of base / level pickles (states as value codes
0..4 for {0,1,i,-1,-i}, coefficients as (re, im) int pairs), and back.
Usage: python scripts/r30_08_port.py pack IN.pkl OUT.pkl | unpack IN.pkl OUT.pkl
"""
import sys, pickle
import numpy as np

VAL = np.array([0, 1, 1j, -1, -1j])


def enc_state(s):
    out = np.zeros(len(s), np.int8)
    for k, z in enumerate((1, 1j, -1, -1j)):
        out[np.abs(s - z) < 1e-9] = k + 1
    return out.tolist()


def enc_dec(d):
    states, Dc, D = d
    return ([enc_state(s) for s in states],
            [(int(round(c.real)), int(round(c.imag))) for c in Dc], int(D))


def dec_dec(p):
    states, Dc, D = p
    return ([VAL[np.array(s)].astype(complex) for s in states],
            [complex(a, b) for a, b in Dc], D)


def pack(info):
    out = {}
    for key, d in info.items():
        out[key] = dict(lo=d["lo"], hi=d.get("hi", d["lo"]),
                        decs=None if d.get("decs") is None else [enc_dec(x) for x in d["decs"]],
                        wit=enc_dec(d["wit"]) if "wit" in d else None)
    return out


def unpack(p):
    out = {}
    for key, d in p.items():
        e = dict(lo=d["lo"], hi=d["hi"],
                 decs=None if d["decs"] is None else [dec_dec(x) for x in d["decs"]])
        if d["wit"] is not None:
            e["wit"] = dec_dec(d["wit"])
        out[key] = e
    return out


if __name__ == "__main__":
    mode, src, dst = sys.argv[1:4]
    data = pickle.load(open(src, "rb"))
    res = pack(data) if mode == "pack" else unpack(data)
    pickle.dump(res, open(dst, "wb"), protocol=4)
    print(mode, src, "->", dst, len(res), "entries")
