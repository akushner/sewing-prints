"""Build a sewing machine base from a machine profile.

The base is a box the machine's bed casting drops into, printed as two U frames that meet at two
staggered seams. A loose tenon and two through bolts join each seam, and a two-piece floor slides
into grooves all round to catch oil. Coordinates: X along the bed from the outside of the needle
end (0) to the outside of the handwheel end (frame_length); Y from the front (0) to the back
(frame_depth); Z from the top of the floor (0), up.

What changes from machine to machine is chosen in the profile (machines/<name>.toml):
  seat     how the bed rests: "rebate" (a ledge round all four walls) or "corner_braces"
  handles  "cast_u_plate" (the TuffSew's cast U handle in a flush pocket) or "none"
  hinges   "sailrite_cartridge" (hinge receivers in removable cartridges) or "none"
and any parameter by name, under [params]. Every default below is the TuffSew's.
"""
from . import sc
from .sc import P

FRAMES = (("Needle", False), ("Handwheel", True))
NUTS = "Counterbored bolts with captive nuts"     # the configuration that turns the optional recesses on


class Build:
    def __init__(self, profile):
        self.prof = profile
        self.d = sc.Design(profile["name"])
        self.over = dict(profile.get("params", {}))
        self.used = set()
        self.inset = None         # the parameter the walls run in under the bed by, if they do

    # -- parameters -----------------------------------------------------------
    def p(self, name, default, comment, unit="mm", favorite=True):
        """A parameter, with the profile's value in place of the default if it gives one."""
        value = self.over.get(name, default)
        if name in self.over:
            self.used.add(name)
        if isinstance(value, list):           # [value, comment] in a profile
            value, comment = value
        return self.d.param(name, value, comment, unit, favorite)

    def derived(self, name, expr, comment="Derived from the dimensions above", unit="mm"):
        return self.p(name, expr, comment, unit, favorite=False)

    def v(self, expr):
        return self.d.ev(expr)

    def finish_params(self):
        extra = self.prof.get("extra_params", {})
        for n, (value, comment) in extra.items():
            self.d.param(n, value, comment)
        unknown = sorted(set(self.over) - self.used - set(extra))
        if unknown:
            raise SystemExit("profile %s: no parameter called %s" % (self.prof["name"], ", ".join(unknown)))

    # -- helpers ----------------------------------------------------------------
    @staticmethod
    def X(u, hw):
        """A position measured in from the outside of this frame's end, as a world X."""
        if not hw:
            return u
        return "frame_length" if sc._fmt(u) == "0" else "frame_length-%s" % P(u)

    def frame_of(self, x, seam):
        """Which U frame a point at world X lies in, split at the given seam."""
        return "Handwheel" if self.v(x) > self.v(seam) else "Needle"


def build(profile):
    from . import seats, handles, hinges
    b = Build(profile)
    seat = seats.STYLES[profile.get("seat", "rebate")]
    handle = handles.STYLES[profile.get("handles", "cast_u_plate")]
    hinge = hinges.STYLES[profile.get("hinges", "sailrite_cartridge")]

    declare(b, seat)
    handle.declare(b)
    hinge.declare(b)
    b.finish_params()

    d = b.d
    for side, hw in FRAMES:
        body = "%s U frame" % side
        d.component(body, grounded=not hw)
        footprint(b, side, hw, body)
        seat.frame(b, side, hw, body)
        notches(b, side, hw, body)
        hinge.frame(b, side, hw, body)
        mortises_and_bolts(b, side, hw, body)
        grooves(b, side, hw, body)
        handle.frame(b, side, hw, body)
        feet(b, side, hw, body)
        extras(b, side, hw, body)
        d.look([body], profile.get("colour", "#c9a227"), "Frame")
        d.print_on(body, [b.X("end_wall/2", hw), "frame_depth/2", "-frame_extension"], "%s_U" % side)
    tenons(b)
    floor(b)
    hinge.parts(b)
    for side, hw in FRAMES:
        rounds(b, side, hw, seat)
    assembly(b, hinge)
    return b


