#!/usr/bin/env python3
import json,sys
from pathlib import Path
H=Path(__file__).resolve().parent
def main():
    f=[]; L=json.loads((H/"ledger.json").read_text())
    b=json.loads((H/"data/baseline.json").read_text()); c=json.loads((H/"data/compositional.json").read_text())
    e=json.loads((H/"data/e280.json").read_text()); s=json.loads((H/"data/sonnet.json").read_text())
    vals={x["id"]:x for x in L["entries"]}
    if vals["DSL-baseline"]["solved"]!=b["solved"]: f.append("baseline")
    if vals["Compositional-DSL"]["solved"]!=c["solved"]: f.append("compositional")
    if vals["E280-object-centric"]["solved"]!=e["test_exact_solved"]: f.append("e280")
    if vals["Sonnet-5.5-subset"]["solved"]!=29 or vals["Sonnet-5.5-subset"]["status"]!="BLOCKED_CREDIT_CORRECTED": f.append("sonnet")
    if vals["Sonnet-5.5-subset"]["parseable_accuracy"]!=s["parseable_accuracy"]: f.append("sonnet parseable")
    if vals["Sonnet-5.5-subset"]["n"]==400: f.append("must not claim full set")
    print(json.dumps({k:vals[k]["accuracy"] for k in vals} | {"fails":f},indent=1))
    print("PASS" if not f else "FAIL"); return 0 if not f else 1
if __name__=="__main__": sys.exit(main())
