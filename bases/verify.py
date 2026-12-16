#!/usr/bin/env python3
"""Compare a generated base with a reference design, part by part, with SolidCraft's inspect.compare.

    python3 verify.py tuffsew_super_deluxe TuffSew/TuffSew_base.sc     (GPT's v8, from its zip)
    python3 verify.py singer_66 Singer66/Singer66_assembly.sc          (GPT's v4: differs by the hold-down)

The reference is inserted into the generated design (its bodies come in as "<name> (2)") and each
pair of same-named bodies is compared: where their surfaces disagree by more than the tolerance, and
the volume of each region one has and the other doesn't. Run build.py first.
"""
import json
import os
import subprocess
import sys
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    key, ref = sys.argv[1], os.path.abspath(sys.argv[2])
    tol = float(sys.argv[3]) if len(sys.argv) > 3 else 0.01
    with open(os.path.join(HERE, "machines", key + ".toml"), "rb") as f:
        prof = tomllib.load(f)
    design = os.path.join(HERE, "out", key, prof["file"] + ".sc")
    script = json.load(open(os.path.join(HERE, "build", key + ".json")))["commands"]
    bodies = [c["params"]["body_name"] for c in script if c["params"].get("body_name")]
    cmds = [{"command": "component.activate", "params": {"component": "root"}},
            {"command": "component.insert_design", "params": {"path": ref, "name": "Reference", "parent": "root"}}]
    for n in bodies:
        cmds.append({"command": "inspect.compare", "params": {"a": n, "b": n + " (2)", "tolerance": tol,
                                                               "spacing": 0.5}})
    path = os.path.join(HERE, "build", key + ".verify.json")
    with open(path, "w") as f:
        json.dump({"commands": cmds}, f)
    res_path = path.replace(".json", ".results.json")
    p = subprocess.run(["solidcraft-cli", "run", path, "--in", design, "--results", "--json-out", res_path, "--quiet"],
                       capture_output=True, text=True)
    res = json.load(open(res_path)) if os.path.exists(res_path) else []
    if p.returncode != 0 or len(res) < len(cmds):
        print(p.stdout[-2000:], p.stderr[-2000:])
        sys.exit("verify failed after %d of %d commands" % (len(res), len(cmds)))
    worst = 0.0
    print("%-28s %10s %13s %13s  %s" % ("part", "max dev mm", "only here cm3", "only ref cm3", "verdict"))
    same = True
    for n, r in zip(bodies, res[2:]):
        dev = r["deviation"]["max_mm"]
        a, b = r["only_in_a"], r["only_in_b"]
        worst = max(worst, abs(dev))
        same &= bool(r.get("identical"))
        print("%-28s %10.4f %13.3f %13.3f  %s" % (n, dev, a["volume_mm3"] / 1000, b["volume_mm3"] / 1000,
                                                 "identical" if r.get("identical") else "DIFFERENT"))
        for x in (a.get("list") or a.get("items") or [])[:4] + (b.get("list") or b.get("items") or [])[:4]:
            print("      ", json.dumps(x)[:300])
    print("largest deviation %.4f mm: %s" % (worst, "every part identical" if same else "parts differ"))
    json.dump(res[2:], open(res_path.replace(".results", ".compare"), "w"), indent=1)


if __name__ == "__main__":
    main()
