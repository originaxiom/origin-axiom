"""P-777: what the 354 entries record that do not verify and stand in lists of hashed files under other names than ARTIFACT_HASHES (2026-12-26).

    python3 what_the_lists_record.py            about ten seconds; reads the tree, and every version in HEAD's history of a file with the name of an entry

A list is a MANIFEST if its name says that it records files as they came (ORIGINALS_MANIFEST, SHA256_RECEIVED, SHA256_AS_RECEIVED, LARGE_OUTPUTS); any other is a SEAL. For each entry:
is the content with the recorded hash anywhere in the history, under any path?"""
import collections, fnmatch, hashlib, os, pathlib, re, subprocess, sys, threading
ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "GENESIS.md").is_file() and (p / "frontier").is_dir()); sys.path.insert(0, str(ROOT / "scripts" / "gates"))
import gates as g
CAME = re.compile(r"RECEIVED|ORIGINALS_MANIFEST|LARGE_OUTPUTS"); CODE = (".py", ".sage", ".sh"); DATA = (".json", ".jsonl", ".npz", ".log")
def broken():
    """[(list, entry's name, state, recorded hash)] under other names"""
    state = [e for e in g.hash_list_state(str(ROOT)) if e[3] != "VERIFIES" and not fnmatch.fnmatch(os.path.basename(e[1]), g.ARTIFACT_HASH_GLOB)]; want = {}
    for l in {e[1] for e in state}:
        for line in (ROOT / l).read_text(encoding="utf-8", errors="replace").split("\n"):
            e = g._hash_list_entry(line)
            if e: want[hashlib.sha256(("%s|%s|%s" % (l, e[1], e[0])).encode()).hexdigest()[:12]] = e
    return [(l, want[k][1] or "(no name)", s, want[k][0]) for k, l, _, s, _ in state]
def in_history(rows):
    """the recorded hashes whose content stands somewhere in HEAD's history, in a file with the name of an entry"""
    git = lambda *a, **k: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, **k); need = {r[3] for r in rows}; names = {os.path.basename(r[1]) for r in rows}; found = set()
    blobs = sorted({x[0] for x in (l.split(" ", 1) for l in git("rev-list", "--objects", "HEAD", text=True).stdout.splitlines()) if len(x) == 2 and os.path.basename(x[1]) in names})
    p = subprocess.Popen(["git", "-C", str(ROOT), "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    t = threading.Thread(target=lambda: (p.stdin.write(("\n".join(blobs) + "\n").encode()), p.stdin.close())); t.start()
    for _ in blobs:
        _, kind, n = p.stdout.readline().split(); d = p.stdout.read(int(n)); p.stdout.read(1)
        if kind == b"blob": found.add(hashlib.sha256(d).hexdigest())
    t.join(); p.wait(); return need & found
def table():
    rows = broken(); had = in_history(rows); out = collections.OrderedDict(); kind = lambda n: "a program" if n.endswith(CODE) else "data" if n.endswith(DATA) else "a page"
    for l, n, s, h in rows:
        what = "manifest" if CAME.search(os.path.basename(l)) else "seal"; c = out.setdefault((what, kind(n)), collections.Counter()); c["entries"] += 1; c["changed" if s == "MISMATCH" else "no such file now"] += 1; c["in the history"] += h in had
    return rows, had, out
if __name__ == "__main__":
    rows, had, T = table(); lists = {w: len({l for l, *_ in rows if bool(CAME.search(os.path.basename(l))) == (w == "manifest")}) for w in ("manifest", "seal")}
    print("%d entries in %d lists: %d in %d manifests, %d in %d seals" % (len(rows), sum(lists.values()), sum(c["entries"] for (w, _), c in T.items() if w == "manifest"), lists["manifest"], sum(c["entries"] for (w, _), c in T.items() if w == "seal"), lists["seal"]))
    for (w, k), c in sorted(T.items()): print("%-8s %-9s %3d entries: %3d changed, %3d no such file now; the recorded content is in the history for %d" % (w, k, c["entries"], c["changed"], c["no such file now"], c["in the history"]))
    print("the programs and data that a seal names:")
    for l, n, s, h in sorted(rows):
        if not CAME.search(os.path.basename(l)) and n.endswith(CODE + DATA): print("  %-6s %-46s %-9s %s" % (l.split("/")[1].split("_")[0], n, s.lower(), "in the history" if h in had else "not in the history"))
