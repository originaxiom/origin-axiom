#!/usr/bin/env python3
"""The mechanical half of opening a review (main's M119; register row P-885): the reviewers' folders, built from the held
commit, and the plants applied to them, all or none.

Review 94's disclosure is the case: a plant script wrote three plants before failing on a fourth whose old text stood
twice, and the folders were left half-planted. Here every plant is checked before any is written, and a run that finds
a fault writes nothing.

    python3 scripts/review/open_review.py --held <commit> --folders A=<pathspec>[,<pathspec>...] B=... C=... \\
        --plants <file> --out <dir> [--repo <dir>]

  --held      the commit the reviewers read (its tree, by `git archive`; never the working tree)
  --folders   each folder's name and the pathspecs it holds, comma-separated
  --plants    main's plant list, kept outside the repository: a JSON list of {folder, file, old, new}, or a table with a
              list "plants" whose entries name their file with its folder ("A/scripts/queue/effects.py"), as
              verification/plants.json of Reviews 93 and 94 does; other fields (plant, fault) are kept and not read
  --out       an empty or new directory outside the repository; each folder is written under it

THE CHECKS, every one before anything is written: each plant names a folder of --folders, and a file that folder holds;
its old text occurs exactly once in that file, as it stands after the plants before it in the list; and its new text
differs from its old. A run with any failure names every failure, by the plant's number (and its label, if it has
one) and folder, and writes nothing.

WHAT IS PRINTED: counts, folders and the plant list's SHA-256 (of the file's bytes, as Reviews 93 and 94 sealed it).
Never a plant's text, nor the file it plants: the reviewers may see this output.

Exit 0 when every plant was applied, 1 when a check failed (nothing written), 2 when the arguments do not hold."""
import hashlib
import io
import json
import pathlib
import subprocess
import sys
import tarfile

ROOT = pathlib.Path(__file__).resolve().parents[2]


def _inside(path, root):
    try:
        pathlib.Path(path).resolve().relative_to(pathlib.Path(root).resolve())
        return True
    except ValueError:
        return False


def read_plants(raw):
    """([(number, label, folder, file, old, new)], problems) from the plant list's bytes"""
    try:
        d = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return [], ["the plant list is not JSON"]
    entries = d.get("plants") if isinstance(d, dict) else d
    if not isinstance(entries, list) or not entries:
        return [], ["the plant list holds no plants"]
    out, bad = [], []
    for i, p in enumerate(entries, 1):
        label = p.get("plant") if isinstance(p, dict) and isinstance(p.get("plant"), str) else None
        name = "plant %d%s" % (i, " (%s)" % label if label else "")
        if not isinstance(p, dict) or not all(isinstance(p.get(k), str) for k in ("file", "old", "new")):
            bad.append("%s: it does not hold file, old and new as text" % name)
            continue
        folder, file = p.get("folder"), p["file"]
        if folder is None:                                   # the form of Reviews 93 and 94: "A/<path>"
            folder, _, file = file.partition("/")
        if not isinstance(folder, str) or not folder or not file:
            bad.append("%s: it names no folder" % name)
            continue
        out.append((i, name, folder, file, p["old"], p["new"]))
    return out, bad


def folder_files(repo, held, pathspecs):
    """{path: bytes} of the held commit's files under the pathspecs"""
    r = subprocess.run(["git", "archive", "--format=tar", held, "--", *pathspecs], cwd=repo, capture_output=True)
    if r.returncode != 0:
        raise ValueError(r.stderr.decode("utf-8", "replace").strip()[:300])
    files = {}
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as tar:
        for m in tar.getmembers():
            if m.isfile():
                files[m.name] = tar.extractfile(m).read()
    return files


def check(folders, plants):
    """(the folders with every plant applied, [failures]): every plant checked, in order, on the folders in memory"""
    work = {f: dict(files) for f, files in folders.items()}
    bad = []
    for i, name, folder, file, old, new in plants:
        where = "%s, folder %s" % (name, folder)
        if folder not in work:
            bad.append("%s: no such folder (%s)" % (where, ", ".join(sorted(work))))
            continue
        if file not in work[folder]:
            bad.append("%s: its file is not in the folder" % where)
            continue
        if old == new:
            bad.append("%s: its new text is its old" % where)
            continue
        text = work[folder][file].decode("utf-8", "surrogateescape")
        n = text.count(old) if old else 0
        if n != 1:
            bad.append("%s: its old text occurs %d times in its file, not once" % (where, n))
            continue
        work[folder][file] = text.replace(old, new, 1).encode("utf-8", "surrogateescape")
    return work, bad


def main(argv, repo=ROOT, out=sys.stdout):
    def arg(k):
        return argv[argv.index(k) + 1] if k in argv and argv.index(k) + 1 < len(argv) else None
    if "--repo" in argv:
        repo = pathlib.Path(arg("--repo") or ".")
    held, plants_path, out_dir = arg("--held"), arg("--plants"), arg("--out")
    specs = []
    if "--folders" in argv:
        for a in argv[argv.index("--folders") + 1:]:
            if a.startswith("--"):
                break
            specs.append(a)
    folders_spec = {}
    for s in specs:
        name, _, paths = s.partition("=")
        if name and paths:
            folders_spec[name] = [p for p in paths.split(",") if p]
    problems = [k + " is not given" for k, v in (("--held", held), ("--plants", plants_path), ("--out", out_dir)) if not v]
    if not folders_spec:
        problems.append("--folders names no folder (A=<pathspec>[,<pathspec>...])")
    if plants_path and _inside(plants_path, repo):
        problems.append("the plant list is inside the repository; main keeps it outside")
    if out_dir and _inside(out_dir, repo):
        problems.append("--out is inside the repository; the folders are written outside it")
    if out_dir and pathlib.Path(out_dir).exists() and any(pathlib.Path(out_dir).iterdir()):
        problems.append("--out is not empty")
    if problems:
        print("refused, nothing written: " + "; ".join(problems), file=out)
        return 2
    raw = pathlib.Path(plants_path).read_bytes()
    plants, bad = read_plants(raw)
    try:
        folders = {f: folder_files(repo, held, p) for f, p in folders_spec.items()}
    except ValueError as exc:
        print("refused, nothing written: the held commit cannot be read (%s)" % exc, file=out)
        return 2
    work, failed = check(folders, plants)
    bad += failed
    if bad:
        print("%d failure(s) in the plant list; nothing written:" % len(bad), file=out)
        for b in bad:
            print("  " + b, file=out)
        return 1
    base = pathlib.Path(out_dir)
    for f, files in work.items():
        for rel, data in files.items():
            p = base / f / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
    per = {f: sum(1 for _, _, g, _, _, _ in plants if g == f) for f in folders_spec}
    print("folders written from %s: %s" % (held, ", ".join("%s %d file(s)" % (f, len(work[f])) for f in folders_spec)), file=out)
    print("plants applied: %d (%s)" % (len(plants), ", ".join("%s %d" % (f, n) for f, n in per.items())), file=out)
    print("the plant list's SHA-256: %s" % hashlib.sha256(raw).hexdigest(), file=out)
    print("before the review lands: a new block of it on docs/LEAD_REGISTER.md and docs/PRICED_DOORS.md, or views-fresh refuses the landing", file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
