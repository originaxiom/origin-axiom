"""M116: the field that was to hold three ticks (held.py), attacked by agy-002 (row 2654): its turn, and its own share.  No data.
python3 relays/sm3_bank/M116/its_own_share.py [--control]   (the control forgets the label under the turn, as held.py did: exit 1)"""
import os, sys
import numpy as np
FORGET = "--control" in sys.argv[1:]
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, os.pardir, "thoughts", "held.py")).read().split("# 3. how deep")[0]
head, tail = src.split('print("2. the field together')
argv, sys.argv = sys.argv, [sys.argv[0]]
exec(compile(head, "held", "exec"))
sys.argv = argv
print("--- from here on new")
turn_label = 1 if FORGET else -1                      # line 10: the turn takes the label over like a direction
runs = [k for k, (a, b) in enumerate(faces) if turn_label * Tt[a, a] * Tt[b, b] == 1]
left = [a for a in range(3) if turn_label * Tt[a, a] == 1]
print("with line 10's direction: faces through which its field may run %s; light scalars left %s" % (runs, left))
good = say("nothing runs and three scalars are left", runs == [] and left == [0, 1, 2])


class Own(World):
    """three fields apart, each with one of the three signs, put in with their own waves"""
    def __init__(self):
        super().__init__()
        self.N += 5 * 3
        self.h = self.h + signs.sum(0)
        self.m = self.m + 3 * signs.sum(0)


np.seterr(all="ignore")
for name, w in (("as in held.py", World()), ("with the three fields' own waves", Own())):
    P = -World().cost(np.ones(3))
    edge = []
    for g in range(44, 72):
        r = rest_at(w, np.ones(3) * g * P / 3)
        if r is not None and r[3].min() > 0:
            edge.append(g)
    own = -w.cost(np.ones(3))
    print("%s: a pull of %.0f at equal lengths; a valley from F = %d times 7119 on, that is %.1f times its own pull" % (name, own, edge[0], edge[0] * P / own))
print("ALL:", ok)
sys.exit(0 if ok else 1)
