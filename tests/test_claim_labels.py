"""The author's ruling of 2026-10-29, items 1 and 4, by the gate `claim-labels` (register rows P-407, P-885)."""
import importlib.util
import json
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


C = _load("claim_labels_under_test", "scripts/checks/claim_labels.py")
G = _load("gates_for_claim_labels", "scripts/gates/gates.py")
GOOD = {"label": "FORCED", "of": "the number of copies", "scope": "within frame E", "by": "B2085", "for": "any comparable object"}
CARD = "# The frame's card\n## The continuous configurations\n## The discrete choices\n## The outputs\n## The conditions\n## The null\n"


@pytest.fixture
def repo(tmp_path):
    folder = tmp_path / "frontier/B9001_a_planted_arc"
    folder.mkdir(parents=True)
    git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=tmp_path, check=True, capture_output=True)
    git("init", "-q", "-b", "main")

    def commit(**files):
        for name, text in files.items():
            name = {"card": "CARD.md", "findings": "FINDINGS.md", "verdict": "arc_verdict.json"}[name]
            (folder / name).write_text(text if isinstance(text, str) else json.dumps(text))
        git("add", "-A")
        git("commit", "-qm", "x")
    commit.root = tmp_path
    return commit


def V(**k):
    return {"id": "B9001", "verdict": "PROVED", "labels": [GOOD], "opens_frame": False, **k}


def test_the_gate_refuses_a_claim_without_a_label(repo):
    repo(verdict=V(), findings="f\n")
    ok, said = G.gate_claim_labels(repo.root, 9001)
    assert ok is True and "1 arc(s)" in said and "FORCED 1" in said
    bare = V()
    del bare["labels"]
    repo(verdict=bare)
    ok, said = G.gate_claim_labels(repo.root, 9001)
    assert ok is False and "B9001: no `labels`" in said


@pytest.mark.parametrize("labels, verdict, word", [
    ([], "PROVED", "no `labels`"),
    ([{**GOOD, "label": "LIKELY"}], "PROVED", "none of the labels"),
    ([{**GOOD, "scope": " "}], "PROVED", "FORCED without scope"),
    ([{k: v for k, v in GOOD.items() if k != "by"}], "PROVED", "FORCED without by"),
    ([{k: v for k, v in GOOD.items() if k != "for"}], "PROVED", "does not say for what"),
    ([GOOD], "NEGATIVE", "says EXCLUDED or NOT FOUND"),
    ([{"label": "OTHER", "of": "x", "scope": "y", "by": "B1"}], "OPEN", "does not say why none of the labels fits"),
])
def test_what_a_label_must_have(labels, verdict, word):
    bad = C.label_problems(V(labels=labels, verdict=verdict))
    assert len(bad) == 1 and word in bad[0], bad


def test_what_passes():
    """what fits no label is accepted when it says so, and a review may also say something about the object"""
    other = {"label": "OTHER", "of": "a value", "scope": "one run", "by": "B1", "why": "measured to nine digits, not derived"}
    for labels, verdict in (([other], "OPEN"), ([other], "NEGATIVE"), ([GOOD, {"label": "RECORD"}], "PROVED"),
                            ([{"label": "RECORD"}], "PROVED"), ([{"label": "CHOSEN", "of": "x", "scope": "y", "by": "B1"}], "PROVED"),
                            ([{"label": "NOT FOUND", "of": "x", "scope": "y", "by": "B1"}], "NEGATIVE")):
        assert C.label_problems(V(labels=labels, verdict=verdict)) == []


def test_a_frame_has_its_card_before_its_findings(repo):
    folder = repo.root / "frontier/B9001_a_planted_arc"
    said = lambda: C.frame_problems(json.loads((folder / "arc_verdict.json").read_text()), folder, repo.root)
    repo(verdict=V(opens_frame=None))
    assert "is not said" in said()[0]
    repo(verdict=V(opens_frame=True))
    assert "has no CARD.md" in said()[0]
    repo(card=CARD.replace("## The null\n", ""))
    assert len(said()) == 1 and "no heading for the null" in said()[0]
    repo(card=CARD)
    repo(findings="f\n")
    assert said() == []


def test_a_card_that_comes_with_the_findings_is_refused(repo):
    repo(verdict=V(opens_frame=True), card=CARD, findings="f\n")
    ok, said = G.gate_claim_labels(repo.root, 9001)
    assert ok is False and "was not committed before its FINDINGS.md" in said


def test_the_record_passes_and_the_rule_is_written_where_an_arc_is_banked():
    ok, said = G.gate_claim_labels()
    assert ok, said
    assert "`opens_frame`" in (ROOT / "docs/BANKING_PROTOCOL.md").read_text() and "`claim-labels`" in (ROOT / "WORKING_RULES.md").read_text()
