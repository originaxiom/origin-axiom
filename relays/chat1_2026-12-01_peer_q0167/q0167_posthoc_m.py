#!/usr/bin/env python3
"""Post hoc, after the run and its referee: what does the M plant itself do? The referee found that part M's plant is
caught by construction: PEER_Q0116's main() prints no VERDICT line whenever its PLANT is non-empty, so part M fails
for any plant. This prints, as information only, the planted copy's own M3 line: if it reads False, the shift of
D_sigma by 0.01 is itself detected. It changes nothing in the check or its verdict.

    python3 relays/chat1_2026-12-01_peer_q0167/q0167_posthoc_m.py
"""
import contextlib
import io
import sys

sys.argv = ["q0116_lib.py"]
import q0116_lib as L                                     # noqa: E402

L.PLANT = {"M3"}
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    L.main()
lines = buf.getvalue().splitlines()
for ln in lines:
    if ln.startswith("DECISIVE: M3") or ln.startswith("DECISIVE: VERDICT") or ln.startswith("CONTROL"):
        print("(captured) " + ln[len("DECISIVE: "):] if ln.startswith("DECISIVE: ") else "(captured) " + ln)
print("(information) the planted copy prints a VERDICT line: %s" % any(ln.startswith("DECISIVE: VERDICT")
                                                                        for ln in lines))
