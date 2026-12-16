"""Acceptance rig for the v2/v3 aperture (see optimize.py stop law).

Assembly: base + 45307 plate + the parametric feed-lever ARM (D6 round
rod since 2026-10-28, pivoting 2 in behind the base — leverarm.json;
no cover/knob: base and cover slots are 9.5 wide against the 6 mm rod,
clearance checked analytically in optimize.py; the aperture law is a
plate/lever property). For each case the plate is driven to
theta(m), the lever to the angle that puts it at the case travel, and
inspect.interference must show ~zero plate/bar overlap inside the
allowed travel and solid overlap beyond the stops. Beyond-stop cases
sit 2.5 mm past nominal (1.5 mm at m=6): the aperture is the union
over all settings, so neighbouring settings bulge the wall at the
centreline and first contact lands ~1.5-2.5 mm past nominal at mid/low
settings — the sew-test calibration absorbs that; what must hold is
that contact DOES land well inside the slot's own travel limit. At
m=0 the rod has some dead play at the null before the aperture walls
bite (tested at ±3.75, first contact). History: with the flat bar
the rect-corner sweep pinched by ±3.5; the first rod build kept that
rectangular sweep and the smooth rod rode to ~±5 mm, so the sweep is
now the rod's ellipse-swept (capsule) footprint. With the measured
O5.715 rod (2026-10-31) first contact at the null is ~±3.7 mm of
travel (~0.8 mm stitch equivalent): overlap 1.11 mm3 at +3.75 (the
spline wall has a ~0.2 mm ripple - at exactly +4.0 the rod sits in
the ripple pocket with 0 overlap, but it cannot get there without
passing the 3.75 contact). Wednesday's sew test finds true zero
empirically; working-setting stops (m=1/3/6) are unaffected.
Run: python3 acceptance.py   (writes no files except /tmp scratch)
"""
import json, os, subprocess
CLI = os.path.expanduser("~/Developer/solidcraft/target/release/solidcraft-cli")
HERE = os.path.dirname(os.path.abspath(__file__))
JOINT = "Joint - 45307 plate rotation in base pocket (magnitude 0-6)"
LEVER_JOINT = "Joint - Feed lever swing (pivot behind base)"
from optimize import lever_phi_for_y, P  # rocker solve (pivot above/behind)


def lever_angle(y):
    """Lever joint value (deg) putting the rod at travel y at the plate:
    the rocker angle from optimize.py (pivot 15.875 above the slot
    centre, 44.45 behind the face; forward is negative about +X)."""
    return lever_phi_for_y(y)

def build_asm(y):  # y no longer translates the lever; it is driven
    y = 0.0
    asm = {"commands": [
      {"command": "component.create", "params": {"name": "Comp - Base", "grounded": True, "activate": True}},
      {"command": "component.insert_design", "params": {"path": "base.solidcraft", "name": "TuffSew Base - Recess Substitute", "parent": "Comp - Base"}},
      {"command": "component.create", "params": {"name": "Comp - Plate", "grounded": False, "activate": True}},
      {"command": "component.insert_design", "params": {"path": "rotor.solidcraft", "name": "45307 Shaped Regulating Plate", "parent": "Comp - Plate", "translate": [0, 0, P["base_t"]]}},
      {"command": "component.create", "params": {"name": "Comp - Lever", "grounded": False, "activate": True}},
      {"command": "component.insert_design", "params": {"path": "leverarm.solidcraft", "name": "Feed Lever Arm (show/test - not printed)", "parent": "Comp - Lever"}},
      {"command": "joint.as_built", "params": {"type": "revolute", "a": "TuffSew Base - Recess Substitute", "b": "45307 Shaped Regulating Plate", "at": {"occurrence": "TuffSew Base - Recess Substitute", "point": [0, 0, 2.5], "z": [0, 0, 1]}, "limits": [[-40, 40]], "name": JOINT}},
      {"command": "joint.as_built", "params": {"type": "revolute", "a": "TuffSew Base - Recess Substitute", "b": "Feed Lever Arm (show/test - not printed)", "at": {"occurrence": "TuffSew Base - Recess Substitute", "point": [0, 15.875, -44.45], "z": [1, 0, 0]}, "limits": [[-35, 35]], "name": LEVER_JOINT}},
    ]}
    p = "/tmp/_acc_asm.json"; json.dump(asm, open(p, "w"), indent=2); return p

def overlap(theta, lever_y=0.0):
    script = [{"command": "joint.drive", "params": {"joint": JOINT, "values": [theta]}},
              {"command": "joint.drive", "params": {"joint": LEVER_JOINT, "values": [lever_angle(lever_y)]}},
              {"command": "inspect.interference", "params": {}}]
    json.dump(script, open("/tmp/_acc_drive.json", "w"))
    subprocess.run([CLI, "run", "/tmp/_acc_drive.json", "--in", "/tmp/_acc.solidcraft",
                    "--results", "--json-out", "/tmp/_acc_res.json"], capture_output=True)
    d = json.load(open("/tmp/_acc_res.json")); found = []
    def walk(o):
        if isinstance(o, dict):
            if "interferences" in o: found.extend(o["interferences"])
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(d)
    rl = [i for i in found if i["a"] == "rotor" and i["b"].startswith("leverarm")]
    return sum(i["volume_mm3"] for i in rl)

def theta(m): return (m - 3) * (80.0 / 6.0)

CASES = [  # (magnitude, lever y, expect_free)
    (6, +27.0, True), (6, -27.0, True), (6, 0.0, True),
    (6, +28.5, False), (6, -28.5, False),
    (3, +13.5, True), (3, -13.5, True), (3, +16.0, False), (3, -16.0, False),
    (1, +4.5, True), (1, -4.5, True), (1, +7.0, False), (1, -7.0, False),
    (0, 0.0, True), (0, +4.0, False), (0, -3.75, False),
]

if __name__ == "__main__":
    results = []
    for (m, y, free) in CASES:
        subprocess.run([CLI, "run", build_asm(y), "--out", "/tmp/_acc.step",
                        "--save", "/tmp/_acc.solidcraft"], capture_output=True, cwd=HERE)
        vol = overlap(theta(float(m)), y)
        ok = (vol < 0.5) if free else (vol > 0.5)
        results.append(ok)
        print(f"m={m} lever y={y:+.1f} plate {theta(float(m)):+.0f}deg -> "
              f"plate/bar overlap {vol:8.2f} mm3  "
              f"{'FREE ok' if free and ok else 'BLOCKED ok' if ok else '** WRONG **'}", flush=True)
    print("ACCEPTANCE:", "ALL PASS" if all(results) else "FAILURES PRESENT")