def assembly(b, hinge):
    """Joints that take the base apart the way it goes together, and a study that plays it."""
    d = b.d
    d.raw("component.activate", component="root")
    X, Z = [1, 0, 0], [0, 0, 1]

    def slider(a, part, name, along, hi, at=(0, 0, 0)):
        d.raw("joint.as_built", type="slider", a=a, b=part, name=name,
              at={"occurrence": a, "point": [round(b.v(c), 4) for c in at], "z": along})
        d.raw("joint.limits", joint=name, min=0, max=hi)

    slider("Needle U frame", "Handwheel U frame", "Open handwheel U for assembly", X, 300)
    slider("Needle U frame", "Front loose tenon", "Withdraw front tenon", X, "tenon_engagement")
    slider("Needle U frame", "Rear loose tenon", "Withdraw rear tenon", X, "tenon_engagement")
    slider("Needle U frame", "Needle floor panel", "Slide glued floor out of open frame", X, "frame_length")
    d.raw("joint.as_built", type="rigid", a="Needle floor panel", b="Handwheel floor panel", name="Bonded floor half-lap",
          at={"occurrence": "Needle floor panel", "point": [0, 0, 0], "z": Z})
    for frame, part, name in hinge_parts(hinge):
        slider(frame, part, name, Z, 40)
    open_ = round(b.v("tenon_engagement") + b.v("seam_stagger") * 2 + 60)
    eng = round(b.v("tenon_engagement"), 3)
    d.raw("motion.study", name="Open frame and expose both tenons", steps=100,
          keys=[{"joint": "Open handwheel U for assembly", "points": [[0, 0], [35, open_], [65, open_], [100, 0]]},
                {"joint": "Withdraw front tenon", "points": [[0, 0], [35, 0], [50, eng], [65, 0], [100, 0]]},
                {"joint": "Withdraw rear tenon", "points": [[0, 0], [35, 0], [50, eng], [65, 0], [100, 0]]}])


def hinge_parts(hinge):
    """(frame, part, joint name) for each removable hinge part."""
    if not hasattr(hinge, "parts_list"):
        return []
    return hinge.parts_list()


