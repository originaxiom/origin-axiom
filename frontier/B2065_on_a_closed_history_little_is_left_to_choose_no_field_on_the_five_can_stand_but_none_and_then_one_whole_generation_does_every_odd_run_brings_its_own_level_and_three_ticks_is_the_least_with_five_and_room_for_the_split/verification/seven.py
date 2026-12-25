"""At seven there is an end (sm3 and the SM seat, harvest rows 2201 and 2202): the tick's group with T^7 = 1 leaves 29 things. Main's own coset count again (things_by_order.py), with a limit that lets it finish. No data."""
import pathlib
src = (pathlib.Path(__file__).resolve().parent / 'things_by_order.py').read_text(); ns = {}; exec(src[src.index('import sys'):src.index("base = ['TAtab', 'TBta']")], ns)
t = ns['tc'](['TAtab', 'TBta', 'TTTTTTT'], ['T'], 'ABT', 700000); print('k = 7: %s things' % (len(t) if t else 'no end up to 700000'))
