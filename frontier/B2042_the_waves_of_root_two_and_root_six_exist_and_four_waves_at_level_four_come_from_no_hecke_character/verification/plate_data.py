"""B2042: the plate's data, from the committed run (cm_run.txt): for each field, the best residual of a single series at each deep element."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); s = open(os.path.join(HERE, "cm_run.txt")).read()
ORDER = ["b^4", "b^6", "b^8", "b^12", "b^16", "b^32", "b^12 a^12", "b^16 a^12", "b^32 a^12"]
out = {"twelfth roots (the validation)": [], "sqrt2": [], "sqrt6": []}
for name, body in re.findall(r"## (.*?) \(cm_waves.py [^)]*\)\n(.*?)(?=\n## |\Z)", s, re.S):
    key = "twelfth roots (the validation)" if ("twelfth" in name or "validation" in name) else ("sqrt2" if name.startswith("sqrt2") else "sqrt6")
    for g, a, best in re.findall(r"  b\^(\d+) a\^(\d+): \d+ terms; residuals, smallest first: ([0-9.e+-]+)", body):
        lab = "b^%s" % g + ("" if a == "0" else " a^%s" % a); out[key].append({"element": ORDER.index(lab)+1, "label": lab, "best residual": float(best)})
json.dump(out, open(os.path.join(HERE, "plate.json"), "w"), indent=1)
if __name__ == "__main__": print({k: [(p["label"], p["best residual"]) for p in v] for k, v in out.items()})
