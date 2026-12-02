"""2026-12-02 (Review 94's R94-1; main's M115; register row P-885): custody's opening docstring said the sighting log's
`what` is "card" or "script", where WHATS admits eight kinds. The docstring now names each kind, in WHATS's order, with
the file it names; these tests hold the list to WHATS, and each file it names to the path the code sights."""
import importlib.util
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m)
    return m


CU = _load("custody_for_m115", "scripts/queue/custody.py")
BK = _load("banking_for_m115", "scripts/queue/banking.py")
PN = _load("peer_note_for_m115", "scripts/queue/peer_note.py")


def _kinds():
    """{kind: its words} from the docstring's list, in its order"""
    doc = CU.__doc__
    block = doc[doc.index("THE KINDS"):]
    block = block[:block.index("\n\n")]
    out, last = {}, None
    for line in block.splitlines():
        m = re.match(r'^    "([a-z]+)"\s{2,}(.*)$', line)
        if m:
            last = m.group(1)
            out[last] = m.group(2)
        elif last and line.startswith(" " * 18):
            out[last] += " " + line.strip()
    return out


def test_the_docstring_names_every_kind_of_whats_in_its_order():
    assert list(_kinds()) == list(CU.WHATS), (list(_kinds()), CU.WHATS)
    assert "`what` being \"card\" or \"script\"" not in CU.__doc__


def test_each_kind_names_the_file_the_round_sights():
    kinds, cid = _kinds(), "Q0001"
    assert "relays/claims/CLAIM_" in kinds["card"]
    assert PN.note_path(cid).replace(cid, "<card>") in kinds["peer"]
    for k, path in BK.paths(cid).items():
        assert pathlib.PurePosixPath(path).name.replace(cid, "<card>") in kinds[k], (k, kinds[k])
    assert BK.DIR in kinds["expect"]
    assert pathlib.PurePosixPath(BK.abstain_path(cid)).name.replace(cid, "<card>") in kinds["abstain"]


def test_every_kind_the_code_logs_is_one_of_whats():
    """the banking files are sighted under their keys in banking.paths; the abstention, the card, its script and the peer
    note under their own words"""
    assert set(BK.paths("Q0001")) <= set(CU.WHATS)
    text = (ROOT / "scripts" / "queue" / "intake.py").read_text(encoding="utf-8")
    pairs = set(re.findall(r'(?:\["card_path"\]|\(p|note_path\(cid\)|\["path"\]), "([a-z]+)"\)', text))
    direct = set(re.findall(r'CU\.sight\([^\n]*?"([a-z]+)", at\)', text))
    assert pairs == {"card", "script", "peer"} and direct == {"abstain"}, (pairs, direct)
    assert pairs | direct <= set(CU.WHATS)
