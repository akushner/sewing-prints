"""Generate the TuffSew regulator as SolidCraft JSON scripts.

Captured-plate architecture (2026-10-27 correction, from Aaron's Singer 201
photos): there is NO pivot pin. The regulating plate is a disc captured in a
pocket and capped by the cover, rotating about the plate centre. The knob's
screw passes through the cover's arc slot and drives the plate; moving the
knob rotates the plate. The knob sits in the upper-right quadrant (Barracuda
CudaStitch layout, Aaron 2026-10-27) and rotates clockwise/downward to
restrict the stitch length. The TuffSew lever is NOT spring-loaded (Aaron
2026-10-27: neither the Singer 15/201 nor the TuffSew has a spring-loaded
feed lever), so the aperture is a narrow two-wall envelope slot tangent to
the lever on both walls -- not the Singer's wide one-working-edge opening.

Singer part names (Central Michigan Sewing Supplies listing VO1862, photo 01):
  45306  Fixed Indicator Cover        -> our cover (carries the scale)
  45307  Shaped Regulating Plate      -> our rotating aperture plate
  45308  Regulating-Plate Assembly    -> the Singer assembly of the two above
The TuffSew has no casting recess (head face confirmed flat, Aaron
2026-10-27), so this design adds a printed base with a rim pocket that
stands in for the Singer casting's recess. It has no Singer number:
  TuffSew Base - Recess Substitute (bolts to the casting, holds 45307)
The lock knob is the analogue of the Singer's thumb screw:
  Locking Thumb Knob (drives + locks 45307 through the 45306 arc slot)

Native SolidCraft parametric techniques used, per part:
  - parameters.add dimension tables at the head of every script; disc
    diameters are driven by sketch dimensions ("name = value"), the
    workflow SolidCraft itself uses, so opening the design and editing
    a dimension rebuilds the part.
  - Dimensioned sketches (sketch.create + sketch.dimension) for every
    disc/pocket/knob profile; slot, spline, arc and text geometry in
    sketches for everything else.
  - solid.extrude (new / join / cut, through_all where a cut must pass)
    for discs, ears, slots, holes and the capture pocket.
  - solid.loft between two dimensioned circles for the knob grip taper.
  - solid.hole (counterbore) for the two casting mount holes.
  - solid.fillet for rim edge breaks and the knob top; solid.chamfer
    for lead-in / handling breaks on the underside edges.
  - solid.emboss (deboss) for the scale numerals and F/R labels.
  - timeline.rename names every hole/fillet/chamfer/emboss (those
    features take no name at creation) and timeline.group gathers each
    part's features into one named, contiguous group, so the feature
    list reads as a build recipe in the SolidCraft UI.

Reads the feasible geometry from optimize.py, derives the cam aperture
envelope, and emits one script per part plus an assembly script into this
directory. Run each part script with:
  solidcraft-cli run <part>.json --out <part>.step --save <part>.solidcraft
Run the assembly from this directory (part .solidcraft files beside it):
  solidcraft-cli run assembly.json --out assembly.step --save assembly.solidcraft

Wednesday's lever-path/feed measurements replace the provisional feed()
map in optimize.py and this script re-emits everything. File names stay
short (base/rotor/cover/knob) so the assembly's relative references hold;
the Singer names live on the components, bodies, groups and features
inside the designs, where Aaron will read and touch them up.
"""
import json, math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from optimize import (P, SETTINGS, SCALE_S, R_LEV, PIVOT, aperture_points,
                      feed, rot, theta_of, lock_angle as _lock_angle,
                      lock_pos_plate, lock_pos_world, choose, LEVER_BAR_W,
                      CSINK_DEPTH, CSINK_TOP_D,
                      PIVOT_Y, PIVOT_DEPTH, ATTACH_DEPTH, lever_phi_for_y)
from optimize import optimize as _opt

OUT = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------ chosen geometry
CANDS = _opt()
(_score, R_LOCK, PHI0, TRAVEL, DIRECTION, ROTOR_R, _m) = choose(CANDS)
print(f"chosen margins: {{{', '.join(f'{k}: {v:.2f}' for k, v in _m.items())}}}")
COVER_R = ROTOR_R + 2.0
BASE_R = COVER_R
EAR_C = BASE_R + 4.0          # ear centre radius (48)
EAR_Y0 = EAR_C - P["ear_h"] / 2  # ear inner edge radius (41)
BOUNDARY = aperture_points()   # v2 fan-swept aperture, 120 CCW points, plate frame

# Singer / TuffSew part names (see module docstring).
NAME_BASE = "TuffSew Base - Recess Substitute"
NAME_PLATE = "45307 Shaped Regulating Plate"
NAME_COVER = "45306 Fixed Indicator Cover"
NAME_KNOB = "Locking Thumb Knob"


def lock_angle(m):
    return _lock_angle(m)


LOCK0 = lock_pos_plate()


def slot_start():
    """Low-angle (m=0) end of the knob arc slot, world frame, from centre."""
    a = math.radians(lock_angle(0.0))
    return (R_LOCK * math.cos(a), R_LOCK * math.sin(a))


def r2(p):
    return [round(p[0], 3), round(p[1], 3)]


# ------------------------------------------------------------ script helpers
def cmd(command, **params):
    return {"command": command, "params": params}


def param(name, expr, unit, comment):
    return cmd("parameters.add", name=name, expression=str(expr), unit=unit,
               comment=comment)


def sketch(name, plane="XY", offset=None):
    p = {"name": name, "plane": plane}
    if offset is not None:
        p["offset"] = offset
    return cmd("sketch.create", **p)


def circle(center, diameter):
    return cmd("sketch.circle.center", center=r2(center), diameter=diameter)


def dim_circle(diameter_param, diameter_value):
    # The outer circle is the first curve of its sketch, hence c1.
    return cmd("sketch.dimension", entities=["c1"], type="diameter",
               value=f"{diameter_param} = {diameter_value}")


def finish():
    return cmd("sketch.finish")


def extrude(distance=None, operation="new", name=None, through_all=False,
            direction=None, taper=None):
    p = {"operation": operation}
    if through_all:
        p["through_all"] = True
    else:
        p["distance"] = distance
    if taper is not None:
        p["taper"] = taper
    if direction:
        p["direction"] = direction
    if name:
        p["name"] = name
    return cmd("solid.extrude", **p)


# Glyph style for the cover scale (Aaron 2026-11-21): the old 3.4 mm
# Liberation Sans regular digits have a ~0.45 mm stroke - exactly one
# 0.4 mm nozzle line width (~0.45), so Bambu's slicer thins/fragments
# them (the 0.2 mm nozzle printed them fine but took ~10 h). Arial
# Bold at 5.0 mm measures ~0.93 mm stroke = two full lines, and its
# bold face is a real installed font on Aaron's Mac (the built-in
# Liberation Sans has NO bold face - the kernel refuses bold with it).
# Digits are ROTATED so each glyph's top points radially outward
# toward its tick (baseline along the tangent): upright 5 mm digits
# touch their neighbours and merge into one body, upright bold is
# clean only up to ~3.8 mm (0.70 mm stroke, still under two lines),
# while rotated 5 mm digits stay separate and slice as solid filled
# strokes - verified by slicing digit coupons in Bambu Studio at
# 0.4 mm nozzle / 0.20 mm Strength and rendering the top-layer
# toolpaths (old = hollow single lines, rotated = solid). F and R
# stay upright at the slot ends.
# (centre offset from the text anchor, mm, measured per glyph at 5 mm:
# anchor is baseline-left; the glyph box sits up/right of it.)
GLYPH_FONT = "Arial"
GLYPH_H = 5.0
GLYPH_CENTRE = {  # char: (dx, dy) anchor -> glyph bounding-box centre
    "0": (1.92, 2.51), "1": (1.65, 2.51), "2": (1.85, 2.51),
    "3": (1.92, 2.51), "4": (1.93, 2.51), "5": (1.99, 2.51),
    "6": (1.97, 2.51), "F": (2.24, 2.50), "R": (2.76, 2.50),
}


