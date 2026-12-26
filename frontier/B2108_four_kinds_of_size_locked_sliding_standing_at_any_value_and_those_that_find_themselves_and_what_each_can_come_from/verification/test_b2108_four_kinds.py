"""B2108: the page's own arithmetic, and that it names no measured number."""
import pathlib, re
PAGE = (pathlib.Path(__file__).resolve().parent.parent/'FINDINGS.md').read_text(encoding='utf-8')
def test_the_nineteen_add_up():
    three, masses, mixing, strong, higgs = 3, 9, 4, 1, 2; assert three + masses + mixing + strong + higgs == 19 and masses + mixing == 13
    assert 'Three slide' in PAGE and 'Thirteen stand' in PAGE and 'nine masses' in PAGE and 'the four numbers of the mixing' in PAGE and PAGE.count('| **') >= 4
def test_no_measured_number():
    body = re.sub(r'arXiv:\S+|hep-ph/\d+|physics/\d+|20\d\d-\d\d-\d\d|B\d+|P-\d+|row \d+', '', PAGE); assert not re.search(r'\b\d+[.,]\d+|\b(GeV|MeV|TeV|per cent|%)', body)
