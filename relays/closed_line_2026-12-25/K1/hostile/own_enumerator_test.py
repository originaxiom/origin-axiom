"""K1, the hostile reading: the coset enumerators of the two computations, run on six other presentations.

Both computations say that the upper bound on the order of a finite G_k rests on their own Todd-Coxeter code.  Here
that code is loaded from the two folders as it stands (read only; nothing is written there) and given six
presentations in the letters A, B, T of groups whose order is known by hand.  An enumerator that merges cosets it
should not merge, or fails to merge, would give another number on some of them.
Standard library only.  Exit 0 only if all twelve numbers are the known orders.
"""
import importlib.util
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


TESTS = [
    ("alternating group on five letters: A^2, B^3, (A B)^5, T", ["AA", "BBB", "AB" * 5, "T"], 60),
    ("simple group of order 168: A^2, B^3, (A B)^7, [A, B]^4, T", ["AA", "BBB", "AB" * 7, "ABab" * 4, "T"], 168),
    ("quaternion group times Z/3: A^2 = B^2 = (A B)^2, T^3, T central", ["AAbb", "AAbaba", "TTT", "ATat", "BTbt"], 24),
    ("symmetric group on four letters times Z/2: A^2, B^3, (A B)^4, T^2, T central", ["AA", "BBB", "AB" * 4, "TT", "ATat", "BTbt"], 48),
    ("trivial group: A = B = T, A^2 = A^3", ["Ab", "At", "AA", "AAA"], 1),
    ("Z/7 : Z/3: A^7, T^3, T A T^-1 = A^2, B", ["A" * 7, "TTT", "TAtaa", "B"], 21),
]


def main():
    first = load("k1_first_decisive", HERE.parent / "first" / "decisive.py")
    second = load("k1_second_decisive", HERE.parent / "second" / "decisive.py")
    good = True
    for name, rels, order in TESTS:
        table = first.enumerate_cosets(rels, (), 2000000)
        n1 = None if table is None else len(table)
        sound = table is not None and first.table_is_sound(table, rels)
        e = second.Enumeration(second.GENS, rels)
        n2 = len(e.table(second.GENS)["A"]) if e.run() else None
        good = good and n1 == order and n2 == order and sound
        print("%-82s known order %3d; first computation's enumerator: %s (its own reading of the table: %s); second's: %s"
              % (name + ":", order, n1, sound, n2))
    print("all twelve numbers are the known orders: %s" % good)
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