def scale_glyph_items():
    """(text, at, height, font, bold, angle) for the cover scale:
    magnitudes 0..6 inside the knob arc, F/R at the lever-slot ends.
    Shared by the 45306 cover (debossed) and the separate numerals
    inlay design, so the two can never drift apart. `at` is computed
    so each glyph's bounding-box CENTRE lands on its target point;
    digits are rotated (angle = their arc angle - 90) so the glyph
    top points radially outward; F/R stay upright (angle 0)."""
    items = []
    num_r = R_LOCK + P["scale_num_r"]
    for s in SCALE_S:
        ang_deg = lock_angle(float(s))
        ang = math.radians(ang_deg)
        cx, cy = num_r * math.cos(ang), num_r * math.sin(ang)
        dx, dy = GLYPH_CENTRE[str(s)]
        th = math.radians(ang_deg - 90.0)
        rx = dx * math.cos(th) - dy * math.sin(th)
        ry = dx * math.sin(th) + dy * math.cos(th)
        items.append((str(s), [round(cx - rx, 3), round(cy - ry, 3)],
                      GLYPH_H, GLYPH_FONT, True, round(ang_deg - 90.0, 3)))
    # F/R centres sit left of the lever slot at the old centres
    # (x -9.2, y +/-38.2) so the labels keep their relationship to
    # the slot ends at the larger size.
    for label, cyy in (("F", 38.2), ("R", -38.2)):
        dx, dy = GLYPH_CENTRE[label]
        items.append((label, [round(-9.2 - dx, 3), round(cyy - dy, 3)],
                      GLYPH_H, GLYPH_FONT, True, 0.0))
    return items


GLYPH_BODY_NAMES = ([f"Stitch length {s}" for s in SCALE_S] +
                    ["F - forward", "R - reverse", "F/R divider line (zero)"])


def ear_profiles():
    """Clamp-ear outlines (top/bottom) with TANGENT-ARC shoulders and
    rounded outer corners, all in the sketch (Aaron 2026-10-28).

    Instead of a rectangle butted into the disc (whose boolean
    junction edge is a sharp sliver the kernel refuses to fillet),
    each ear outline runs: top edge, outer corner arc (ear_corner_r),
    straight side, then a shoulder arc of radius wing_arc_r tangent
    to the side AND tangent to the disc circle (arc centre outside
    the disc at (+-(ear_w/2 + r), yc) with |(centre)| = DISC_R + r),
    landing on the circle, a chord across inside the disc, and the
    mirrored arcs up the other side. The plan outline is
    tangent-continuous end to end: no junction or corner edges are
    left for solid fillets to choke on. Curves are chained by point
    references ("l2.end" etc.) so each loop is topologically closed,
    not merely coincident in coordinates.
    """
    hw = P["ear_w"] / 2
    top = EAR_C + P["ear_h"] / 2
    r = P["wing_arc_r"]
    R = BASE_R  # base and cover discs are both D88
    cx = hw + r
    yc = math.sqrt((R + r) ** 2 - cx ** 2)
    dx, dy = R / (R + r) * cx, R / (R + r) * yc
    cr = P["ear_corner_r"]
    k = round(cr * 0.70711, 3)
    cmds = []
    lc = ac = 1  # curve id counters within this sketch (l1.., a1..)
    for sy in (1, -1):
        ty = round(sy * top, 3)
        imy = round(sy * (top - cr), 3)          # corner-arc inner y
        T_R = [hw, round(sy * yc, 3)]
        D_R = [round(dx, 3), round(sy * dy, 3)]
        D_L = [round(-dx, 3), round(sy * dy, 3)]
        T_L = [-hw, round(sy * yc, 3)]
        C_R = [round(cx, 3), round(sy * yc, 3)]
        C_L = [round(-cx, 3), round(sy * yc, 3)]
        l1, l2, l3, l4 = (f"l{lc + i}" for i in range(4))
        a1, a2, a3, a4 = (f"a{ac + i}" for i in range(4))
        if sy > 0:
            t_arc_R = dict(center=C_R, start=f"{l2}.end", end=D_R)
            t_arc_L = dict(center=C_L, start=f"{l3}.end", end=T_L)
            line3_from, line4_from = f"{a2}.end", f"{a3}.end"
        else:
            t_arc_R = dict(center=C_R, start=D_R, end=f"{l2}.end")
            t_arc_L = dict(center=C_L, start=T_L, end=f"{l3}.end")
            line3_from, line4_from = f"{a2}.start", f"{a3}.start"
        cmds += [
            cmd("sketch.line", points=[[-hw + cr, ty], [hw - cr, ty]]),
            cmd("sketch.arc.three_point", start=f"{l1}.end",
                end=[hw, imy],
                through=[round(hw - cr + k, 3), round(sy * (top - cr) + sy * k, 3)]),
            cmd("sketch.line", points=[f"{a1}.end", T_R]),
            cmd("sketch.arc.center_point", **t_arc_R),
            cmd("sketch.line", points=[line3_from, D_L]),
            cmd("sketch.arc.center_point", **t_arc_L),
            cmd("sketch.line", points=[line4_from, [-hw, imy]]),
            cmd("sketch.arc.three_point", start=f"{l4}.end",
                end=f"{l1}.start",
                through=[round(-hw + cr - k, 3), round(sy * (top - cr) + sy * k, 3)]),
        ]
        lc += 4
        ac += 4
    return cmds


def slot_centers():
    half = P["slot_len"] / 2 - P["slot_w"] / 2
    return (0.0, -half), (0.0, half)


def group(features, name):
    return cmd("timeline.group", features=features, name=name)


def rename(default, name):
    return cmd("timeline.rename", feature=default, name=name)


def write_script(fname, commands):
    path = os.path.join(OUT, fname)
    with open(path, "w") as f:
        json.dump({"commands": commands}, f, indent=2)
    print(f"wrote {fname} ({len(commands)} commands)")
    return path


SLOT_FLARE = 0.75   # lever-slot length growth per mm of stack height
                    # (end walls ~53 deg from the face, flaring front)

