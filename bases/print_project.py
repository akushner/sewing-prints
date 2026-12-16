#!/usr/bin/env python3
"""Make a Bambu Studio project (A1, one filament per plate) from a built base's STLs.

    python3 print_project.py singer_66                 # out/singer_66/singer_66_base-A1.3mf
    python3 print_project.py singer_66 --keep          # also keep the slicer's G-code (see plates.py)

Run build.py first. The parts are laid out and the project written by the plate tool in
printable-steam-engines/scripts/plates.py (set PLATES_PY if it is elsewhere), which slices every plate
with Bambu Studio as a check. A table of plate times and plastic (.txt) and a drawing (.svg) go beside it.

Settings: PETG, 0.20 mm Standard, 4 walls, 15 % cubic, tree support at a 28 degree threshold, auto brim.
At 28 degrees the 30-degree groove roofs and floor edges get no support; the handle pockets do.
Slicer times for the Singer 66 handwheel U frame (Bambu Studio 2.9.2, Dec 2026):
    Strength, 4 walls, 25 % gyroid (the TuffSew as printed)   19h47
    Standard, 4 walls, 25 % rectilinear                       16h37
    Standard, 4 walls, 15 % cubic (this)                      14h16
    Standard, 3 walls, 15 % cubic                             12h53
    Standard, 2 walls, 15 % rectilinear                       11h12
Walls take about half the time; PETG is held to 8 mm3/s by its A1 filament preset, so speed settings
change little. Cubic is a 3D pattern with no crossings in a layer: strong in every direction and quick.
"""
import json
import os
import subprocess
import sys
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
PLATES = os.environ.get("PLATES_PY", os.path.join(HERE, "..", "..", "printable-steam-engines", "scripts", "plates.py"))

FILAMENT = {"name": "White PETG", "colour": "#FFFFFF", "type": "PETG", "preset": "Generic PETG @BBL A1"}
DEFAULTS = {
    "wall_loops": "4",
    "sparse_infill_density": "15%",
    "sparse_infill_pattern": "cubic",
    "enable_support": "1",
    "support_type": "tree(auto)",
    "support_threshold_angle": "28",
    "brim_type": "auto_brim",
}
TITLES = {"U": "U frame", "tenon": "loose tenon", "floor": "floor panel", "hinge_cartridge": "hinge cartridge"}


def title(stem):
    side, _, kind = stem.partition("_")
    return "%s %s" % (side, TITLES.get(kind, kind.replace("_", " ")))


def main():
    key, extra = sys.argv[1], sys.argv[2:]
    with open(os.path.join(HERE, "machines", key + ".toml"), "rb") as f:
        prof = tomllib.load(f)
    out = os.path.join(HERE, "out", key)
    stl = os.path.join(out, "stl")
    if not os.path.isdir(stl):
        sys.exit("no STLs in %s: run build.py %s first" % (stl, key))
    names = sorted(n for n in os.listdir(stl) if n.endswith(".stl"))
    # Each U frame has a plate to itself (left free, the tool tucks a tenon into its opening, where the
    # frame's support runs into it); a floor half shares its plate with a tenon and a hinge cartridge.
    floors = [n[:-4] for n in names if n.endswith("_floor.stl")]
    others = [n[:-4] for n in names if not n.endswith(("_U.stl", "_floor.stl"))]
    plate_of = {}
    for i, stem in enumerate(others):
        plate_of[stem] = title(floors[i % len(floors)])
    parts = []
    for name in names:
        stem = name[:-4]
        plate = title(stem) if stem.endswith(("_U", "_floor")) else plate_of[stem]
        parts.append({"name": stem.lower(), "title": title(stem), "stl": os.path.join(stl, name),
                      "filament": FILAMENT["name"], "plate": plate, "optional": False,
                      # nothing on a floor panel is flatter than the 28 degree threshold: no support, and no room
                      # kept round it for support, so a tenon fits beside it
                      "settings": {"enable_support": "0"} if stem.endswith("_floor") else {}})
    manifest = {"name": prof["file"], "defaults": DEFAULTS, "filaments": [FILAMENT], "parts": parts}
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True)
    path = os.path.join(HERE, "build", key + ".plates.json")
    with open(path, "w") as f:
        json.dump(manifest, f, indent=1)
    project = os.path.join(out, prof["file"] + "-A1.3mf")
    cmd = [sys.executable, PLATES, out, "--manifest", path, "--out", project,
           "--process", "0.20mm Standard @BBL A1"] + extra
    sys.exit(subprocess.run(cmd).returncode)


if __name__ == "__main__":
    main()