# =============================================================== parameters
def declare(b, seat):
    p, dv = b.p, b.derived
    # the machine's bed casting
    p("casting_length", 419.1, "Measured metal bed length")
    p("casting_depth", 177.8, "Measured metal bed depth")
    p("opening_clearance", 1.5875, "Total clearance around bed on each axis; half at each wall")
    p("hinge_first_from_casting_left", 63.5, "Bed hinge hole: centre from the bed's needle end")
    p("hinge_axis_pitch", 247.65, "Bed hinge holes: centre spacing")
    # the box
    p("end_wall", 22, "End wall thickness")
    p("rail_wall", 20, "Front and rear rail thickness")
    p("rim_height", 69.85, "Rim above nominal floor top")
    p("frame_extension", 9.5, "Frame below nominal floor top")
    p("seam_stagger", 10, "Half the front-to-rear seam stagger; rear seam toward needle")
    p("outer_corner_radius", 7, "External plan-view corner radius (0 for square)")
    p("inside_corner_radius", 3, "Plan radius of the body cavity (0 for square)")
    p("end_edge_round", 2, "Round on the top and bottom outside edges of the end walls (0 for none)")
    # loose tenons at the seams
    p("tenon_engagement", 60, "Length embedded on EACH side of splice")
    p("tenon_thickness", 11.4, "Transverse loose tenon thickness")
    p("tenon_height", 44.6, "Vertical loose tenon height")
    p("tenon_fit_gap", 0.1, "TOTAL mortise clearance across thickness and height")
    p("tenon_tip_gap", 1.2, "Extra blind depth beyond tenon")
    p("tenon_chamfer", 1, "45 degree lead on both tenon ends")
    p("tenon_z", "rim_height/2", "Height of the tenon centre above the floor top")
    p("joint_bolt_diameter", 4.5, "#8 / M4 clearance passage")
    p("joint_bolt_vertical_pitch", 18, "Distance between upper and lower bolts")
    p("bolt_head_counterbore_diameter", 8.5, "Optional outside counterbore")
    p("bolt_head_counterbore_depth", 2.5, "Optional outside counterbore depth")
    p("nut_pocket_across_flats", 7.4, "Trial M4/#8 hex recess; measure chosen nut")
    p("nut_pocket_depth", 3.4, "Optional inside hex recess depth")
    # the floor
    p("floor_thickness", 5, "Total floor panel thickness")
    p("rail_groove_depth", 7, "Groove depth into the front and rear rails")
    p("end_groove_depth", 7.5, "Groove depth into the end walls")
    p("floor_fit_gap", 0.5, "TOTAL groove clearance, including cleanup allowance")
    p("floor_lap_length", 15, "Overlap of the glued floor halves")
    p("floor_lap_shoulder_gap", 0.2, "Relief at each lap shoulder")
    p("groove_roof_angle", 30, "Above horizontal; confirmed by printed 3-inch U coupon", unit="deg")
    # feet and other pilots
    p("foot_insert_diameter", 4, "M3 heat-set insert nominal pilot")
    p("foot_insert_depth", 6.7, "Blind foot insert plus tip clearance")
    h = b.prof.get("hold_down")
    if h:
        end, wall = h.get("end", "handwheel"), h.get("wall", "front")
        thread = h.get("thread", "M4")
        off = h.get("offset", 55)
        if wall == "end":   # in the top of the end wall, measured back from the outside of the front rail
            name, note = "hold_down_back_from_front_face", "Hold-down insert back from the outside of the front rail"
        else:               # in the top of the front rail, measured in from the outside of the end wall
            name, note = "hold_down_offset_from_%s_end" % end, "Hold-down insert from the outside of the %s end" % end
        off, note = off if isinstance(off, list) else (off, note)
        p(name, off, note)
        p("hold_down_insert_diameter", h.get("pilot", 5.7), "Trial pilot for the %s heat-set insert" % thread)
        p("hold_down_insert_depth", h.get("depth", 9.3), "Blind insert pilot depth from the rim")
        if h.get("screw_clearance"):
            p("hold_down_screw_clearance", h["screw_clearance"], "%s screw clearance below the insert" % thread)
            p("hold_down_screw_depth", h.get("screw_depth", 12), "Screw clearance depth below the insert pilot")

    seat.declare(b)
    dv("groove_roof_slope", "tan(groove_roof_angle)", unit="")
    dv("opening_length", "casting_length+opening_clearance")
    dv("opening_depth", "casting_depth+opening_clearance")
    inset = b.inset = seat.inset(b)  # how far the walls run in under the bed (rebate seats), or None
    dv("frame_length", "opening_length+2*end_wall" if not inset else "opening_length+2*(end_wall-%s)" % inset)
    dv("frame_depth", "opening_depth+2*rail_wall" if not inset else "opening_depth+2*(rail_wall-%s)" % inset)
    dv("front_seam", "frame_length/2+seam_stagger")
    dv("rear_seam", "frame_length/2-seam_stagger")
    dv("groove_roof_height", "floor_fit_gap/2")
    dv("groove_bottom_height", "-floor_thickness-floor_fit_gap/2")
    lo = "end_wall+opening_clearance/2" if not inset else "end_wall-%s+opening_clearance/2" % inset
    dv("hinge_first_axis", "%s+hinge_first_from_casting_left" % lo)
    dv("hinge_second_axis", "hinge_first_axis+hinge_axis_pitch")
    dv("rear_opening_face", "frame_depth-rail_wall" if not inset else "frame_depth-rail_wall+%s" % inset)
    dv("floor_x_min", "end_wall-end_groove_depth+floor_fit_gap/2")
    dv("floor_x_max", "frame_length-floor_x_min")
    dv("floor_y_min", "rail_wall-rail_groove_depth+floor_fit_gap/2")
    dv("floor_y_max", "frame_depth-floor_y_min")
    dv("floor_mid_x", "frame_length/2")


