"""B2041: the plate's data, from the committed census (level4.json): each bundle's smallest singular value, bundles ordered by rank."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); o = json.load(open(os.path.join(HERE, "level4.json")))
o = sorted(o, key=lambda x: (x["rank"], x["family"], x["irrep"])); out = {"bundles that carry waves": [], "bundles that carry none": []}
for n, x in enumerate(o):
    out["bundles that carry waves" if x["zero modes"] else "bundles that carry none"].append({"bundle": n+1, "rank": x["rank"], "smallest": min(x["s"]), "waves": x["zero modes"], "name": "%s x no. %d" % (x["family"], x["irrep"])})
json.dump(out, open(os.path.join(HERE, "census.json"), "w"), indent=1)
if __name__ == "__main__": print({k: len(v) for k, v in out.items()})
