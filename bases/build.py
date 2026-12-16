#!/usr/bin/env python3
"""Build sewing machine bases from their profiles in machines/.

    python3 build.py singer_66                        # one machine
    python3 build.py tuffsew_super_deluxe singer_66   # several
    python3 build.py all                              # every profile in machines/
    python3 build.py singer_66 --set rim_height=80 --set "tenon_z=rim_height/2"
    python3 build.py singer_66 --style hinges=sailrite_cartridge --variant hinged

For each machine this writes out/<machine>/:
    <file>.sc          the SolidCraft design: every part as a component, assembled, with its parameters
    <file>.step        the assembly
    stl/*.stl          one STL per printed part, laid on the face it prints on
    report.txt         sizes, volumes and the checks (closed solids, no overlaps, floor clearance)
    parameters.txt     every parameter: expression, value and note
and the command script it ran, build/<machine>.json. It needs solidcraft-cli on the PATH.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from basegen import build as basebuild  # noqa: E402


def load(key, sets, styles=()):
    path = os.path.join(HERE, "machines", key + ".toml")
    with open(path, "rb") as f:
        prof = tomllib.load(f)
    prof.setdefault("params", {})
    for s in styles:
        k, _, v = s.partition("=")
        prof[k.strip()] = v.strip()
    for s in sets:
        name, _, value = s.partition("=")
        try:
            value = float(value)
        except ValueError:
            pass
        prof["params"][name.strip()] = value
    return prof


def run(script, results, design=None):
    cmd = ["solidcraft-cli", "run", script, "--results", "--json-out", results, "--quiet"]
    if design:
        cmd += ["--in", design]
    p = subprocess.run(cmd, capture_output=True, text=True)
    out = json.load(open(results)) if os.path.exists(results) else []
    return p.returncode, p.stdout + p.stderr, out


def build_one(key, sets, styles=(), variant=None):
    t0 = time.time()
    prof = load(key, sets, styles)
    if variant:
        key = "%s-%s" % (key, variant)
    b = basebuild.build(prof)
    d = b.d
    out = os.path.join(HERE, "out", key)
    os.makedirs(os.path.join(out, "stl"), exist_ok=True)
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True)
    sc_path = os.path.join(out, prof["file"] + ".sc")
    script = os.path.join(HERE, "build", key + ".json")
    d.write(script, save_as=sc_path, stl_dir=os.path.join(out, "stl"), step=os.path.join(out, prof["file"] + ".step"))
    rc, log, res = run(script, os.path.join(HERE, "build", key + ".results.json"))
    cmds = json.load(open(script))["commands"]
    problems = []
    for c, r in zip(cmds, res):
        if isinstance(r, dict) and (r.get("error") or r.get("warning")):
            problems.append("%s %s: %s" % (c["command"], c["params"].get("name", ""), r.get("error") or r.get("warning")))
    if rc != 0 or len(res) < len(cmds):
        print(log.strip()[-3000:])
        m = re.search(r"step (\d+)", log)
        if m and int(m.group(1)) <= len(cmds):
            failed = cmds[int(m.group(1)) - 1]
            print("FAILED at command %s: %s %s" % (m.group(1), failed["command"], json.dumps(failed["params"])[:600]))
        raise SystemExit("%s: build failed" % key)
    report = check(key, prof, b, sc_path)
    report.insert(0, "%s base: %d parameters, %d commands, built in %.0f s with %s" % (
        prof["name"], len(d.params), len(cmds), time.time() - t0, version()))
    for pr in problems:
        report.append("WARNING " + pr)
    with open(os.path.join(out, "parameters.txt"), "w") as f:
        f.write("# %s base: every parameter in the design, its expression, value (mm or deg) and note\n" % prof["name"])
        for n, p in d.params.items():
            f.write("%-34s %-58s %10.4f  %s\n" % (n, p["expr"], d.values[n], p["comment"]))
    with open(os.path.join(out, "report.txt"), "w") as f:
        f.write("\n".join(report) + "\n")
    print("\n".join(report))
    return b


def version():
    return subprocess.run(["solidcraft-cli", "--version"], capture_output=True, text=True).stdout.strip()


def check(key, prof, b, sc_path):
    """Measure every body and look for overlaps between parts, on the saved design."""
    bodies = list(b.d.bodies)
    script = os.path.join(HERE, "build", key + ".check.json")
    cmds = [{"command": "inspect.measure", "params": {"bodies": [n]}} for n in bodies]
    cmds.append({"command": "inspect.interference", "params": {}})
    with open(script, "w") as f:
        json.dump({"commands": cmds}, f)
    rc, log, res = run(script, os.path.join(HERE, "build", key + ".check.results.json"), sc_path)
    lines = []
    if rc != 0 or len(res) < len(cmds):
        return ["CHECK FAILED: " + log.strip()[-2000:]]
    lines.append("%-28s %9s  %-26s %s" % ("part", "volume", "size (mm)", "solid"))
    for n, r in zip(bodies, res):
        m = (r.get("bodies") or [r])[0] if isinstance(r, dict) else {}
        vol = m.get("volume_mm3")
        bb = m.get("bbox") or m.get("bounding_box") or {}
        lo, hi = bb.get("min"), bb.get("max")
        size = "%.2f x %.2f x %.2f" % tuple(h - l for l, h in zip(lo, hi)) if lo and hi else "?"
        closed = m.get("closed", m.get("is_closed", m.get("valid")))
        lines.append("%-28s %8.1f cm3 %-26s %s" % (n, (vol or 0) / 1000, size, closed))
    low = prof.get("lowest_part_below_bed")
    if low is not None:
        gap = b.v("seat_height") - float(low)
        lines.append("lowest part under the bed (%.1f mm below its bearing face) clears the floor top by %.1f mm%s" % (
            float(low), gap, "" if gap >= 3 else "  <-- TOO CLOSE"))
    else:
        lines.append("bed bearing face %.1f mm above the floor top (set lowest_part_below_bed to check the clearance)"
                     % b.v("seat_height"))
    inter = res[-1]
    over = inter.get("interferences", inter.get("pairs", [])) if isinstance(inter, dict) else []
    lines.append("overlaps between parts: %d%s" % (len(over), "" if not over else " " + json.dumps(over)[:800]))
    return lines


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("machines", nargs="+", help="profile names in machines/, or all")
    ap.add_argument("--set", action="append", default=[], metavar="NAME=VALUE",
                    help="override a parameter for this build (a number in mm, or an expression)")
    ap.add_argument("--style", action="append", default=[], metavar="KIND=STYLE",
                    help="override a style for this build: seat=, handles= or hinges=")
    ap.add_argument("--variant", metavar="NAME", help="write to out/<machine>-NAME instead of out/<machine>")
    a = ap.parse_args()
    keys = a.machines
    if keys == ["all"]:
        keys = sorted(f[:-5] for f in os.listdir(os.path.join(HERE, "machines"))
                      if f.endswith(".toml") and not f.startswith("_"))
    for k in keys:
        build_one(k, a.set, a.style, a.variant)


if __name__ == "__main__":
    main()
