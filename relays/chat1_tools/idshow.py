"""The seat's digit mask, rebuilt 2026-12-22 after the workspace was replaced (the original was never committed).
usage: idshow.py [--hot | --card] <file> [lo hi [regex]]
Default (strict): every digit is hidden on every line, except inside identifiers (M119, Q0241, P-885, B1788, H52, A130,
CH-V3d, S306m, R1, W-L1, dates, times, commit hashes, file paths' identifiers) and the fixed phrase "0 of 19".
A number written as a word is hidden on a line that names a mass, a ratio, an angle, a factor, a generation, a doublet or
a triplet (main's M125). The strict mode is the default and the one this seat uses for main's text.
--hot: digits are hidden only on hot lines (trigger words, tables, code blocks) and on their neighbours, 2 either side.
--card: for the card of a peer check: whole numbers, simple fractions and powers of ten are shown; every decimal and
every percentage is hidden, on every line, so no output value of a frame is printed.
Superscript, subscript and fraction digits are hidden as digits are."""
import re, sys
a = sys.argv[1:]
hotmode, cardmode = '--hot' in a, '--card' in a
a = [x for x in a if x not in ('--hot', '--card')]
L = open(a[0], encoding='utf-8', errors='replace').read().split('\n')
lo, hi = (int(a[1]), int(a[2])) if len(a) >= 3 else (1, len(L))
rx = re.compile(a[3], re.I) if len(a) >= 4 else None
HOT = re.compile(r'mass|ratio|scale|sector|lepton|quark|yukawa|ckm|pmns|cabibbo|neutrino|electron|muon|tau\b|top\b|bottom|charm|'
                 r'strange|up\b|down\b|higgs|[gmkt]ev\b|ev\b|coupling|alpha|alphabet_s|angle|mixing|jarlskog|delta|magnitude|'
                 r'nature|measured|observed|experiment|data|value|target|predict|sigma|σ|within|percent|%|factor|weinberg|'
                 r'sin|cos|exponent|run\b|big run|frame c|nineteen|score|hit|miss|residual|error|look|block|times|tends|lead|limit|heaviest|lightest|generation|doublet|triplet|times the|m_[a-z]|v_[a-z]|y_', re.I)
ID = re.compile(r'0 of 19\b|\b20\d\d-\d\d-\d\d(?:[T ]\d\d:\d\d)?|\b\d\d:\d\d(?::\d\d)?(?= ?UTC)|'
                r'\b(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b|'
                r'\b[QMBAHSPCKRVLWEDF]\d+[a-z]?\d?\b(?!\.\d)|\bP-\d+[a-z]?\b|\b[A-Z]{1,4}-[A-Z]*\d+[a-z]?\b|\bfam\d-v\d-unset-\d\d\b|'
                r'\bchat\d\b|\bweb-st\d+-\d+\b|\bweb\d\b|\bagy-?\d+\b|\bReview \d+\b|\bPR ?#\d+\b')
DIG = re.compile(r'[0-9⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉½⅓⅔¼¾⅕⅖⅗⅘⅙⅚⅛⅜⅝⅞]+(?:[.,][0-9]+)*')
DEC = re.compile(r'\d*\.\d+(?:\.\.\.)?(?:\s*(?:x|\*)\s*10\^?-?\d+)?|~?\d+(?:\.\d+)?\s*(?:%|percent)')
WORDS = re.compile(r'\b(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|half|halves|third|thirds|quarter|quarters|'
                   r'fifth|fifths|twice|thrice|double|triple|hundred|thousand)\b', re.I)
NEAR = re.compile(r'heaviest|lightest|generation|doublet|triplet|times the|mass|ratio|angle|factor', re.I)
def mask(s):
    if not cardmode and NEAR.search(s): s = WORDS.sub('#', s)
    if cardmode: return DEC.sub('#', s)
    out, i = [], 0
    for m in ID.finditer(s):
        out += [DIG.sub('#', s[i:m.start()]), m.group(0)]; i = m.end()
    return ''.join(out) + DIG.sub('#', s[i:])
hot, code = set(), False
for i, l in enumerate(L):
    fence = l.lstrip().startswith('```')
    if fence or code or l.lstrip().startswith('|') or HOT.search(l):
        hot.update(range(i - 2, i + 3))
    if fence: code = not code
for i in range(max(lo, 1) - 1, min(hi, len(L))):
    if rx and not rx.search(L[i]): continue
    h = (not hotmode) or i in hot
    print('%5d%s %s' % (i + 1, '*' if h else ' ', mask(L[i]) if h else L[i]))