# =============================================================== U frames
def footprint(b, side, hw, body):
    """The U in plan: end wall and the two rails up to the seams, outside corners rounded."""
    d = b.d
    sf = "front_seam" if not hw else "frame_length-front_seam"
    sr = "rear_seam" if not hw else "frame_length-rear_seam"
    ocr, icr = "outer_corner_radius", "inside_corner_radius"
    k = d.sketch("%s | U footprint" % body, [b.X(0, hw), 0, "-frame_extension"], (-1 if hw else 1, 0, 0), (0, 1, 0))
    outer = b.v(ocr) > 0
    inner = b.v(icr) > 0
    k.line((ocr if outer else 0, 0), (sf, 0), (sf, "rail_wall"),
           ("end_wall+%s" % icr if inner else "end_wall", "rail_wall"))
    if inner:
        k.arc(("end_wall", "rail_wall+%s" % icr), ("end_wall+%s" % icr, "rail_wall"),
              ("end_wall+%s" % icr, "rail_wall+%s" % icr), icr)
        k.line(("end_wall", "rail_wall+%s" % icr), ("end_wall", "frame_depth-rail_wall-%s" % icr))
        k.arc(("end_wall+%s" % icr, "frame_depth-rail_wall"), ("end_wall", "frame_depth-rail_wall-%s" % icr),
              ("end_wall+%s" % icr, "frame_depth-rail_wall-%s" % icr), icr)
        k.line(("end_wall+%s" % icr, "frame_depth-rail_wall"), (sr, "frame_depth-rail_wall"))
    else:
        k.line(("end_wall", "rail_wall"), ("end_wall", "frame_depth-rail_wall"), (sr, "frame_depth-rail_wall"))
    k.line((sr, "frame_depth-rail_wall"), (sr, "frame_depth"), (ocr if outer else 0, "frame_depth"))
    if outer:
        k.arc((ocr, "frame_depth"), (0, "frame_depth-%s" % ocr), (ocr, "frame_depth-%s" % ocr), ocr)
        k.line((0, "frame_depth-%s" % ocr), (0, ocr))
        k.arc((0, ocr), (ocr, 0), (ocr, ocr), ocr)
    else:
        k.line((0, "frame_depth"), (0, 0))
    k.done()
    d.extrude("%s | Full-height walls" % body, k, "rim_height+frame_extension", "new", body, (0, 0, 1))


def notches(b, side, hw, body):
    """Clearance cut into the ledge under the bed, for lugs and screws on the casting's underside."""
    if b.inset is None:
        if b.prof.get("notches") and side == "Needle":
            print("note: notches cut the ledge of a rebate seat; this seat has none, so they are left out")
        return
    for n in b.prof.get("notches", []):
        rear = n.get("side", "rear") == "rear"
        if b.frame_of(n["x"], "rear_seam" if rear else "front_seam") != side:
            continue
        w, drop = n["width"], n["drop"]
        y = "frame_depth-rail_wall-1" if rear else "rail_wall-wall_inset"
        b.d.box("%s | %s" % (body, n["name"]), body, ["%s-%s/2" % (P(n["x"]), P(w)), y, "seat_height-%s" % P(drop)],
                w, "wall_inset+1", "%s+rim_height-seat_height+1" % P(drop))


