"""GateFrame AEB harness. Scores every fixture (and any --file you pass) against
the rubric, prints the leaderboard, writes results.json. Run: python benchmark.py"""
import json, glob, os, argparse
from rubric import DIMENSIONS, MAX_SCORE
from score import score_record

def run(paths):
    rows = []
    for p in paths:
        rec = json.load(open(p))
        r = score_record(rec)
        rows.append({"file": os.path.basename(p), "format": rec.get("format", os.path.basename(p)),
                     **r})
    rows.sort(key=lambda x: x["total"], reverse=True)
    return rows

def table(rows):
    keys = [d["key"] for d in DIMENSIONS]
    hdr = ["Format"] + [d["name"][:4] for d in DIMENSIONS] + ["Total"]
    w = "  ".join(f"{h:>5}" if h!="Format" else f"{h:<44}" for h in hdr)
    print(w); print("-"*len(w))
    for r in rows:
        cells = "  ".join(f"{r['dimensions'][k]:>5}" for k in keys)
        print(f"{r['format'][:44]:<44}  {cells}  {r['total']:>3}/{MAX_SCORE}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", help="score one external log file")
    a = ap.parse_args()
    paths = [a.file] if a.file else sorted(glob.glob("fixtures/*.json"))
    rows = run(paths)
    print("\nGateFrame AEB — AI-Decision Evidence Benchmark\n")
    table(rows)
    json.dump({"rubric":[d["key"] for d in DIMENSIONS],"results":rows}, open("results.json","w"), indent=2)
    print("\nwrote results.json")
