#!/usr/bin/env python3
"""Overhangs of every printed part, the way up it prints, measured by SolidCraft.

    python3 overhangs.py singer_66 [--all]

Each part's print face (body.print_face in build/<machine>.json) gives its build direction: straight
up out of the bed. inspect.overhang.report lists each face steeper than 45 degrees from vertical; this
prints them biggest first, with where they are, and what they most likely are. Faces under 2 mm2 (the
edges of holes and cones) are left out unless --all is given. Run build.py first.
"""
import json
import os
import subprocess
import sys
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    key = sys.argv[1]
    show_all = "--all" in sys.argv
    prof = tomllib.load(open(os.path.join(HERE, "machines", key + ".toml"), "rb"))
    design = os.path.join(HERE, "out", key, prof["file"] + ".sc")
    script = json.load(open(os.path.join(HERE, "build", key + ".json")))["commands"]
    faces = [(c["params"]["body"], c["params"]["point"]) for c in script if c["command"] == "body.print_face"]
    # build direction: away from the print face. Find the face's normal from the body's bounding box:
    # the print face is the side of the box the point lies on.
    cmds = [{"command": "inspect.measure", "params": {"bodies": [b]}} for b, _ in faces]
    res = run(design, cmds)
    dirs = []
    for (b, pt), r in zip(faces, res):
        bb = r["bodies"][0]["bbox"]
        best = min(((abs(pt[k] - bb[s][k]), k, s) for k in range(3) for s in ("min", "max")))
        _, k, s = best
        d = [0, 0, 0]
        d[k] = 1 if s == "min" else -1
        dirs.append(d)
    cmds = [{"command": "inspect.overhang.report",
             "params": {"body": b, "direction": d, "angle": 45, "angle_tolerance_deg": 0.5}}
            for (b, _), d in zip(faces, dirs)]
    res = run(design, cmds)
    for (b, _), d, r in zip(faces, dirs, res):
        fs = sorted(r["faces"], key=lambda f: -f["area_mm2"])
        big = [f for f in fs if show_all or f["area_mm2"] >= 2]
        print("%s (builds along %s): %d faces past 45 deg, %.0f mm2%s" % (
            b, d, len(fs), r["total_area_mm2"], "" if not r.get("unchecked") else ", unchecked: %s" % r["unchecked"]))
        for f in big:
            p = f["steepest_point_mm"]
            print("   %7.1f mm2  %5.1f deg  at (%.1f, %.1f, %.1f)" % (f["area_mm2"], f["steepest_angle_deg"], *p))


def run(design, cmds):
    path = os.path.join(HERE, "build", "overhangs.json")
    out = path.replace(".json", ".results.json")
    with open(path, "w") as f:
        json.dump({"commands": cmds}, f)
    p = subprocess.run(["solidcraft-cli", "run", path, "--in", design, "--results", "--json-out", out, "--quiet"],
                       capture_output=True, text=True)
    if p.returncode:
        sys.exit((p.stdout + p.stderr)[-1500:])
    return json.load(open(out))


if __name__ == "__main__":
    main()