def mortises_and_bolts(b, side, hw, body):
    d = b.d
    for wall in ("Front", "Rear"):
        seam = "front_seam" if wall == "Front" else "rear_seam"
        y0 = "0" if wall == "Front" else "(frame_depth-rail_wall)"
        k = d.sketch("%s | %s blind mortise" % (body, wall), [seam, "%s+rail_wall/2" % y0, "tenon_z"], (0, 1, 0), (0, 0, 1))
        tenon_profile(k, "(tenon_thickness+tenon_fit_gap)", "(tenon_height+tenon_fit_gap)")
        k.done()
        d.extrude("%s | %s mortise depth" % (body, wall), k, "tenon_engagement+tenon_tip_gap", "cut", body,
                  (1 if hw else -1, 0, 0))
        bx = "%s%stenon_engagement/2" % (seam, "+" if hw else "-")
        for level, sgn in (("Lower", "-"), ("Upper", "+")):
            z = "tenon_z%sjoint_bolt_vertical_pitch/2" % sgn
            name = "%s | %s %s" % (body, wall, level)
            k = d.sketch("%s bolt passage sketch" % name, [bx, "%s+rail_wall+1" % y0, z], (1, 0, 0), (0, 0, 1))
            teardrop(k, "joint_bolt_diameter")
            k.done()
            d.extrude("%s through-bolt passage" % name, k, "rail_wall+2", "cut", body, (0, -1, 0))
            # Optional, suppressed in the default build: an outside counterbore for the bolt head and
            # an inside hex pocket for the nut. Configuration "Counterbored bolts with captive nuts".
            cb_y = "0" if wall == "Front" else "frame_depth-bolt_head_counterbore_depth"
            d.suppress(d.cylinder("%s OPTIONAL outside head counterbore" % name, body, [bx, cb_y, z],
                                  "bolt_head_counterbore_diameter", "bolt_head_counterbore_depth", "Y"), NUTS)
            ny = "rail_wall" if wall == "Front" else "frame_depth-rail_wall+nut_pocket_depth"
            k = d.sketch("%s OPTIONAL inside hex nut pocket sketch" % name, [bx, ny, z], (1, 0, 0), (0, 0, 1))
            hexagon(k, "nut_pocket_across_flats")
            k.done()
            d.suppress(d.extrude("%s OPTIONAL inside hex nut pocket" % name, k, "nut_pocket_depth", "cut", body,
                                 (0, -1, 0)), NUTS)


def tenon_profile(k, t, h):
    """Loose tenon section: round bottom, straight sides, a 90 degree pitched crown so the mortise
    prints without support in an upright frame. t and h are bracketed expressions."""
    r = "(%s/2)" % t
    lo = "-%s/2+%s" % (h, r)
    up = "%s/2-sqrt(2)*%s" % (h, r)
    q = "(%s/sqrt(2))" % r
    k.arc(("-%s" % r, lo), (r, lo), (0, lo), r)
    k.line((r, lo), (r, up))
    k.arc((r, up), (q, "(%s)+%s" % (up, q)), (0, up), r)
    k.line((q, "(%s)+%s" % (up, q)), (0, "%s/2" % h), ("-%s" % q, "(%s)+%s" % (up, q)))
    k.arc(("-%s" % q, "(%s)+%s" % (up, q)), ("-%s" % r, up), (0, up), r)
    k.line(("-%s" % r, up), ("-%s" % r, lo))


def teardrop(k, dia):
    """A sideways hole that prints without support: a circle with a 45 degree pointed top."""
    q = "%s/2/sqrt(2)" % dia
    k.arc(("-(%s)" % q, q), (q, q), (0, 0), "%s/2" % dia)
    k.line((q, q), (0, "2*(%s)" % q), ("-(%s)" % q, q))


def hexagon(k, af):
    """A hexagon across flats af, flats top and bottom."""
    a, c, h = "%s/sqrt(3)" % af, "%s/(2*sqrt(3))" % af, "%s/2" % af
    k.poly((c, h), ("-%s" % c, h), ("-%s" % a, 0), ("-%s" % c, "-%s" % h), (c, "-%s" % h), (a, 0))


def groove_section(k, depth):
    """Floor groove section: square bottom, roof sloping up into the wall at groove_roof_angle."""
    k.poly((0, "groove_bottom_height"), (depth, "groove_bottom_height"),
           (depth, "groove_roof_height-%s*groove_roof_slope" % P(depth)), (0, "groove_roof_height"))


