#!/usr/bin/env python3
"""P-885 failing control for IMTAU: freezing Re(tau)=0 misses negative V_xx and 2D saddle instability."""

from __future__ import annotations

import pathlib
import sys

import mpmath as mp
import verify_x_im_tau_principle as v


def main() -> int:
    _, _, p30 = v.build_p30()
    r1 = v.run_imtau_1(p30)
    det_h = mp.mpf(r1["planted_control_pc1_1d_freeze_det_hess"])
    if det_h < 0 and r1["susy_ss_strict_2d_minima_out_of_96"] == 0:
        print(f"CONTROL FAILED AS EXPECTED: 1D Re(tau)=0 well is a 2D Earnshaw saddle with det(Hess)={mp.nstr(det_h, 6)} < 0 (0/96 minima)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