# ------------------------------------------------------------ BASE
def base_script():
    # The base carries the capture: a rim ring (disc + pocket cut) whose
    # pocket holds the 45307 plate — the printed stand-in for the recess
    # in the Singer's casting (the TuffSew head is flat, confirmed
    # 2026-10-27, so the base must provide the pocket). The plate rotates
    # about the plate centre inside the pocket; there is no pivot pin
    # and no pivot bore. The base bolts to the casting on the two
    # original screws (44.45 mm pitch); four M3 screws (two per ear,
    # top and bottom) clamp the cover to the base only and sandwich
    # the plate — no new holes in the casting. The pocket floor is the
    # base disc's top face (z = base_t).
    sk_disc = "Sketch - Base disc outline (dimensioned D88)"
    f_disc = "Base disc - main plate blank (extrude)"
    sk_ears = "Sketch - Clamp ears, top + bottom tabs"
    f_ears = "Clamp ears - tabs for 4x cover screws (join)"
    sk_cut = "Sketch - 4x cover-screw holes in clamp ears"
    f_cut = "Cut - Cover-screw holes in clamp ears (through)"
    sk_mslot = "Sketch - Oblong casting-mount slots (1/8 in each side of nominal centre)"
    f_mslot = "Cut - Oblong mount slots through base (10-32 clearance, slotted)"
    sk_seat_r = "Sketch - Oblong counterbore mouth R at pocket floor (#6-40 flat head)"
    f_seat_r = "Cut - Oblong counterbore R for #6-40 flat head, head below pocket floor"
    sk_seat_l = "Sketch - Oblong counterbore mouth L at pocket floor (#6-40 flat head)"
    f_seat_l = "Cut - Oblong counterbore L for #6-40 flat head, head below pocket floor"
    sk_slot = "Sketch - Lever slot at base back (squared ends, 2.75 in)"
    sk_slot2 = "Sketch - Lever slot at pocket floor (squared, flared toward front)"
    f_slot = "Cut - Lever slot through pocket floor (squared ends, front flare)"
    sk_hex = "Sketch - #4-40 nut hex recesses in wings (4x, back face)"
    f_hex = "Cut - #4-40 nut hex recesses in wings (glue-in nuts, back face)"
    sk_cone = "Sketch - Nut recess conical roofs (hex, at recess depth)"
    f_cone = "Cut - Conical roofs over nut recesses (support-free, no stringy ceiling)"
    sk_rim = "Sketch - Capture rim outer disc (dimensioned D88)"
    f_rim = "Capture rim - pocket wall blank (join)"
    sk_pocket = "Sketch - Capture pocket (dimensioned D84.5 slip fit)"
    f_pocket = "Cut - Capture pocket for 45307 plate"
    f_fillet = "Fillet - Capture rim top edge break"
    f_chamfer = "Chamfer - Base underside handling break"
    cmds = [
        param("base_t", P["base_t"], "mm", "Base thickness (Z 0..base_t; pocket floor at base_t)"),
        param("mount_pitch", P["mount_pitch"], "mm", "Original casting screw pitch, MEASURED 1.75 in"),
        param("mount_d", P["mount_d"], "mm", "Casting screw clearance for 10-32 (0.201 in; M5 alt 5.5, see README)"),
        param("mount_cbore_d", P["mount_cbore_d"], "mm", "#6-40 flat-head counterbore diameter (5/16 in head + clearance)"),
        param("mount_cbore_depth", P["mount_cbore_depth"], "mm", "Counterbore depth from pocket floor (head below floor; >=1/8 in thread engagement)"),
        param("mount_slot_extend", P["mount_slot_extend"], "mm", "Oblong mount slot extension each side of nominal centre (1/8 in, stock-plate style)"),
        param("nut_recess_af", P["nut_recess_af"], "mm", "#4-40 nut hex recess across-flats (11/32 nut + glue clearance)"),
        param("nut_recess_depth", P["nut_recess_depth"], "mm", "#4-40 nut hex recess depth from the back face"),
        param("slot_len", P["slot_len"], "mm", "Lever slot length, MEASURED 2.5 in"),
        param("slot_w", P["slot_w"], "mm", "Lever slot width (photo est. - caliper Wed)"),
        param("base_ear_hole", P["base_ear_hole"], "mm", "Cover-screw hole in base ear (#8 clearance into wing nut)"),
        param("pocket_depth", P["pocket_depth"], "mm", "Capture pocket depth (rotor thickness + 0.5 spin clearance)"),
        param("rim_fillet", P["base_rim_fillet"], "mm", "Capture rim top edge-break radius (0.8 in 0.46 kernel; 1.0 fails - see optimize.py)"),
        param("base_chamfer", P["base_chamfer"], "mm", "Base underside edge chamfer distance"),
        # Disc + clamp wings in ONE sketch and ONE extrusion to the
        # full stack height (Aaron 2026-10-28, tangent-arc ears): the
        # wing shoulders are tangent to the disc in the sketch, so
        # there is no boolean junction edge at all. (Two-step
        # disc-then-ears fails: the kernel cannot union curved faces
        # that meet at a tangency.) The blank rises base_t + rotor_t
        # everywhere; the capture pocket cut below then forms the
        # pocket floor at base_t and the rim, and the wings keep the
        # full height as the cover clamp land (at base_t alone they
        # left a rotor_t air gap under the cover ears, Aaron
        # 2026-10-27).
        sketch(sk_disc),
        circle((0, 0), 2 * BASE_R),
        dim_circle("base_d", 2 * BASE_R),
        *ear_profiles(),
        finish(),
        extrude(distance="base_t + pocket_depth", operation="new", name=f_disc),
        sketch(sk_cut),
        circle((P["ear_screw_dx"], EAR_C), P["base_ear_hole"]),
        circle((-P["ear_screw_dx"], EAR_C), P["base_ear_hole"]),
        circle((P["ear_screw_dx"], -EAR_C), P["base_ear_hole"]),
        circle((-P["ear_screw_dx"], -EAR_C), P["base_ear_hole"]),
        finish(),
        extrude(operation="cut", through_all=True, direction="positive",
                name=f_cut),
        # #4-40 nut pockets in the BACK of the clamp wings (Aaron
        # 2026-10-28): hex recesses (circumscribed polygon, radius =
        # across-flats/2) for glue-in #4-40 nuts; #4-40 screws
        # screws come through the 45306 cover from the front. Nut
        # sits flush with the back plane (recess is INTO the wing),
        # so the base still mounts flat.
        sketch(sk_hex),
        *[cmd("sketch.polygon.circumscribed",
              center=[sx * P["ear_screw_dx"], sy * EAR_C],
              radius=P["nut_recess_af"] / 2, sides=6)
          for sx in (1, -1) for sy in (1, -1)],
        finish(),
        extrude(distance="nut_recess_depth", operation="cut",
                direction="positive", name=f_hex),
        sketch(sk_pocket, offset="base_t"),
        circle((0, 0), P["rim_id"]),
        dim_circle("rim_id", P["rim_id"]),
        finish(),
        extrude(distance="pocket_depth", operation="cut", direction="positive",
                name=f_pocket),
        # Conical recess roofs (Aaron fit check 2026-10-31): the flat
        # recess ceiling prints unsupported and stringy; taper the hex
        # from recess depth up to the screw hole at the wing face
        # (~54 deg walls, near self-supporting). If the bought #4-40 nuts
        # are thinner than 3.96, drop nut_recess_depth and the cone
        # gets gentler still.
        sketch(sk_cone, offset="nut_recess_depth"),
        *[cmd("sketch.polygon.circumscribed",
              center=[sx * P["ear_screw_dx"], sy * EAR_C],
              radius=P["nut_recess_af"] / 2, sides=6)
          for sx in (1, -1) for sy in (1, -1)],
        finish(),
        extrude(distance=round(P["base_t"] + P["pocket_depth"] - P["nut_recess_depth"], 3),
                operation="cut", direction="positive",
                taper=-29.6, name=f_cone),
        # Capture rim: full disc on top of the base, then the pocket cut.
        # Casting mounts (Aaron 2026-10-28): 10-32 flat head Phillips
        # (assumed; M5 alternative in README), OBLONG like the stock
        # TuffSew / Sailrite plates (Aaron's photo): the 10-32 clearance
        # (mount_d) is slotted mount_slot_extend (1/8 in) each side of
        # the nominal centre along the pitch line, and the 82 deg
        # countersink seat is swept along the slot (loft between the
        # mouth stadium at the pocket floor and the throat stadium
        # where the cone meets the slot width), so the flat head seats
        # and clamps anywhere along the slot. Mouth 9.9 vs head 9.19
        # max (B18.6.3) keeps the seated head face 0.4 BELOW the pocket
        # floor; the 45307 plate sliding on that floor can never touch
        # it. Slot and seat are cut AFTER the pocket (and the lever
        # slot after them) so the pocket-floor face is generated by
        # these cuts, not inherited from the early disc -- the inherited
        # face rendered filled in the app/CLI shaded view (a display
        # tessellation artifact; B-rep, sections and STL were always
        # correct, verified 2026-10-28).
        sketch(sk_mslot),
        *[cmd("sketch.slot.center_to_center",
              p0=[round(sx * P["mount_pitch"] / 2 - P["mount_slot_extend"], 3), 0],
              p1=[round(sx * P["mount_pitch"] / 2 + P["mount_slot_extend"], 3), 0],
              width=P["mount_d"]) for sx in (1, -1)],
        finish(),
        extrude(operation="cut", through_all=True, direction="positive",
                name=f_mslot),
        # Counterbore per mount (MEASURED 2026-10-31: casting holes
        # are #6-40, screws #6-40 UNF x 1/4 in with FLAT 5/16 in heads
        # - no taper, so no countersink): the mouth stadium extruded
        # straight down mount_cbore_depth from the pocket floor.
        # Depth 2.6 (was 3.8 at the old 5 mm floor, which punched
        # through the 1/8 in floor - Aaron 2026-11-01): seats flat /
        # pan / cheese heads (<= 2.6 tall) below the floor, leaves a
        # 0.58 mm web under the head, and a 1/4 in screw still
        # protrudes ~3.5-5.8 mm past the back (>= the 1/8 in minimum
        # engagement Aaron set, either length convention).
        *sum([[sketch(sk_m, offset="base_t"),
               cmd("sketch.slot.center_to_center",
                   p0=[round(sx * P["mount_pitch"] / 2 - P["mount_slot_extend"], 3), 0],
                   p1=[round(sx * P["mount_pitch"] / 2 + P["mount_slot_extend"], 3), 0],
                   width=P["mount_cbore_d"]),
               finish(),
               extrude(distance="mount_cbore_depth", operation="cut",
                       direction="negative", name=f_s)]
              for sx, sk_m, f_s in
              ((1, sk_seat_r, f_seat_r),
               (-1, sk_seat_l, f_seat_l))], []),
        # Lever slot (Aaron fit check 2026-10-31): SQUARED ends at the
        # full 2.75 in casting opening, flaring toward the front so
        # the leaning rod clears the end walls - the slot length grows
        # SLOT_FLARE per mm of stack height (end walls ~53 deg from
        # the face), continuously from the base back to the cover
        # front (same rate in the cover, see cover_script).
        sketch(sk_slot),
        cmd("sketch.rectangle.two_point",
            p0=[-P["slot_w"] / 2, -P["slot_len"] / 2],
            p1=[P["slot_w"] / 2, P["slot_len"] / 2]),
        finish(),
        sketch(sk_slot2, offset="base_t"),
        cmd("sketch.rectangle.two_point",
            p0=[-P["slot_w"] / 2, -(P["slot_len"] + SLOT_FLARE * P["base_t"]) / 2],
            p1=[P["slot_w"] / 2, (P["slot_len"] + SLOT_FLARE * P["base_t"]) / 2]),
        finish(),
        cmd("solid.loft", sections=[{"sketch": sk_slot}, {"sketch": sk_slot2}],
            operation="cut", name=f_slot),
        cmd("solid.fillet", edges=[[round(BASE_R * 0.7071, 3), round(BASE_R * 0.7071, 3), P["base_t"] + P["pocket_depth"]],
                                   [round(-BASE_R * 0.7071, 3), round(BASE_R * 0.7071, 3), P["base_t"] + P["pocket_depth"]]],
            radius="rim_fillet"),
        rename("Fillet1", f_fillet),
        cmd("solid.chamfer", edges=[[round(BASE_R * 0.7071, 3), round(-BASE_R * 0.7071, 3), 0.0],
                                    [round(-BASE_R * 0.7071, 3), round(-BASE_R * 0.7071, 3), 0.0]],
            distance="base_chamfer"),
        rename("Chamfer1", f_chamfer),
        group([sk_disc, f_disc,
               sk_cut, f_cut, sk_hex, f_hex,
               sk_pocket, f_pocket, sk_cone, f_cone,
               sk_mslot, f_mslot,
               sk_seat_r, f_seat_r,
               sk_seat_l, f_seat_l,
               sk_slot, sk_slot2, f_slot,
               f_fillet, f_chamfer], NAME_BASE),
    ]
    return write_script("base.json", cmds)


