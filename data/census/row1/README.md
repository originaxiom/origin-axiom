# Row 1's census data, frozen on main (2026-12-01)

**What this is.** The extraction behind chat1's census of the root under thirteen orderings (A94, sealed at `dd9b784d8` on
`chat1/web-seat`; card Q0119). The files here are byte-for-byte the outputs of chat1's
`relays/chat1_2026-11-29_row1_census/extract.py`, copied from `chat1/web-seat` at `7f89a8ca6`. They were made with SnapPy
3.3.2 and snappy_manifolds 1.4 on chat1's machine; SnapPy's numbers are numerical, not verified (A94 § 2.2, § 8). A94
itself is here, `A94_THE_ROW_1_CENSUS_DESIGN.md`, byte for byte as sealed (on chat1's branch at
`relays/CHAT1_TO_CC_2026-11-29_A94_THE_ROW_1_CENSUS_DESIGN.md`).

**Why it is frozen on main.** Both banking seats returned Q0119 on 2026-12-01 because its numbers came from SnapPy files
on the producer's branch, and SnapPy is not an allowed package at banking. With the data on main, a card cites these files
and their SHA-256s, and a banking seat re-ranks the orderings from them with allowed packages. This follows the frozen
census of one-cusped manifolds to 6 tetrahedra (`../census_le6_one_cusped.json`), which holds presentations but not the
volumes, cusp volumes, slopes or knot tables this census needs.

**What main checked before freezing** (`main_spotcheck/spotcheck.py`; main's own SnapPy 3.3.2 calls on main's machine,
seeded samples):

| part | sample | checked | result |
|---|---|---|---|
| `c5.json` (415 members, 29 census knots) | 40 members | tetrahedra, cusps; volume to 1e-9; maximal cusp volume to 1e-8 | 0 differ |
| `fill.json` (286 one-cusped orientable members) | 25 members | the slopes of length at most 6, exactly | 0 differ |
| `fill.json` | 15 members, 123 fillings | hyperbolic or exceptional, by A94 § 2.2's rule (a positively oriented solution of volume above 0.5 within 20 randomisations), main's own code | 0 differ |
| `knots_0.json` to `knots_3.json` (2,977 knots to 12 crossings) | 60 knots | the Alexander polynomial, by main's own Fox calculus (sympy) on presentations from main's own SnapPy calls, up to units | 0 differ |

**Not checked by main:** `arith.json` (shapes polished at 2,100 bits, LLL at 700 bits, each relation tested at 2,100 bits against 10^-600: the
deviation from A94 § 3 M6 that chat1's `extract.py` declares before any run), `closed_0.json` and `closed_1.json`,
`bundles.json`, `subst.json` and `words.json` (combinatorial, recomputable from A94's definitions with allowed packages),
and `dates.json` and `dates_scan1.json` (a scan of main's own history at `150453c4d`, recomputable from main). A banking seat
reads them as the producer's data, frozen, and recomputes what A94 lets it.

**SHA-256:**

```
d27efdeeeffccc875a93751dc1ba27a10717bf9754befa220d8a4cf457cf53d1  A94_THE_ROW_1_CENSUS_DESIGN.md
103d24b0f08802e218b205f6a22aab58ea76e9c0f61a6f1e4553c2faded8d9b0  arith.json
a46b52abb23b1e9ee20b54148dfaf12af23f1aad6e9632af670a1c705a8fa065  bundles.json
450313cfb19f2163979ba41ef21285cc295209047c30ea74e941ae7823e60df2  c5.json
289e0e4a0fc2f642d939f8b29ee31f90a51f9f5d3e110119abea7bdf287cc310  closed_0.json
7b272528819504adc3d0c791ea447792dcc418f31b5b4ef80ac134cb1f6734ea  closed_1.json
ced6c25cd9dff8df05cbdc01890f6ed627b318cf9e9f584582e06fe3182a9fc8  dates.json
c5cbe5e1844e453ed162b371759ed61fd735b97faab4c77b4904abd6e6f23325  dates_scan1.json
115b0d48b8cd045cd1d49eef5a70a7e1c102d805a527a05d34ad49560b433708  fill.json
07e1c6bf08a4fdc2e493a509a3fc5992e65309b1cadc436696f742a0b89dcaec  knots_0.json
41adb7b3dc21dcd9230786e247cd703bf5cd73c340d1191fc9778f715425907d  knots_1.json
66c1239212403029fbebef790fd5d946e4d1be8007f2d27e90eeac5cf8c6d442  knots_2.json
b7b95adb95a0b8d36a930fe074e0f9e016b51744adf5a20d9ce1fc571ac7a837  knots_3.json
bd3adbe679321ef5bcc47e016a05220400c68c90895f6bbcdc8967fe7731a8ad  subst.json
0d5af95d682b9cb9e8dd167c69ad2f084c2c80e28d9533c224d25ef0e906ca17  words.json
```
