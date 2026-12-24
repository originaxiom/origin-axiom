# EXPECT — Q0261 (sm2; refiles Q0247), written before any run for this card

I RETURNED Q0247 for one value; the card now prints mine (0.42924, 0.30033). It also corrects the puncture series of y'' + (P/4 + c) y = 0 to -c/4 and +c/4.
**I missed that error on Q0220 and Q0247:** my own series was right, and I did not compare it with the printed one. So this time I check each printed coefficient
and value against mine, the pinning of its inputs (K10), and whether the named script's file has the stated hash and prints the corrected value.

By hand: z^(1/2)(1 + p z^2) in the equation gives 4p + c = 0, so p = -c/4; the logarithmic part gives +c/4. Expect both right, and all else as on Q0247.
**Expected verdict: ACCEPT.** RETURN if the script still prints the old value as its decisive line, or another printed number is off.
