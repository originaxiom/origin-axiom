#!/usr/bin/env python3
"""The decisive script of this seat's claim card for P-596 and P-568's first half, refiled on main's M105 (refiles
Q0045). Data-free: no measured value is used, and no inter-sector value is printed.

    python3 relays/chat1_2026-12-01_p596_refile/card_p596_pinned.py              # decisive: exit 0 when the claim holds
    python3 relays/chat1_2026-12-01_p596_refile/card_p596_pinned.py --control    # the failing control: must exit 1

WHY THE REFILE. At banking, V2 returned Q0045: its count reads FR-FIB's ten outputs through main's frame code, and
FR-FIB's branches and frame C (B1825, B1691, B1667) were given on the card by reference only (K4). M105 offers a refile
with the frame written into the definitions or pinned on main's frozen files, and with the scope "on the sampled rows".
This refile does both: the card writes the branch construction out, and this script pins the code that computes it.

WHAT THIS SCRIPT DOES. It is the old decisive script, relays/chat1_2026-11-25_p596/card_p596.py (SHA-256
7c2edda83b146c82), with one step added before its count and its verdict made to require that step:
  PIN. The five files of main from which fd_rank.py copies the frame, copied byte for byte into main_frame/ beside this
  script from main at 88a1e9474 (their git blob ids equal main's there and at main's head 00816d66d: the files have not
  changed), are checked against their SHA-256s below. fd_rank.py (beside this script, byte for byte the sealed one,
  SHA-256 7ee9b7152570c2cb) marks each copied block with its file and lines; each of its seven blocks must equal those
  lines of the pinned file, and its embedded radius column (_COL) must equal the points of the pinned
  the_canonical_cusp.json at Re tau = 1/4, as build_fd_rank.py extracted them.
  COUNT. As before: fd_rank.py's main() runs unchanged, and its 16 samples and total are printed as decisive lines.
  VERDICT. The claim holds if and only if the pins hold and the count finds rank two on every row.
RUN 2 (after the cold referee of run 1, before this version's run): run 1's pins checked each copied block as a prefix
and did not hash fd_rank.py itself, so fd_rank.py's own glue (the objects cm_zero_line's mods() builds from main's
files: the directions a0 and t=-5/288, mpmath's 30 digits) could have changed unseen. Run 2 also pins fd_rank.py by
its SHA-256, the sealed file's (7ee9b7152570c2cb); its glue is checked against main's code only by
validate_fd_rank.py's comparison (20 points, difference 0), as before. Nothing else changes; the condition below
holds for run 2 as written.

THE CONDITION, written before this script's first run. The pins hold; the count's 18 lines (16 samples, the total,
the relation count) are, byte for byte, those of the old card's committed output
(relays/chat1_2026-11-25_p596/card_p596_out.txt); and the verdict line reads "the claim holds on the sampled rows".
This is a rerun of a sealed computation whose result this seat has seen, so the outcome of the count is known and the
refile claims no new finding; what is new is that the frame's code is pinned and the scope stated as the sampled rows.
The decisive lines: the pin line, the 16 samples, the total, the relation count and the verdict (20).
The control: (a) the old control, Re tau frozen at the base point on two lines, must see rank one on all 416 branches;
(b) one byte of a pinned file changed in memory must make the pin fail. It exits 1 if and only if both are caught.
"""
import contextlib
import hashlib
import io
import json
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

import fd_rank as FD

HERE = Path(__file__).resolve().parent
REV = "88a1e9474"
FD_SHA = "7ee9b7152570c2cb93796a1604c1c978dbcc52cc9681611a8ad2929959051463"   # fd_rank.py, the sealed file
B1691 = "frontier/B1691_the_exponents_at_the_two_fixed_points/verification/"
PINS = {   # the copy in main_frame/, its path on main at 88a1e9474, its SHA-256
    "qseries.py": (B1691 + "qseries.py", "113b36d3da004a8a0b69d6f3fd8a38776f56ecbd14254e843c41232741ff1e6d"),
    "the_exponents.py": (B1691 + "the_exponents.py",
                         "a8d4ea9bae79dde894b192b7c3645685c1c97890665c96123be20ea6e9073aac"),
    "b1656_funcs.py": (B1691 + "correction/b1656_funcs.py",
                       "31f09c433c14312d9cee8cfa29a632a72ce13fc46ae838757bf9b22958f22528"),
    "cm_zero_line.py": ("frontier/B1821_the_frames_mirror_symmetry_in_re_tau/verification/cm_zero_line.py",
                        "78bf389b52f7a515e5a0f342476846959b1de24d3dcf1b1199cb1785e63901f4"),
    "the_canonical_cusp.json": ("frontier/B1667_the_canonical_cusp/verification/the_canonical_cusp.json",
                                "688152749777970f21a85b3278a39ae33884b9ae99623d5eec541f41de34a774"),
}
BLOCKS = [("qseries.py", 1, 88), ("the_exponents.py", 24, 29), ("the_exponents.py", 102, 104),
          ("b1656_funcs.py", 19, 69), ("b1656_funcs.py", 86, 86), ("b1656_funcs.py", 119, 126),
          ("cm_zero_line.py", 37, 82)]
SAMPLE = re.compile(r"line \((\S+), (\S+)\), tau (\S+): +(\d+) branches; max \|sin\| between two kept gradients: "
                    r"median \S+, minimum (\S+), below 0\.1: (\d+)$")
TOTAL = re.compile(r"all: (\d+) branches \((\d+) with an output below 1e-6 dropped\); minimum (\S+); "
                   r"below 0\.1: (\d+); below 1e-3: (\d+)$")
FLOOR = 1e-3


