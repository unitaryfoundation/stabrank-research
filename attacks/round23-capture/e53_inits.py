"""Generate structured initial families for ptcap (route 53): paddings and tensor products."""
import os
import random

OUT = os.path.dirname(os.path.abspath(__file__))

F5 = [("00000", ""), ("23121", "0-2,0-3,0-4,1-3,1-4,2-3,"), ("01323", "0-1,0-2,0-4,1-2,1-3,2-3,"),
      ("02202", "1-2,1-4,"), ("21123", "0-4,2-4,3-4,"), ("23321", "0-2,0-3,1-2,1-4,2-4,3-4,"),
      ("20000", "0-1,0-2,0-4,")]
G2 = [("00", ""), ("22", "0-1,")]
K1 = [("0", ""), ("2", "")]


def pairs(bs):
    return [tuple(map(int, e.split("-"))) for e in bs.split(",") if e]


def fmt(ps):
    return "".join(f"{s}-{t}," for s, t in ps)


def tensor(A, B):
    hA = len(A[0][0])
    out = []
    for a1, b1 in A:
        for a2, b2 in B:
            out.append((a1 + a2, fmt(pairs(b1) + [(s + hA, t + hA) for s, t in pairs(b2)])))
    return out


def pad(A, h):
    return [(a + "0" * (h - len(a)), b) for a, b in A]


def rnd(h, rng):
    a = "".join(str(rng.randrange(4)) for _ in range(h))
    b = [(s, t) for s in range(h) for t in range(s + 1, h) if rng.random() < 0.5]
    return (a, fmt(b))


def write(name, fam):
    with open(os.path.join(OUT, name), "w") as f:
        for a, b in fam:
            f.write(f"PH a={a} b={b}\n")


S6 = [("000000", ""), ("222202", "0-1,0-3,0-4,1-3,1-4,2-5,4-5,"),
      ("202002", "0-1,0-2,0-3,0-5,1-2,1-5,2-3,2-5,3-4,3-5,"), ("002002", "0-3,0-5,1-4,1-5,2-4,3-4,4-5,"),
      ("022220", "0-1,0-2,0-3,0-4,1-3,1-4,"), ("220220", "0-1,0-3,0-4,1-3,1-4,"),
      ("000022", "0-1,1-2,1-4,2-3,2-4,3-5,")]

if __name__ == "__main__" and len(__import__("sys").argv) > 1:
    rng = random.Random(54)
    chi6 = ("0000002", "")
    write("e53_init3_h7p8.txt", pad(S6, 7) + [chi6])
    for p in (9, 10, 11, 12, 13):
        write(f"e53_init3_h7p{p}.txt", pad(S6, 7) + [rnd(7, rng) for _ in range(p - 7)])
    for p in (10, 11, 12, 13):
        write(f"e53_init3_h8p{p}.txt", pad(S6, 8) + [rnd(8, rng) for _ in range(p - 7)])
    write("e53_init3_h8p13t.txt", tensor(S6, G2)[:13])
    write("e53_init3_h9p16.txt", pad(tensor(S6, G2), 9) + [("000000002", ""), rnd(9, rng)])
    write("e53_init3_h9p15.txt", pad(tensor(S6, G2), 9) + [("000000002", "")])
    write("e53_init3_h9p13.txt", pad(S6, 9) + [rnd(9, rng) for _ in range(6)])
    print("ok3")
    raise SystemExit

rng = random.Random(53)
write("e53_init_h6p7.txt", pad(F5, 6))
write("e53_init_h7p14.txt", tensor(F5, G2))
write("e53_init_h8p14.txt", pad(tensor(F5, G2), 8))
write("e53_init_h8p15.txt", pad(tensor(F5, G2), 8) + [rnd(8, rng)])
write("e53_init_h7p8.txt", pad(F5, 7) + [("0000022", "5-6,")])
write("e53_init_h8p8.txt", pad(F5, 8) + [("0000022", "5-6,")])
write("e53_init_h9p16.txt", pad(tensor(F5, G2), 9) + [rnd(9, rng), rnd(9, rng)])
write("e53_init_h8p12.txt", pad(F5, 8) + [rnd(8, rng) for _ in range(5)])
write("e53_init_h6p8.txt", pad(F5, 6) + [rnd(6, rng)])
write("e53_init_h10p16.txt", pad(tensor(F5, G2), 10) + [rnd(10, rng), rnd(10, rng)])
print("ok")