# ------------------------------------------------------------ 45307 PLATE (rotor)
def rotor_script():
    # Knob fastening decision (Aaron delegated 2026-10-27): the final
    # part does NOT tap the 3 mm printed plate and does NOT use a
    # heat-set insert in it — 3 mm is too thin for a durable M5 insert
    # (pull-out / warp on install, and the insert OD eats the 5.7 mm
    # wall to the aperture). Final hardware: an M5 flathead steel screw
    # captured in the plate (90 deg countersink from below, head flush
    # with the plate's underside so it clears the pocket floor), shaft
    # up through the cover's arc slot, and a printed knob grip with a
    # captive M5 nut (hex pocket) on top that clamps the cover. No
    # plastic threads carry the clamp load; the plate stays a cheap
    # replaceable wear part. The CAD below still emits a plain D5 hole
    # at the rest position: for the unpowered fit-check prototype, tap
    # it M5 and thread the printed knob stud in directly; the countersink
    # + captive-screw change lands with the post-Wednesday rebuild,
    # when the plate thickness is final. See model/README.md.
    sk_disc = "Sketch - 45307 plate disc outline (dimensioned D84)"
    f_disc = "45307 plate disc blank (extrude)"
    f_fillet = "Fillet - 45307 rim edge break (before aperture cut)"
    sk_cut = "Sketch - Cam aperture envelope (fan-swept by the feed bar)"
    f_cut = "Cut - Cam aperture (through)"
    sk_cs0 = "Sketch - Countersink mouth on back face (D8.2, #8 flat head)"
    sk_cs1 = "Sketch - Countersink cone top (cone at seat depth)"
    f_csink = "Cut - Countersink for #8-32 flat head, back face, head recessed (loft)"
    sk_tap = "Sketch - #8-32 tap-drill hole (tap after printing)"
    f_tap = "Cut - #8-32 tap-drill hole D3.45 (through)"
    f_chamfer = "Chamfer - 45307 underside handling break"
    cmds = [
        param("rotor_t", P["rotor_t"], "mm", "45307 plate thickness"),
        param("screw_tap_drill", P["screw_tap_drill"], "mm", "#8-32 tap drill (#29, 0.136 in) - tap after printing"),
        param("csink_d", P["csink_d"], "mm", "Countersink mouth diameter on back face"),
        param("csink_depth", CSINK_DEPTH, "mm", "Countersink depth (head 2.31 + 0.25 no-rub recess)"),
        param("rotor_fillet", P["rotor_fillet"], "mm", "45307 rim edge-break radius"),
        param("rotor_chamfer", P["rotor_chamfer"], "mm", "45307 underside edge chamfer distance"),
        # Plain disc first: the rim fillet needs a simple face to blend.
        sketch(sk_disc),
        circle((0, 0), 2 * ROTOR_R),
        dim_circle("rotor_d", 2 * ROTOR_R),
        finish(),
        extrude(distance="rotor_t", operation="new", name=f_disc),
        cmd("solid.fillet", edges=[[round(ROTOR_R * 0.7071, 3),
                                    round(ROTOR_R * 0.7071, 3), P["rotor_t"]]],
            radius="rotor_fillet"),
        rename("Fillet1", f_fillet),
        cmd("solid.chamfer", edges=[[round(ROTOR_R * 0.7071, 3),
                                     round(-ROTOR_R * 0.7071, 3), 0.0]],
            distance="rotor_chamfer"),
        rename("Chamfer1", f_chamfer),
        # Cam aperture (v2/v3): the lever-centre FAN swept by the lever bar
        # — a wide bowtie opening, not the v1 narrow crescent. At the
        # locked plate angle for magnitude m the lever travels the full
        # segment between the two cam branches and is stopped beyond
        # both ends (stop law verified in optimize.py). Emitted as four
        # fit-point splines over the 120-point radial boundary, closing
        # the loop; the knob screw hole sits at the plate-frame lock
        # position, clear of the opening.
        sketch(sk_cut),
        *[cmd("sketch.spline.fit_point",
              points=[r2(BOUNDARY[(i * (len(BOUNDARY) // 8) + j) % len(BOUNDARY)])
                      for j in range(len(BOUNDARY) // 8 + 1)]) for i in range(8)],
        finish(),
        extrude(operation="cut", through_all=True, direction="positive",
                name=f_cut),
        # #8-32 flat head seat, BACK face (Aaron 2026-10-28): an
        # 82 deg cone (loft between two dimensioned circles) whose
        # depth is head height 2.31 + 0.25 recess, so the seated
        # screw's head face sits 0.25 ABOVE the plate's back sliding
        # surface and cannot rub the pocket floor. The remaining
        # straight wall is thin (rotor_t - depth, under one thread
        # pitch): the head seat locates the screw and the knob nut
        # does the clamping; the tap is anti-rotation. See README.
        sketch(sk_cs0),
        circle(LOCK0, P["csink_d"]),
        finish(),
        sketch(sk_cs1, offset=CSINK_DEPTH),
        circle(LOCK0, CSINK_TOP_D),
        finish(),
        cmd("solid.loft", sections=[{"sketch": sk_cs0}, {"sketch": sk_cs1}],
            operation="cut", name=f_csink),
        sketch(sk_tap),
        circle(LOCK0, P["screw_tap_drill"]),
        finish(),
        extrude(operation="cut", through_all=True, direction="positive",
                name=f_tap),
        group([sk_disc, f_disc, f_fillet, f_chamfer,
               sk_cut, f_cut, sk_cs0, sk_cs1, f_csink, sk_tap, f_tap],
              NAME_PLATE),
    ]
    return write_script("rotor.json", cmds)


# ------------------------------------------------------------ 45306 COVER
def cover_script():
    sk_disc = "Sketch - 45306 cover disc outline (dimensioned D88)"
    f_disc = "45306 cover disc blank (extrude)"
    sk_ears = "Sketch - Cover clamp ears, top + bottom tabs"
    f_ears = "Cover clamp ears - tabs for 4x base screws (join)"
    sk_cut = "Sketch - Lever slot + knob arc slot + 4x ear holes"
    sk_cslot = "Sketch - 45306 lever slot at cover back (squared ends)"
    sk_cslot2 = "Sketch - 45306 lever slot at cover front (squared, flared)"
    f_cslot = "Cut - 45306 lever slot (squared ends, front flare, loft)"
    f_cut = "Cut - Lever slot, arc slot and ear holes (through)"
    sk_ticks = "Sketch - Stitch scale tick marks (13x, on knob arc)"
    f_ticks = "Cut - Scale tick marks (through)"
    sk_nums = "Sketch - Scale numerals 6..0..6 + F/R labels (text)"
    f_nums = "Deboss - Scale numerals and F/R labels"
    f_fillet = "Fillet - 45306 rim top edge break"
    f_chamfer = "Chamfer - 45306 underside handling break"
    cmds = [
        param("cover_t", P["cover_t"], "mm", "45306 cover thickness"),
        param("slot_len", P["slot_len"], "mm", "Lever slot length, MEASURED 2.5 in"),
        param("slot_w", P["slot_w"], "mm", "Lever slot width (photo est. - caliper Wed)"),
        param("arc_slot_w", P["arc_slot_w"], "mm", "Knob arc slot width (knob screw clearance)"),
        param("cover_ear_hole", P["cover_ear_hole"], "mm", "Cover ear screw clearance hole (M3)"),
        param("rim_fillet", P["rim_fillet"], "mm", "45306 rim top edge-break radius"),
        param("cover_chamfer", P["cover_chamfer"], "mm", "45306 underside edge chamfer distance"),
        # Disc + clamp wings in ONE sketch and ONE extrusion
        # (tangent-arc ears, Aaron 2026-10-28 - see ear_profiles()).
        sketch(sk_disc),
        circle((0, 0), 2 * COVER_R),
        dim_circle("cover_d", 2 * COVER_R),
        *ear_profiles(),
        finish(),
        extrude(distance="cover_t", operation="new", name=f_disc),
        sketch(sk_cut),
        # Arc slot centred on the plate centre, upper-right quadrant
        # (CudaStitch layout): knob world angle runs m=0 (clockwise
        # end, shortest) to m=6 (top, longest); clockwise/downward
        # knob travel = shorter stitch. Sweep = 60 deg at R_LOCK.
        cmd("sketch.slot.arc_center", center=[0, 0], start=r2(slot_start()),
            sweep=lock_angle(P["max_stitch"]) - lock_angle(0.0),
            width=P["arc_slot_w"]),
        circle((P["ear_screw_dx"], EAR_C), P["cover_ear_hole"]),
        circle((-P["ear_screw_dx"], EAR_C), P["cover_ear_hole"]),
        circle((P["ear_screw_dx"], -EAR_C), P["cover_ear_hole"]),
        circle((-P["ear_screw_dx"], -EAR_C), P["cover_ear_hole"]),
        finish(),
        extrude(operation="cut", through_all=True, direction="positive",
                name=f_cut),
        # Lever slot: squared ends, flaring toward the front at the
        # same SLOT_FLARE rate as the base, so the flare is continuous
        # from the base back to the cover front (Aaron 2026-10-31).
        sketch(sk_cslot),
        cmd("sketch.rectangle.two_point",
            p0=[-P["slot_w"] / 2,
                -(P["slot_len"] + SLOT_FLARE * (P["base_t"] + P["pocket_depth"])) / 2],
            p1=[P["slot_w"] / 2,
                (P["slot_len"] + SLOT_FLARE * (P["base_t"] + P["pocket_depth"])) / 2]),
        finish(),
        sketch(sk_cslot2, offset="cover_t"),
        cmd("sketch.rectangle.two_point",
            p0=[-P["slot_w"] / 2,
                -(P["slot_len"] + SLOT_FLARE * (P["base_t"] + P["pocket_depth"] + P["cover_t"])) / 2],
            p1=[P["slot_w"] / 2,
                (P["slot_len"] + SLOT_FLARE * (P["base_t"] + P["pocket_depth"] + P["cover_t"])) / 2]),
        finish(),
        cmd("solid.loft", sections=[{"sketch": sk_cslot}, {"sketch": sk_cslot2}],
            operation="cut", name=f_cslot),
        sketch(sk_ticks),
    ]
    # scale ticks: radial slots INSIDE the knob arc at R_LOCK+scale_tick_r
    tick_r = R_LOCK + P["scale_tick_r"]
    for s in SCALE_S:
        ang = math.radians(lock_angle(s))
        ux, uy = math.cos(ang), math.sin(ang)
        cx, cy = tick_r * ux, tick_r * uy
        hl = P["scale_tick_len"] / 2
        cmds.append(cmd("sketch.slot.center_to_center",
                        p0=[round(cx - hl * ux, 3), round(cy - hl * uy, 3)],
                        p1=[round(cx + hl * ux, 3), round(cy + hl * uy, 3)],
                        width=P["scale_tick_w"]))
    cmds += [
        finish(),
        extrude(operation="cut", through_all=True, direction="positive",
                name=f_ticks),
        sketch(sk_nums, offset="cover_t"),
    ]
    # Scale numerals: stitch MAGNITUDE 0..6 mm inside the knob arc
    # (NOT the Singer's stitches-per-inch, and not a signed F/R scale:
    # the knob sets magnitude only; the lever chooses direction), with
    # F/R at the lever-slot ends (F up = forward, confirmed). Items are
    # shared with the two-colour inlay design (scale_glyph_items()).
    for text, at, h, font, bold, angle in scale_glyph_items():
        cmds.append(cmd("sketch.text", text=text, at=at, height=h,
                        font=font, bold=bold, angle=angle))
    # F/R zero dividing line (Aaron 2026-10-29, after the Sailrite-style
    # scale in his photo): a wide horizontal bar at y=0 left of the lever
    # slot, between F (up/forward) and R (down/reverse). Same deboss as
    # the glyphs; the inlay design carries the matching bar.
    cmds.append(cmd("sketch.rectangle.two_point",
                    p0=[-7.0 - P["divider_w"], -P["divider_h"] / 2],
                    p1=[-7.0, P["divider_h"] / 2]))
    cmds += [
        finish(),
        # Emboss face point sits on the top face, clear of the arc slot.
        cmd("solid.emboss", sketch=sk_nums, depth=P["letter_depth"], mode="deboss",
            face=[-38, 0, P["cover_t"]]),
        rename("Emboss1", f_nums),
        # Rim edge breaks. These failed outright in solidcraft-cli
        # 0.40.0-rc.1 (2026-11-03 build: tangent chain through the wing
        # shoulder arcs, refused on/off/reduce/g2 - reproduced on a
        # bare disc+wings blank) and were briefly removed on
        # 2026-11-21. In 0.46.0 the R1.0 fillet builds again; the
        # underside chamfer is 0.6 (was 0.8 - at 0.8 its blend meets
        # the fillet at the shoulders and SMLib cannot intersect the
        # two blend surfaces). Base likewise: fillet 0.8 / chamfer 0.6
        # (base_rim_fillet / base_chamfer in optimize.py).
        cmd("solid.fillet", edges=[[round(COVER_R * 0.7071, 3), round(COVER_R * 0.7071, 3), P["cover_t"]],
                                   [round(-COVER_R * 0.7071, 3), round(COVER_R * 0.7071, 3), P["cover_t"]]],
            radius="rim_fillet"),
        rename("Fillet1", f_fillet),
        cmd("solid.chamfer", edges=[[round(COVER_R * 0.7071, 3), round(-COVER_R * 0.7071, 3), 0.0],
                                    [round(-COVER_R * 0.7071, 3), round(-COVER_R * 0.7071, 3), 0.0]],
            distance="cover_chamfer"),
                rename("Chamfer1", f_chamfer),

        group([sk_disc, f_disc,
               sk_cut, f_cut, sk_cslot, sk_cslot2, f_cslot, sk_ticks, f_ticks,
               sk_nums, f_nums, f_fillet, f_chamfer], NAME_COVER),
    ]
    return write_script("cover.json", cmds)


# ------------------------------------------------------------ KNOB
def knob_script():
    # Grip with a tapped bore, built at the origin; the assembly
    # places it over the #8-32 flat head screw that stands in the
    # 45307 plate (head recessed in the back-face countersink, shaft
    # up through the 45306 arc slot). The knob taps onto that screw
    # (D3.45 tap drill — tap after printing; ~7 threads in the 6 mm
    # grip, the real engagement in the system) and tightening clamps
    # the cover by friction, as on the Singer. The loft (two
    # dimensioned circles, D16 base tapering to D12 top) is the grip.
    sk_a = "Sketch - Knob grip base circle (dimensioned D16)"
    sk_b = "Sketch - Knob grip top circle (dimensioned D12)"
    f_loft = "Knob grip - tapered loft D16 to D12"
    sk_stud = "Sketch - Knob bore (dimensioned D3.45, #8-32 tap drill)"
    f_stud = "Cut - Knob bore D3.45 for #8-32 tap (tap after printing)"
    f_fillet = "Fillet - Knob grip top edge break"
    f_chamfer = "Chamfer - Knob grip base lead-in break"
    cmds = [
        param("knob_h", P["knob_h"], "mm", "Knob grip height (loft distance)"),
        param("screw_tap_drill", P["screw_tap_drill"], "mm", "#8-32 tap drill (#29) - knob taps onto the rotor screw"),
        param("knob_fillet", 1.0, "mm", "Knob grip top edge-break radius"),
        param("knob_chamfer", P["knob_chamfer"], "mm", "Knob grip base chamfer distance"),
        sketch(sk_a),
        circle((0, 0), P["knob_d"]),
        dim_circle("knob_d", P["knob_d"]),
        finish(),
        sketch(sk_b, offset="knob_h"),
        circle((0, 0), P["knob_top_d"]),
        dim_circle("knob_top_d", P["knob_top_d"]),
        finish(),
        cmd("solid.loft", sections=[{"sketch": sk_a},
                                    {"sketch": sk_b}],
            operation="new", name=f_loft),
        sketch(sk_stud),
        circle((0, 0), P["screw_tap_drill"]),
        finish(),
        extrude(operation="cut", through_all=True, direction="positive", name=f_stud),
        cmd("solid.fillet", edges=[[P["knob_top_d"] / 2, 0, P["knob_h"]]],
            radius="knob_fillet"),
        rename("Fillet1", f_fillet),
        cmd("solid.chamfer", edges=[[P["knob_d"] / 2, 0, 0.0]],
            distance="knob_chamfer"),
        rename("Chamfer1", f_chamfer),
        group([sk_a, sk_b, f_loft, sk_stud,
               f_stud, f_fillet, f_chamfer], NAME_KNOB),
    ]
    return write_script("knob.json", cmds)




# ------------------------------------------------------------ SCREW (hardware)
def screw_script():
    # #8-32 x 3/8 flat head machine screw, ASME B18.6.3 (dimensions from
    # Aaron's spec sheet, 2026-10-28): head D7.92 x 2.31 tall on an
    # 82 deg cone, shank D4.17. Hardware — shown in the assembly so the
    # countersink seat and the 0.25 no-rub recess can be SEEN; not a
    # printed part, and no thread is modelled (Aaron taps the printed
    # tap-drill holes). Built with its head face at z=0, pointing +Z;
    # the assembly stands it in the 45307 plate's back countersink.
    sk_ha = "Sketch - Screw head face circle (dimensioned D7.92)"
    sk_hb = "Sketch - Screw head cone top / shank circle (dimensioned D4.17)"
    f_head = "Screw flat head - 82 deg cone loft (hardware)"
    sk_sh = "Sketch - Screw shank circle (dimensioned D4.17)"
    f_shank = "Screw shank - #8-32 x 3/8 (extrude, threads not modelled)"
    f_cham = "Chamfer - Screw tip lead-in"
    cmds = [
        param("screw_head_h", P["screw_head_h"], "mm", "Flat head height (0.091 in)"),
        param("screw_len", 9.5, "mm", "Screw length under the head face (3/8 in)"),
        param("screw_tip_chamfer", 0.5, "mm", "Screw tip chamfer distance"),
        sketch(sk_ha),
        circle((0, 0), P["screw_head_d"]),
        dim_circle("screw_head_d", P["screw_head_d"]),
        finish(),
        sketch(sk_hb, offset="screw_head_h"),
        circle((0, 0), P["screw_major_d"]),
        dim_circle("screw_major_d", P["screw_major_d"]),
        finish(),
        cmd("solid.loft", sections=[{"sketch": sk_ha}, {"sketch": sk_hb}],
            operation="new", name=f_head),
        sketch(sk_sh, offset="screw_head_h"),
        circle((0, 0), P["screw_major_d"]),
        finish(),
        extrude(distance="screw_len - screw_head_h", operation="join", name=f_shank),
        cmd("solid.chamfer", edges=[[P["screw_major_d"] / 2, 0, 9.5]],
            distance="screw_tip_chamfer"),
        rename("Chamfer1", f_cham),
        group([sk_ha, sk_hb, f_head, sk_sh, f_shank, f_cham],
              "Screw - #8-32 x 3/8 flat head (hardware - not printed)"),
    ]
    return write_script("screw.json", cmds)


# ------------------------------------------------------------ LEVER ARM (show/test)
def leverarm_script():
    # The machine's feed lever (MEASURED 2026-10-31, Aaron): a fully
    # threaded rod (O5.715 major) screwed into the feed-regulator
    # ROCKER behind the casting; the rocker pivots on a horizontal bore
    # PIVOT_Y above the slot centre and PIVOT_DEPTH behind the casting
    # face, and the rod attaches ~0.61 in BELOW that pivot, so the rod
    # sweeps a shallow arc and leans ~30 deg at the travel extremes
    # (see optimize.py rocker geometry). The knurled knob threads onto
    # the rod in front: 1/2 in barrel for 11/16 in, 1/16 in taper down
    # to a 1/4 in neck, threaded for 1/4 in of length (the 1/2 in
    # portion is bored 5/16 over the rod - internal, not modelled).
    # Built in assembly coordinates (casting face / base back at z=0,
    # cover face at z=base_t+rotor_t+cover_t=11): rod from its rocker
    # thread joint (z=-ATTACH_DEPTH) to its tip; knob placed at its
    # neutral thread position. NOT a printed part - it exists so the
    # aperture can be driven against a moving lever.
    sk_bar = "Sketch - Feed rod cross-section (dimensioned, threaded rod major)"
    f_bar = "Feed lever rod - threaded rod from rocker through the plate (extrude)"
    sk_neck = "Sketch - Lever knob neck circle (dimensioned 1/4 in)"
    sk_ta = "Sketch - Lever knob taper base circle (1/4 in)"
    sk_tb = "Sketch - Lever knob barrel circle (dimensioned 1/2 in)"
    sk_tc = "Sketch - Lever knob barrel circle, fresh at taper top (1/2 in)"
    f_neck = "Lever knob neck - threaded section on the real part (extrude, join)"
    f_taper = "Lever knob taper - 1/16 in from neck to barrel (tapered extrude, join)"
    f_barrel = "Lever knob barrel - 1/2 in knurled grip on the real part (loft, join)"
    ROD_TIP = 34.0          # rod tip, assembly z (threaded out for our stack - see below)
    KNOB_Z0 = 25.5          # knob neck rear, assembly z. NOT arbitrary:
                            # at full reverse the knob arcs back toward
                            # the casting (pivot 44 mm behind the face)
                            # and its rear would plow through the cover
                            # and rotor if threaded home (acceptance
                            # caught 62 mm3 of knob/rotor overlap,
                            # 2026-10-31). At 25.5 the rear stays ~1 mm
                            # in front of the cover face at full reverse.
                            # Aaron: this means threading the rod OUT of
                            # the rocker by ~8-10 mm vs stock - check
                            # remaining engagement (>= ~8 mm wanted).
    NECK_LEN, TAPER_LEN, BARREL_LEN = 6.35, 1.59, 17.46   # 1/4, 1/16, 11/16 in
    cmds = [
        param("rocker_attach_depth", ATTACH_DEPTH, "mm", "Rod thread joint depth behind casting face (rocker; est, refine if measured)"),
        sketch(sk_bar, offset=-ATTACH_DEPTH),
        circle((0, 0), P["lever_d"]),
        dim_circle("lever_rod_d", P["lever_d"]),
        finish(),
        extrude(distance=ATTACH_DEPTH + ROD_TIP, operation="new", name=f_bar),
        sketch(sk_neck, offset=KNOB_Z0),
        circle((0, 0), 6.35),
        dim_circle("lever_knob_neck_d", 6.35),
        finish(),
        extrude(distance=NECK_LEN, operation="join", name=f_neck),
        # Taper as a tapered EXTRUSION, not a loft: loft joins after
        # the neck extrusion kept failing this kernel's union (and a
        # 4-section loft ballooned). Taper angle atan((12.7-6.35)/2 /
        # 1.59) = 63.43 deg grows the neck circle to the barrel
        # diameter over the 1/16 in taper length.
        sketch(sk_ta, offset=KNOB_Z0 + NECK_LEN),
        circle((0, 0), 6.35),
        finish(),
        # Taper overshoots the barrel diameter by 0.05 mm on purpose:
        # topping out at exactly the barrel's O12.7 makes the two
        # cylindrical faces coincident and the kernel's union panics
        # on tolerance (measured 2026-10-31). The 0.05 lip is invisible.
        extrude(distance=TAPER_LEN, operation="join",
                taper=round(math.degrees(math.atan(
                    (12.75 - 6.35) / 2 / TAPER_LEN)), 3), name=f_taper),
        sketch(sk_tb, offset=KNOB_Z0 + NECK_LEN + TAPER_LEN),
        circle((0, 0), 12.7),
        dim_circle("lever_knob_barrel_d", 12.7),
        finish(),
        sketch(sk_tc, offset=KNOB_Z0 + NECK_LEN + TAPER_LEN),
        circle((0, 0), 12.7),
        finish(),
        extrude(distance=BARREL_LEN, operation="join", name=f_barrel),
        group([sk_bar, f_bar, sk_neck, f_neck, sk_ta, sk_tb, f_taper,
               sk_tc, f_barrel],
              "Feed Lever Arm (show/test - not a printed part)"),
    ]
    return write_script("leverarm.json", cmds)


# ------------------------------------------------------------ NUMERALS (filament 2)
def numbers_script():
    # Two-colour companion to the 45306 cover (Aaron 2026-10-28, Bambu
    # AMS): the same glyphs as the cover's deboss, extruded as inlay
    # plugs (letter_depth + letter_proud tall, sitting in the deboss,
    # tops letter_proud above the cover face). Print cover.* in filament 1 and this in
    # filament 2 from the same origin; in Bambu Studio load the cover,
    # add this as a part of the same object (coordinates already align),
    # and assign the second filament to it. Glyph items come from
    # scale_glyph_items(), shared with the cover, so they cannot drift.
    sk = "Sketch - Scale numerals + F/R glyphs (shared with 45306 deboss)"
    f = "Cover numerals inlay - glyphs flush in the deboss (print filament 2)"
    cmds = [
        param("letter_depth", P["letter_depth"], "mm", "Glyph seat depth in the 45306 cover (3 layers at 0.2)"),
        param("letter_proud", P["letter_proud"], "mm", "Glyph height proud of the cover face (2 layers at 0.2)"),
        sketch(sk, offset=P["cover_t"] - P["letter_depth"]),
    ]
    for text, at, h, font, bold, angle in scale_glyph_items():
        cmds.append(cmd("sketch.text", text=text, at=at, height=h,
                        font=font, bold=bold, angle=angle))
    cmds.append(cmd("sketch.rectangle.two_point",
                    p0=[-7.0 - P["divider_w"], -P["divider_h"] / 2],
                    p1=[-7.0, P["divider_h"] / 2]))
    cmds += [
        finish(),
        extrude(distance="letter_depth + letter_proud", operation="new", name=f),
        # Name the glyph bodies for what they are (Aaron 2026-10-30:
        # "numbers (2)" in the browser/slicer says nothing). Body order
        # after the extrude is profile order: 0..6, F, R, divider -
        # verified against bounding-box centres. These names carry
        # into the assembly and the 3MF/STEP part lists.
        *[cmd("body.rename", body=f"Body{i + 1}", name=label)
          for i, label in enumerate(GLYPH_BODY_NAMES)],
        group([sk, f], "Cover Numerals - two-colour inlay (45306 companion)"),
    ]
    return write_script("numbers.json", cmds)


# ------------------------------------------------------------ ASSEMBLY
def assembly_script():
    # 45308 is the Singer's assembly of 45306 + 45307. This assembly adds
    # the TuffSew base (recess substitute) below and the thumb knob above,
    # so it is the TuffSew regulating-plate assembly — named for the
    # Singer assembly it extends. Components stay separate bodies so
    # each part prints on its own; joints are as-built: cover rigid to
    # base (the 4x M3 clamp), knob rigid to the 45307 plate (the screw),
    # and the plate revolute about the plate centre line inside the
    # base pocket (captured, not pinned), limited to +/-TRAVEL.
    z_rotor = P["base_t"]
    z_cover = P["base_t"] + P["pocket_depth"]
    z_knob = z_cover + P["cover_t"]
    c_base = "Comp - TuffSew Base (recess substitute)"
    c_plate = "Comp - 45307 Shaped Regulating Plate"
    c_cover = "Comp - 45306 Fixed Indicator Cover"
    c_knob = "Comp - Locking Thumb Knob"
    c_lever = "Comp - Feed Lever Arm (show/test)"
    c_screw = "Comp - #8-32 flat head screw (hardware)"
    c_nums = "Comp - Cover numerals (filament 2)"
    cmds = [
        cmd("component.create", name=c_base, grounded=True, activate=True),
        cmd("component.insert_design", path="base.solidcraft", name=NAME_BASE,
            parent=c_base),
        cmd("component.create", name=c_plate, grounded=False, activate=True),
        cmd("component.insert_design", path="rotor.solidcraft", name=NAME_PLATE,
            parent=c_plate, translate=[0, 0, z_rotor]),
        cmd("component.create", name=c_cover, grounded=False, activate=True),
        cmd("component.insert_design", path="cover.solidcraft", name=NAME_COVER,
            parent=c_cover, translate=[0, 0, z_cover]),
        cmd("component.create", name=c_knob, grounded=False, activate=True),
        cmd("component.insert_design", path="knob.solidcraft", name=NAME_KNOB,
            parent=c_knob,
            translate=[round(LOCK0[0], 3), round(LOCK0[1], 3), z_knob]),
        cmd("joint.as_built", type="rigid", a=NAME_BASE, b=NAME_COVER,
            name="Joint - Cover clamped to base (4x #4-40 into wing nuts, rigid)"),
        cmd("component.create", name=c_nums, grounded=False, activate=True),
        cmd("component.insert_design", path="numbers.solidcraft",
            name="Cover Numerals - two-colour inlay",
            parent=c_nums, translate=[0, 0, z_cover]),
        cmd("joint.as_built", type="rigid", a=NAME_COVER,
            b="Cover Numerals - two-colour inlay",
            name="Joint - Numerals inlaid in 45306 cover (rigid)"),
        cmd("component.create", name=c_screw, grounded=False, activate=True),
        cmd("component.insert_design", path="screw.solidcraft",
            name="Screw - #8-32 x 3/8 flat head (hardware)",
            parent=c_screw,
            translate=[round(LOCK0[0], 3), round(LOCK0[1], 3),
                       P["base_t"] + P["screw_recess"]]),
        cmd("joint.as_built", type="rigid", a=NAME_PLATE,
            b="Screw - #8-32 x 3/8 flat head (hardware)",
            name="Joint - #8-32 screw seated in 45307 plate (rigid)"),
        cmd("component.create", name=c_lever, grounded=False, activate=True),
        cmd("component.insert_design", path="leverarm.solidcraft",
            name="Feed Lever Arm (show/test - not printed)",
            parent=c_lever),
        cmd("joint.as_built", type="rigid", a=NAME_PLATE, b=NAME_KNOB,
            name="Joint - Knob screwed to 45307 plate (rigid)"),
        # Feed lever swing: revolute about the ROCKER pivot (measured
        # 2026-10-31): PIVOT_Y above the slot centre, PIVOT_DEPTH
        # behind the casting face, axis across the slot (+X). Forward
        # (lever up, +Y) is a NEGATIVE right-hand angle about +X.
        cmd("joint.as_built", type="revolute", a=NAME_BASE,
            b="Feed Lever Arm (show/test - not printed)",
            at={"occurrence": NAME_BASE,
                "point": [0, PIVOT_Y, -PIVOT_DEPTH], "z": [1, 0, 0]},
            limits=[[-35, 35]],
            name="Joint - Feed lever swing (pivot behind base)"),
        cmd("joint.as_built", type="revolute", a=NAME_BASE, b=NAME_PLATE,
            at={"occurrence": NAME_BASE, "point": [0, 0, 2.5],
                "z": [0, 0, 1]},
            limits=[[-TRAVEL, TRAVEL]],
            name="Joint - 45307 plate rotation in base pocket (magnitude 0-6)"),
        # Contact set: with sets enabled, driving the lever (or the
        # plate) stops where the bar would pass through the 45307
        # aperture walls — the modelled stop Aaron asked for. The
        # plate/base capture contact is deliberately NOT in a set:
        # the plate rests in its pocket by design.
        # Material appearances for rendering (Aaron 2026-10-28;
        # cosmetic in CAD — the prints care only about the bodies).
        # Brass base + cover, stainless plate / screw / lever grip,
        # copper lever rod, anodized-black thumb knob, red numerals
        # (filament 2). The base is opaque again: visibility of the
        # plate is through the cover slots, as on the machine; hide
        # the base component for the unobstructed pocket view.
        cmd("appearance.assign", bodies=["base"],
            appearance="Brass - Polished"),
        cmd("appearance.assign", bodies=["cover"],
            appearance="Brass - Polished"),
        cmd("appearance.assign", bodies=["rotor"],
            appearance="Stainless Steel - Brushed"),
        cmd("appearance.assign", bodies=["screw"],
            appearance="Stainless Steel - Brushed"),
        cmd("appearance.assign", bodies=["knob"],
            appearance="Aluminum - Anodized Black"),
        cmd("appearance.assign", bodies=["leverarm"],
            appearance="Copper"),
        # Each glyph extrudes as its own body (numbers, numbers (2),
        # ...): colour them all filament-2 red.
        cmd("appearance.assign",
            bodies=GLYPH_BODY_NAMES,
            appearance="ABS - Red"),
        # Lever grip (collar + barrel + top) stainless over the copper
        # rod: face picks at rest position (grip z 23.5..36).
        cmd("appearance.assign",
            faces=[[2.25, 2.25, 28.5], [4.49, 4.49, 41.4], [4.5, 0, 50.9]],
            appearance="Stainless Steel - Brushed"),
        cmd("contact.create",
            occurrences=[NAME_PLATE, "Feed Lever Arm (show/test - not printed)"],
            name="Contact - Lever stops on 45307 aperture walls"),
        cmd("contact.disable_all"),
        # NOTE: sets ship DISABLED. Enabling makes every drive pay a
        # contact sweep against the aperture spline face, which blows
        # the sweep collision budget on scripted (large-step) drives.
        # In the app: Assemblies -> contact sets -> enable this set,
        # then drag in small increments and the lever stops on the
        # walls. Headless stop proof: joint.sweep (see acceptance.py).
    ]
    return write_script("assembly.json", cmds)


if __name__ == "__main__":
    print(f"geometry: captured plate (no pivot) r_lock={R_LOCK} phi0={PHI0} "
          f"travel=+/-{TRAVEL} dir={DIRECTION} rotor_r={ROTOR_R} cover_r={COVER_R}")
    print(f"lock rest={r2(LOCK0)} knob arc {PHI0 - TRAVEL}..{PHI0 + TRAVEL} deg "
          f"ears at y=+/-{EAR_C} "
          f"(footprint {2 * COVER_R:.0f} x {2 * (EAR_C + P['ear_h'] / 2):.0f})")
    base_script()
    rotor_script()
    cover_script()
    knob_script()
    screw_script()
    leverarm_script()
    numbers_script()
    assembly_script()
    # drive files for the extreme snapshots; joint values are plate
    # angles relative to the as-built m=3 position: +TRAVEL = longest
    # (m=6), -TRAVEL = zero (m=0). drive_fwd/rev kept as aliases.
    for fname, val in (("drive.json", TRAVEL), ("drive_fwd.json", TRAVEL),
                       ("drive_long.json", TRAVEL),
                       ("drive_rev.json", -TRAVEL), ("drive_short.json", -TRAVEL)):
        with open(os.path.join(OUT, fname), "w") as f:
            json.dump([{"command": "joint.drive",
                        "params": {"joint": "Joint - 45307 plate rotation in base pocket (magnitude 0-6)",
                                   "values": [val]}}], f, indent=2)
        print(f"wrote {fname} (drive {val:+.0f} deg)")
    # Lever drives: rocker angles putting the rod at +/- the 6 mm
    # travel at the plate (rocker solve in optimize.py; forward is
    # negative about +X, and slightly larger than reverse - the pivot
    # sits above the rod attach, so the arc is not symmetric).
    for fname, val in (("lever_fwd.json", lever_phi_for_y(feed(P["max_stitch"]))),
                       ("lever_rev.json", lever_phi_for_y(-feed(P["max_stitch"]))),
                       ("lever_zero.json", 0.0)):
        with open(os.path.join(OUT, fname), "w") as f:
            json.dump([{"command": "joint.drive",
                        "params": {"joint": "Joint - Feed lever swing (pivot behind base)",
                                   "values": [round(val, 3)]}}], f, indent=2)
        print(f"wrote {fname} (lever drive {val:+.2f} deg)")