def grooves(b, side, hw, body):
    """The floor's grooves in both rails (cut full length, each frame takes its own share) and its own end."""
    d = b.d
    inset = b.inset
    run_x = "opening_length+2*end_groove_depth" if not inset else "opening_length-2*wall_inset+2*end_groove_depth"
    run_y = "opening_depth+2*rail_groove_depth" if not inset else "opening_depth-2*wall_inset+2*rail_groove_depth"
    k = d.sketch("%s | Front floor groove cross-section" % body, ["end_wall-end_groove_depth", "rail_wall", 0],
                 (0, -1, 0), (0, 0, 1))
    groove_section(k, "rail_groove_depth")
    k.done()
    d.extrude("%s | Front floor groove" % body, k, run_x, "cut", body, (1, 0, 0))
    k = d.sketch("%s | Rear floor groove cross-section" % body, ["end_wall-end_groove_depth", "frame_depth-rail_wall", 0],
                 (0, 1, 0), (0, 0, 1))
    groove_section(k, "rail_groove_depth")
    k.done()
    d.extrude("%s | Rear floor groove" % body, k, run_x, "cut", body, (1, 0, 0))
    k = d.sketch("%s | %s end floor groove cross-section" % (body, side),
                 [b.X("end_wall", hw), "rail_wall-rail_groove_depth", 0], (1 if hw else -1, 0, 0), (0, 0, 1))
    groove_section(k, "end_groove_depth")
    k.done()
    d.extrude("%s | %s end floor groove" % (body, side), k, run_y, "cut", body, (0, 1, 0))
    if b.v("inside_corner_radius") > 0:
        # The cavity's rounded inside corners would stop the square floor corners: clear them.
        x = "end_wall" if not hw else "frame_length-(end_wall+inside_corner_radius)"
        for wall, y in (("Front", "rail_wall"), ("Rear", "frame_depth-rail_wall-inside_corner_radius")):
            d.box("%s | %s floor clearance through corner fillet" % (body, wall), body,
                  [x, y, "groove_bottom_height"], "inside_corner_radius", "inside_corner_radius",
                  "groove_roof_height-groove_bottom_height")


def feet(b, side, hw, body):
    for wall, y in (("Front", "rail_wall/2"), ("Rear", "frame_depth-rail_wall/2")):
        b.d.cylinder("%s | %s rubber foot insert" % (body, wall), body, [b.X("end_wall/2", hw), y, "-frame_extension"],
                     "foot_insert_diameter", "foot_insert_depth", "Z")


def extras(b, side, hw, body):
    """A heat-set insert in the front rim for a hold-down thumbscrew, on the frame at the chosen end."""
    h = b.prof.get("hold_down")
    if not h:
        return
    end = h.get("end", "handwheel")
    if hw != (end == "handwheel"):
        return
    if h.get("wall", "front") == "end":
        x = b.X("(end_wall-wall_inset)/2" if b.inset else "end_wall/2", hw)
        y = "hold_down_back_from_front_face"
    else:
        x = b.X("hold_down_offset_from_%s_end" % end, hw)
        y = "(rail_wall-wall_inset)/2" if b.inset else "rail_wall/2"
    b.d.cylinder("%s | Hold-down %s heat-insert pilot" % (body, h.get("thread", "M4")), body,
                 [x, y, "rim_height-hold_down_insert_depth"], "hold_down_insert_diameter", "hold_down_insert_depth", "Z")
    if h.get("screw_clearance"):
        b.d.cylinder("%s | Hold-down screw clearance" % body, body,
                     [x, y, "rim_height-hold_down_insert_depth-hold_down_screw_depth"],
                     "hold_down_screw_clearance", "hold_down_screw_depth+0.5 mm", "Z")


def rounds(b, side, hw, seat):
    """Rounds last, once every cut is in."""
    body = "%s U frame" % side
    b.d.raw("component.activate", component=body)
    seat.rounds(b, side, hw, body)
    if b.v("end_edge_round") > 0:
        for edge, z in (("upper", "rim_height"), ("lower", "-frame_extension")):
            b.d.fillet("%s | Outside %s end" % (body, edge), body,
                       [[b.X(0, hw), "frame_depth/2", z]], "end_edge_round")


