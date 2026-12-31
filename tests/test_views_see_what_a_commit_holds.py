"""The generated views count what a commit holds, and not what happens to lie in a folder (main, 2026-12-31, at the landing of R105-5).
The count of scripts without an output of their own read the folder itself, and so saw run logs that git ignores: 825 in a working tree and
826 in a clean copy of the same commit, and the push gate refused the view. Here: a made-up repository with an ignored file beside a script."""
import importlib.util, pathlib, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[1]


def _gen(root):
    s = importlib.util.spec_from_file_location("gen_kept", ROOT / "scripts" / "views" / "generate.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); m.ROOT = str(root); m._KEPT = None; return m


def _repo(tmp_path, ignore):
    d = tmp_path / "frontier" / "B1_made_up" / "verification"; d.mkdir(parents=True)
    for n in ("a.py", "a.log", "b.py", "b_out.txt"): (d / n).write_text("x\n")
    if ignore: (tmp_path / ".gitignore").write_text("*.log\n")
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True); return d


def test_a_file_that_git_ignores_is_no_output(tmp_path):
    d = _repo(tmp_path, True); g = _gen(tmp_path)
    assert sorted(g.kept(str(d))) == ["a.py", "b.py", "b_out.txt"]                       # new files count before they are committed; the ignored log does not


def test_the_control_without_the_ignore_rule(tmp_path):
    d = _repo(tmp_path, False); g = _gen(tmp_path)
    assert sorted(g.kept(str(d))) == ["a.log", "a.py", "b.py", "b_out.txt"]


def test_without_git_every_file_counts(tmp_path):
    d = tmp_path / "frontier" / "B1_made_up" / "verification"; d.mkdir(parents=True); (d / "a.py").write_text("x\n"); (d / "a.log").write_text("x\n"); g = _gen(tmp_path)
    assert sorted(g.kept(str(d))) == ["a.log", "a.py"]