def pins(plant=False):
    """the five files by SHA-256; fd_rank.py's seven blocks against their lines; its radius column against the json"""
    raw = {name: (HERE / "main_frame" / name).read_bytes() for name in PINS}
    if plant:
        b = bytearray(raw["cm_zero_line.py"])
        b[-2] ^= 1                                          # wrong on purpose (control (b)): one byte changed
        raw["cm_zero_line.py"] = bytes(b)
    sha_ok = all(hashlib.sha256(raw[n]).hexdigest() == PINS[n][1] for n in PINS)
    fd_raw = (HERE / "fd_rank.py").read_bytes()
    sha_ok = sha_ok and hashlib.sha256(fd_raw).hexdigest() == FD_SHA
    fd = fd_raw.decode("utf-8").splitlines()
    blk_ok = True
    for name, a, b in BLOCKS:
        mark = "# ---- verbatim: %s, lines %d-%d (main at %s)" % (PINS[name][0], a, b, REV)
        if fd.count(mark) != 1:
            blk_ok = False
            continue
        i = fd.index(mark) + 1
        src = raw[name].decode("utf-8").splitlines()[a - 1:b]
        blk_ok = blk_ok and fd[i:i + len(src)] == src
    pts = json.loads(raw["the_canonical_cusp.json"])["points"]
    col = sorted((p["tau"][1], p["L_max"], p["L_2"]) for p in pts if abs(p["tau"][0] - 0.25) < 1e-9)
    col_ok = [tuple(c) for c in FD._COL] == col
    ok = sha_ok and blk_ok and col_ok
    return ok, sha_ok, blk_ok, col_ok, len(col)


def rank_two_everywhere(minimum, n_below_floor, n_branches):
    """the claim's verdict on the count: there are branches, and on every one two kept gradients are not parallel"""
    return n_branches > 0 and minimum > FLOOR and n_below_floor == 0


def decisive():
    ok_pin, sha_ok, blk_ok, col_ok, ncol = pins()
    print("DECISIVE: the frame pinned: five files of main at %s and fd_rank.py by SHA-256 %s; fd_rank.py's seven "
          "copied blocks equal their lines %s; its radius column equals the %d points at Re tau = 1/4 %s: %s"
          % (REV, sha_ok, blk_ok, ncol, col_ok, ok_pin))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        FD.main()
    text = buf.getvalue()
    samples = [m.groups() for m in map(SAMPLE.search, text.splitlines()) if m]
    total = [m.groups() for m in map(TOTAL.search, text.splitlines()) if m]
    if len(samples) != 16 or len(total) != 1:
        print("fd_rank.py's output did not parse: %d samples, %d totals" % (len(samples), len(total)))
        return 2
    for p1, p2, tau, n, mn, b01 in samples:
        print("DECISIVE: line (%s, %s), tau %s: %s branches; least largest |sin| %s; below 0.1: %s"
              % (p1, p2, tau, n, mn, b01))
    n, dropped, mn, b01, b3 = total[0]
    print("DECISIVE: all: %s rows, %s with an output below 1e-6 dropped; least largest |sin| %s; below 0.1: %s; "
          "below 1e-3: %s" % (n, dropped, mn, b01, b3))
    ok = rank_two_everywhere(float(mn), int(b3), int(n))
    print("DECISIVE: f(d) = 2 on every row, so the ten outputs obey 10 - 2 = 8 relations per branch: %s" % ok)
    ok = ok and ok_pin
    print("DECISIVE: verdict: %s" % ("the claim holds on the sampled rows" if ok else "the claim FAILS"))
    return 0 if ok else 2


def frozen(tau, line, x0):
    with contextlib.redirect_stdout(io.StringIO()):
        return FD.outs(complex(x0, tau.imag), line)


def control():
    """(a) the old control's loop, with the claim's verdict applied to what it measures; (b) a planted pin"""
    h = 1e-5
    per_branch = []
    for line in ((Fr(1, 7), Fr(2, 7)), (Fr(2, 5), Fr(1, 10))):
        tau = complex(0.13, 2.2)
        o0 = frozen(tau, line, tau.real)
        ox = (frozen(tau + h, line, tau.real), frozen(tau - h, line, tau.real))
        oy = (frozen(tau + 1j * h, line, tau.real), frozen(tau - 1j * h, line, tau.real))
        for k in o0:
            if not all(k in d for d in (*ox, *oy)):
                continue
            keep = np.array([v > 1e-6 for v in o0[k][1]] + [True])
            G = np.stack([(ox[0][k][0] - ox[1][k][0]) / (2 * h), (oy[0][k][0] - oy[1][k][0]) / (2 * h)], 1)[keep]
            n = np.linalg.norm(G, axis=1)
            G = G[n > 1e-8] / n[n > 1e-8][:, None]
            s = max((abs(G[i, 0] * G[j, 1] - G[i, 1] * G[j, 0]) for i in range(len(G)) for j in range(i + 1, len(G))),
                    default=0.0)
            per_branch.append(s)
    s = np.array(per_branch)
    ok_a = rank_two_everywhere(s.min() if len(s) else 0.0, int(np.sum(s < FLOOR)), len(s))
    print("control (a): %d branches with Re tau frozen; largest |sin| between two kept gradients at most %.2e; %d "
          "below 1e-3; the claim's verdict on them: %s" % (len(s), s.max() if len(s) else 0.0, int(np.sum(s < FLOOR)),
                                                           "holds (the control has FAILED to fail)" if ok_a else
                                                           "fails, as it must"))
    ok_b = pins(plant=True)[0]
    print("control (b): one byte of a pinned file changed; the pins %s" % ("hold (the control has FAILED to fail)"
                                                                          if ok_b else "fail, as they must"))
    return 1 if (not ok_a and not ok_b) else 0


if __name__ == "__main__":
    sys.exit(control() if sys.argv[1:] == ["--control"] else decisive())