# =============================================================== tenons and floor
def tenons(b):
    d = b.d
    for wall in ("Front", "Rear"):
        seam = "front_seam" if wall == "Front" else "rear_seam"
        yc = "rail_wall/2" if wall == "Front" else "frame_depth-rail_wall/2"
        body = "%s loose tenon" % wall
        d.component(body)
        k = d.sketch("%s | Rounded lower edge and pitched crown" % body, ["%s-tenon_engagement" % seam, yc, "tenon_z"],
                     (0, 1, 0), (0, 0, 1))
        tenon_profile(k, "(tenon_thickness)", "(tenon_height)")
        k.done()
        d.extrude("%s | Two engagement lengths" % body, k, "2*tenon_engagement", "new", body, (1, 0, 0))
        d.chamfer("%s | 45 degree insertion lead" % body, body,
                  [["%s-tenon_engagement" % seam, yc, "tenon_z-tenon_height/2"],
                   ["%s+tenon_engagement" % seam, yc, "tenon_z-tenon_height/2"]], "tenon_chamfer")
        for half, s in (("Needle", "-"), ("Handwheel", "+")):
            for level, t in (("Lower", "-"), ("Upper", "+")):
                d.cylinder("%s | %s half %s bolt" % (body, half, level), body,
                           ["%s%stenon_engagement/2" % (seam, s), "%s-tenon_thickness" % P(yc),
                            "tenon_z%sjoint_bolt_vertical_pitch/2" % t],
                           "joint_bolt_diameter", "2*tenon_thickness", "Y")
        d.look([body], "#8a6d1f", "Tenon")
        d.print_on(body, [seam, "%s-tenon_thickness/2" % P(yc), "tenon_z"], "%s_tenon" % wall)


def floor(b):
    """Two floor halves, glued at a half lap in the middle; each edge sloped to match the groove roof."""
    d = b.d
    lap = ("floor_mid_x-floor_lap_length/2", "floor_mid_x+floor_lap_length/2")
    for side, hw in FRAMES:
        body = "%s floor panel" % side
        d.component(body)
        x0, x1 = (lap[0], "floor_x_max") if hw else ("floor_x_min", lap[1])
        k = d.sketch("%s | Overall panel outline" % body, [0, 0, "-floor_thickness"])
        k.poly((x0, "floor_y_min"), (x1, "floor_y_min"), (x1, "floor_y_max"), (x0, "floor_y_max"))
        k.done()
        d.extrude("%s | Full panel thickness" % body, k, "floor_thickness", "new", body, (0, 0, 1))
        # needle half keeps its lower half in the lap, the handwheel half its upper half
        z = "-floor_thickness" if hw else "-floor_thickness/2"
        l0 = lap[0] if hw else "floor_mid_x-floor_lap_length/2-floor_lap_shoulder_gap"
        l1 = "floor_mid_x+floor_lap_length/2+floor_lap_shoulder_gap"
        k = d.sketch("%s | Glue lap relief outline" % body, [0, 0, z])
        k.poly((l0, "floor_y_min"), (l1, "floor_y_min"), (l1, "floor_y_max"), (l0, "floor_y_max"))
        k.done()
        d.extrude("%s | Half thickness glue lap" % body, k, "floor_thickness/2", "cut", body, (0, 0, 1))
        for edge, origin, xd, depth, run, along in (
                ("Front", [x0, "floor_y_min", 0], (0, 1, 0), "rail_groove_depth", "%s-%s" % (P(x1), P(x0)), (1, 0, 0)),
                ("Rear", [x0, "floor_y_max", 0], (0, -1, 0), "rail_groove_depth", "%s-%s" % (P(x1), P(x0)), (1, 0, 0)),
                ("%s end" % side, ["floor_x_max" if hw else "floor_x_min", "floor_y_min", 0], (-1 if hw else 1, 0, 0),
                 "end_groove_depth", "floor_y_max-floor_y_min", (0, 1, 0))):
            k = d.sketch("%s | %s matching edge profile" % (body, edge), origin, xd, (0, 0, 1))
            e = "(%s-floor_fit_gap/2)" % depth
            k.poly((0, "-%s*groove_roof_slope" % e), (e, 0), (e, 1), (0, 1))
            k.done()
            d.extrude("%s | %s mating edge relief" % (body, edge), k, run, "cut", body, along)
        d.look([body], "#d9d4c7", "Floor")
        far = "floor_x_max-20" if hw else "floor_x_min+20"
        # The handwheel half's lap lip is its upper half: printed top face down, the lip lies on the plate and
        # its glue face comes out as a clean top surface. Its sloped edges then face down at the groove roof angle.
        d.print_on(body, [far, "frame_depth/2", 0 if hw else "-floor_thickness"], "%s_floor" % side)
