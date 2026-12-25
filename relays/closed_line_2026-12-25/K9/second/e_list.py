"""Question E: odd parts of t*t + 4 for t = 1..200."""
import sys
sys.dont_write_bytecode = True
import core


def main():
    d = core.list_of_N(200)
    print("E. Odd part N of t*t+4, t = 1..200, as N: list of t")
    for N in sorted(d):
        print(f"  {N}: {d[N]}")
    print("number of different N:", len(d))
    print("t with N = 5:", d[5])
    rep = {N: t for N, t in d.items() if len(t) > 1}
    print("N met by more than one t:", dict(sorted(rep.items())))
    past = min(core.odd_part(t * t + 4) for t in range(201, 401))
    print("smallest N met by t = 201..400:", past)
    return d[5] == [1, 4, 6]


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
