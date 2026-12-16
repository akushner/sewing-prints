"""TuffSew regulator, captured-plate architecture — v2 aperture (2026-10-27).

No pivot pin. The Singer 201 mechanism Aaron photographed has no pivot:
the aperture plate (Singer 45307) is a disc CAPTURED between the cover
(45306) and a recess in the machine head, rotating about the plate centre;
the knob's screw passes through the cover's arc slot and drives the
plate. The TuffSew head has no recess (flat face, confirmed 2026-10-27),
so the printed base provides the capture pocket. The knob sits in the
UPPER-RIGHT quadrant (Barracuda CudaStitch layout) at a large radius,
and clockwise/downward knob travel shortens the stitch.

V2 APERTURE DERIVATION (replaces the v1 narrow crescent, which could not
work — see HANDOFF S13.7 and review/): the knob sets a stitch MAGNITUDE
m in 0..6 mm; the lever chooses direction by hand (up = forward, down =
reverse; the TuffSew lever is NOT spring-loaded, Aaron 2026-10-27). At
the locked plate angle for magnitude m, the lever must travel the full
segment y in [-Y(m), +Y(m)] on the machine line x = 0 and be stopped
beyond both ends. In the plate frame that segment is the machine segment
inverse-rotated by the plate angle theta(m). The set of all lever
centres the aperture must admit is therefore the FAN of those segments
over m in 0..6, and the aperture itself is the fan swept by the lever
disc (fan offset by lever radius + print clearance): a wide, roughly
vertical bowtie opening — the same family as the Singer 45307 plate's
wide shaped opening, derived here from the TuffSew's own (provisional)
numbers rather than traced from the Singer. Verified property: a lever
centre lies in the fan IFF |y| <= Y(m) at plate angle theta(m), checked
numerically at every setting before any CAD is emitted.

Plate angle law (provisional, one-line change Wed/Thu): theta(m) =
(m - 3) * DEG_PER_MM, i.e. -30 deg at m=0 to +30 deg at m=6; the knob
(world angle PHI_FIXED + theta) sweeps 5..65 deg in the upper right.
Lever direction CONFIRMED by Aaron 2026-10-27: up = forward (+y),
down = reverse. FEED_SIGN stays +1.

Provisional inputs (photo-derived, replaced by Wed/Thu measurements):
lever diameter, straight lever path, linear feed map Y(m) = 4.5*m.
Mount pitch 1.75" (44.45 mm) and slot length 2.5" (63.5 mm) are Aaron's
measurements (2026-10-26). To refit: replace feed(), theta_of() and the
lever path (segments on x=0 become the measured path), re-run; the fan,
the aperture and every clearance below regenerate and re-verify.
All dimensions mm, angles degrees.
"""
import json, math, os
from itertools import product

OUT = os.path.expanduser("~/workspace/your_files/TuffSew_solidcraft")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- parameters
P = dict(
    lever_d=5.715,          # MEASURED 2026-10-31: 0.225 in lever rod
    slot_len=69.85, slot_w=9.5,   # 2.75" slot (casting opening, MEASURED 2026-10-31; the plate's own was 2.5")
    max_stitch=6.0,
    mount_pitch=44.45, mount_d=3.9,  # 1.75" pitch MEASURED; mount_d = #6-40 clearance (MEASURED 2026-10-31: #6-40 holes, major 3.51)
    mount_cbore_d=8.8, mount_cbore_depth=2.6,  # flat counterbore for 5/16 in (7.94) flat head. Was 3.8 when the base floor was 5 mm (1.2 mm web); at the 1/8 in (3.175) floor 3.8 punched through the back - Aaron caught it 2026-11-01. 2.6 seats heads up to 2.6 tall below the pocket floor, leaves a 0.58 mm web, and a 1/4 in screw still engages >= ~3.5 mm even if its length is measured overall. NOT deep enough for a #6 socket head (3.5 tall) - use flat/pan/cheese heads.
    mount_slot_extend=3.175,  # oblong mount slots: 1/8 in each side of nominal centre (Aaron 2026-10-28, stock-plate style)  # 10-32 flat head countersink (head D9.19/H2.95 max, B18.6.3); mouth oversize recesses head 0.4 below pocket floor
    nut_af=6.35, nut_t=2.49,       # #4-40 hex nut (MEASURED from Aaron's pack 2026-11-01, ASME B18.2.2: 1/4 in AF max, 3/32 height max)
    nut_recess_af=6.65, nut_recess_depth=2.8,  # printed hex recess (glue clearance) in base wings
    base_t=3.175, rotor_t=2.25, cover_t=3.0,   # 1/8" base floor, rotor 3/4 of the old 3 mm (Aaron fit check 2026-10-31)
    pocket_depth=2.75,          # rotor 2.25 + 0.5 spin clearance (Aaron asked 1 mm vs 0.5: 0.5 chosen - free spin, minimal rattle, knob clamp takes up the rest)
    base_r=42.0, cover_r=42.0,
    ear_w=34.0, ear_c=46.0, ear_h=14.0, ear_screw_dx=10.0,
    ear_corner_r=5.0,       # clamp-wing end-corner radius (Aaron 2026-10-28)
    wing_arc_r=8.0,         # clamp-wing tangent-arc radius in the ear sketch (Aaron 2026-10-28)
    base_ear_hole=3.1, cover_ear_hole=3.1,  # #4-40 screw clearance (major 2.845; was #8 4.31)
    # #8-32 flat head screw (Aaron 2026-10-28, spec from his doc):
    screw_major_d=4.17,    # #8 shank/thread major, 0.164 in
    screw_tap_drill=3.45,  # #29 drill 0.136 in for #8-32 (tap after printing)
    screw_clear_d=4.31,    # #18 drill 0.1695 in close clearance
    screw_head_d=7.92,     # flat head diameter 0.312 in
    csink_d=8.20,          # countersink diameter at the back face (flush dia 0.322 in)
    csink_angle=82.0,      # included angle, ASME B18.6.3
    screw_head_h=2.31,     # flat head height 0.091 in
    screw_recess=0.25,     # head face tucked this far above the rotor back (no rub)
    arc_slot_w=6.0,
    knob_d=16.0, knob_top_d=12.0, knob_h=6.0, stud_len=6.0,
    rim_id=84.5,            # capture pocket diameter (rotor OD + 0.5 clearance)
    rim_fillet=1.0, rotor_fillet=0.5,
    base_rim_fillet=0.8,   # base top rim: R1.0 fails in solidcraft 0.46 (result not a closed solid); 0.8 builds (2026-11-21)
    base_chamfer=0.6, cover_chamfer=0.6,   # were 0.8: at 0.8 the bottom chamfer blend meets the top fillet at the wing shoulders and SMLib cannot intersect the two blend surfaces (0.46); 0.6 builds on both parts
    knob_chamfer=1.0, rotor_chamfer=0.4,
    aperture_clear=0.25,    # print clearance on the lever envelope (absorbs spline ripple ~0.2; was 0.5, then 0.35 - rocker tilts and the thinner rotor kept the low-setting stops soft, acceptance 2026-10-31)
    lever_bar_frac=0.75,    # feed-bar width as a fraction of the slot width (Aaron: 3/4 of slot)
    lever_bar_t=6.0,        # feed-bar thickness along travel (PROVISIONAL = lever_d; measure Wed)
    lever_pivot_depth=50.8, # lever pivot behind the base back face, 2 in (PROVISIONAL, Aaron)
    lever_handle_len=12.5, # exposed bar beyond the cover face (Aaron: half of 25 mm total)
    lever_grip_len=12.5,   # grip beyond the exposed bar (Aaron: other half of 25 mm)
    scale_tick_r=-7.0, scale_num_r=-13.0,  # scale sits INSIDE the knob arc (offsets from lock radius)
    scale_tick_len=4.0, scale_tick_w=1.5,
    letter_depth=0.6,       # glyph deboss depth in cover: 3 layers at 0.2 (Aaron 2026-10-29)
    letter_proud=0.4,       # glyph inlay proud of cover face: exactly 2 layers at 0.2 (was 0.3 = 1.5 layers, a half-layer the slicer rounds away; Aaron 2026-11-21)
    divider_w=25.0, divider_h=1.2,  # F/R zero dividing line (left of lever slot)
)
R_LEV = P["lever_d"] / 2.0

# Feed-regulator rocker geometry (MEASURED 2026-10-31, Aaron): the lever
# is a fully threaded rod screwed into a rocker behind the casting. The
# rocker pivots on a horizontal (X) bore 2 in above the casting opening's
# bottom - the mount-screw line is at the opening's vertical centre
# (1.375 in), so the pivot sits PIVOT_Y above our origin - and
# PIVOT_DEPTH behind the casting front face (our base back, z=0). The
# rod attaches to the rocker ~0.61 in BELOW the pivot (threaded hole at
# 1.3875 in from the opening bottom), at ATTACH_DEPTH behind the face.
# That offset (the eccentricity behind the legacy plate's ramp) makes
# the rod sweep a shallow arc: at the plate its centre height Y and its
# tilt are both functions of the rocker angle, solved below. The rod
# line is PIVOT_Y from the pivot in Y whatever the attach depth;
# ATTACH_DEPTH only shifts the angle<->height phasing slightly.
PIVOT_Y = 15.875        # 0.625 in above the mount-screw line
PIVOT_DEPTH = 44.45     # 1.75 in behind the casting front face
ATTACH_DEPTH = 38.1     # rod/rocker joint ~1.25 in behind the 1/4 in casting (est.)
ATTACH_Y = 0.32         # 1.3875 in vs screw line 1.375 in (negligible; kept for the record)


def _lever_y_at_plate(phi_rad):
    """Lever-rod centre height at the plate mid-plane for rocker angle
    phi (rotation in the YZ plane; forward/up feed is phi < 0)."""
    zp = P["base_t"] + P["rotor_t"] / 2.0
    oy, oz = ATTACH_Y - PIVOT_Y, PIVOT_DEPTH - ATTACH_DEPTH
    ay = PIVOT_Y + oy * math.cos(phi_rad) - oz * math.sin(phi_rad)
    az = -PIVOT_DEPTH + oy * math.sin(phi_rad) + oz * math.cos(phi_rad)
    dy, dz = -math.sin(phi_rad), math.cos(phi_rad)
    return ay + (zp - az) * dy / dz


def lever_phi_for_y(y):
    """Rocker angle (deg) putting the rod centre at height y at the
    plate; |phi| is also the rod's tilt from the plate normal there."""
    # Y(phi) is monotonic decreasing on +-40 deg (checked: +38 mm at
    # -40 deg, -47 mm at +40 deg, 0.3 mm at 0).
    lo, hi = -0.7, 0.7
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if _lever_y_at_plate(mid) > y:
            lo = mid
        else:
            hi = mid
    return math.degrees(0.5 * (lo + hi))


def rod_tilt_deg(y):
    return abs(lever_phi_for_y(y))
# Rotation centre: the plate centre. There is no pivot pin; the plate is
# captured by the base's rim pocket and the cover, rotating about (0, 0).
PIVOT = (0.0, 0.0)
# Lever-direction sign CONFIRMED by Aaron 2026-10-27: up = forward (+y).
FEED_SIGN = 1.0
FEED_PER_MM = 4.5
DEG_PER_MM = 80.0 / 6.0     # plate rotation per mm: 80 deg total (CudaStitch-like sweep)
SETTINGS = [i * 0.5 for i in range(13)]   # stitch MAGNITUDES 0..6 in 0.5 steps
SCALE_S = list(range(0, 7))               # integer magnitudes for scale marks
R_LOCK = 30.0               # knob radius: outboard arc, ~3/4 of the plate diameter across
PHI_FIXED = -5.0            # knob hole angle in the PLATE frame; world arc -45..+35 deg (right side, CudaStitch-like)

# Candidate return for choose(): (score, R_LOCK, PHI_FIXED, TRAVEL, DIRECTION, ROTOR_R, margins)
TRAVEL = 40.0               # plate half-travel: theta in [-40, +40]
DIRECTION = 1


def feed(m):
    """Provisional linear feed map: lever travel (mm) for stitch magnitude m.

    Unsigned magnitude: the lever sits at +feed(m) for forward and
    -feed(m) for reverse at the same knob setting. FEED_SIGN carries
    Aaron's confirmed direction (up = forward); it flips both ends
    together and is not expected to change.
    """
    return FEED_SIGN * FEED_PER_MM * m


def theta_of(m):
    """Plate angle (deg) at stitch magnitude m: -30 at 0, +30 at 6."""
    return (m - P["max_stitch"] / 2.0) * DEG_PER_MM


def rot(pt, ang_deg):
    a = math.radians(ang_deg)
    c, s = math.cos(a), math.sin(a)
    return (pt[0] * c - pt[1] * s, pt[0] * s + pt[1] * c)


def dist_pt_rect(pt, hx, hy):
    """Distance from point to axis-aligned rectangle |x|<=hx, |y|<=hy."""
    dx = max(abs(pt[0]) - hx, 0.0)
    dy = max(abs(pt[1]) - hy, 0.0)
    return math.hypot(dx, dy)


def polyline_min_dist(pt, pts, closed=False):
    """Min distance from pt to a polyline through pts."""
    best = 1e9
    pairs = zip(pts, pts[1:] + pts[:1]) if closed else zip(pts, pts[1:])
    for a, b in pairs:
        ax, ay = a; bx, by = b; px, py = pt
        vx, vy = bx - ax, by - ay
        seg2 = vx * vx + vy * vy
        t = 0.0 if seg2 == 0 else max(0.0, min(1.0, ((px - ax) * vx + (py - ay) * vy) / seg2))
        best = min(best, math.hypot(px - (ax + t * vx), py - (ay + t * vy)))
    return best


FAN_TOP = P["max_stitch"] + 0.75   # fan overrun past 6 mm (see below)
FAN_SETTINGS = [i * 0.25 for i in range(int(FAN_TOP / 0.25) + 1)]  # 0..6.75


def fan_polygon():
    """Lever-centre fan in plate coordinates: forward branch m=6.75..0,
    then reverse branch m=0..6.75, closed by the two end segments. A
    lever centre is admissible at setting m IFF its plate-frame point
    lies in this polygon on the m-segment — the polygon IS the stop
    law. The fan overruns the 6 mm setting by 0.75 mm of stitch so the
    working 6 mm stop lands on the forward cam BRANCH, not on the
    round end cap: a cap-only stop wedges ~1.5 mm soft (measured on
    the first v2 build, 2026-10-27) before the pin's sides bite."""
    fwd = [rot((0.0, feed(m)), -theta_of(m)) for m in reversed(FAN_SETTINGS)]
    rev = [rot((0.0, -feed(m)), -theta_of(m)) for m in FAN_SETTINGS]
    return fwd + rev


def _in_polygon(pt, poly):
    x, y = pt
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if abs((x - x1) * (y2 - y1) - (y - y1) * (x2 - x1)) < 1e-9 \
                and min(x1, x2) - 1e-9 <= x <= max(x1, x2) + 1e-9 \
                and min(y1, y2) - 1e-9 <= y <= max(y1, y2) + 1e-9:
            return True
        if (y1 > y) != (y2 > y):
            xin = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if x < xin:
                inside = not inside
    return inside


LEVER_BAR_W = P["slot_w"] * P["lever_bar_frac"]
_PHI_MAX = math.atan(feed(P["max_stitch"]) /
                     (P["lever_pivot_depth"] + P["base_t"] + P["rotor_t"] / 2.0))  # atan: y = dz*tan(phi) at the plate plane
_Y_HALF_EFF = (P["lever_bar_t"] / 2.0 / math.cos(_PHI_MAX)
               + (P["rotor_t"] / 2.0) * math.sin(_PHI_MAX))
R_OFF = math.hypot(LEVER_BAR_W / 2.0, _Y_HALF_EFF) + P["aperture_clear"]
LEVER_CORNER_R = math.hypot(LEVER_BAR_W / 2.0, P["lever_bar_t"] / 2.0)


def aperture_points(n=120):
    """Aperture boundary (plate frame): the fan swept by the lever ROD.

    The lever is a round rod (D6, Aaron 2026-10-28; earlier builds
    swept the flat bar's RECTANGLE, whose corners balloon the opening
    where the settings' channels cross \u2014 with the smooth rod that
    balloon became ~\u00b15 mm of dead play at the m=0 null, measured on
    the first rod build). Each fan segment is therefore swept by the
    rod's true through-slab footprint: an ellipse-swept segment
    (anisotropic capsule) \u2014 radius R_LEV + clearance across the slot,
    and along travel the segment endpoint padded by half_t_m, the rod's
    tilt-elongated half extent through the 3 mm slab at that setting
    (per-setting, as before: a single worst-case pad softened the low
    stops ~1 mm). The union is star-shaped about the centre (every
    placement contains the origin), so per direction the boundary is
    the largest ray length inside any placement, found by binary
    search on the scaled segment distance. Returns n CCW points.
    """
    half_w = R_LEV + P["aperture_clear"]

    def _half_t(y):
        # Rod through-slab half extent at travel y: tilt from the
        # rocker solve. Forward and reverse tilts DIFFER (pivot above
        # the rod attach): at +27 mm the rod leans 29.7 deg, at -27 mm
        # 26.6 deg, so the footprint capsule needs a pad per end - a
        # single symmetric pad left the m=6 reverse stop open
        # (acceptance, 2026-10-31).
        phi = math.radians(rod_tilt_deg(y)) if y else 0.0
        return (P["lever_d"] / 2.0 / math.cos(phi)
                + (P["rotor_t"] / 2.0) * math.sin(phi)
                + P["aperture_clear"])

    placements = []
    for m in FAN_SETTINGS:
        th = math.radians(-theta_of(m))
        e1 = (math.cos(th), math.sin(th))          # world +X in plate frame
        e2 = (-math.sin(th), math.cos(th))         # world +Y in plate frame
        placements.append((e1, e2, feed(m),
                           _half_t(feed(m)), _half_t(-feed(m))))

    def inside(px, py, pl):
        e1, e2, hl_seg, ht_f, ht_r = pl
        # Asymmetric capsule: across = half_w everywhere; past either
        # segment end, that end's own pad sets the cap radius.
        sx = (px * e1[0] + py * e1[1]) / half_w
        u = px * e2[0] + py * e2[1]
        if u > hl_seg:
            dy = (u - hl_seg) / ht_f
        elif u < -hl_seg:
            dy = (-hl_seg - u) / ht_r
        else:
            dy = 0.0
        return sx * sx + dy * dy <= 1.0

    pts = []
    for k in range(n):
        phi = math.radians(360.0 * k / n)
        ux, uy = math.cos(phi), math.sin(phi)
        best = 0.0
        for pl in placements:
            lo, hi = 0.0, 48.0
            if not inside(hi * ux, hi * uy, pl):
                for _ in range(40):
                    mid = 0.5 * (lo + hi)
                    if inside(mid * ux, mid * uy, pl):
                        lo = mid
                    else:
                        hi = mid
            best = max(best, lo)
        pts.append((best * ux, best * uy))
    # One smoothing pass over the radial samples (neighbour average):
    # the max-over-placements radial function kinks where the binding
    # placement switches, and the CAD spline renders those as ripples.
    if len(pts) > 8:
        sm = []
        n = len(pts)
        for i in range(n):
            a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n]
            sm.append(((a[0] + 2 * b[0] + c[0]) / 4.0,
                       (a[1] + 2 * b[1] + c[1]) / 4.0))
        pts = sm
    # Radial samples only: forcing the placement corners into the
    # point list (352 points) made the sketch spline scallop between
    # corners and the aperture cut take minutes to rebuild. The 0.5 mm
    # clearance absorbs the ~0.2 mm spline dip at the corners instead.
    pts.sort(key=lambda q: math.atan2(q[1], q[0]))
    return pts


CSINK_DEPTH = P["rotor_t"]  # 2026-10-31: through-cone in the 2.25 rotor (head 2.31 is thicker than the plate; the 82 deg cone runs full depth and the head sinks ~0.16 below the back face on diameter difference alone)
CSINK_TOP_D = P["csink_d"] - 2 * CSINK_DEPTH * math.tan(math.radians(P["csink_angle"] / 2))


def lock_angle(m):
    """World angle of the knob at magnitude m (PHI_FIXED + plate angle)."""
    return PHI_FIXED + theta_of(m)


def lock_pos_plate():
    """Knob hole centre in PLATE coordinates (fixed in the plate)."""
    a = math.radians(PHI_FIXED)
    return (R_LOCK * math.cos(a), R_LOCK * math.sin(a))


def lock_pos_world(m):
    """Knob centre in world coordinates at magnitude m."""
    return rot(lock_pos_plate(), theta_of(m))


def check_candidate():
    """Validate the chosen v2 geometry. Returns (ok, margins); every
    margin must be >= 0. The headline check is the stop law itself."""
    rotor_r = 42.0
    cover_r = rotor_r + 2.0
    m = {}
    fan = fan_polygon()
    # Stop law: at every setting, centre in fan IFF |y| <= feed(m).
    # (Band of 0.75 mm around the stop excluded: polygon faceting
    # between the 0.5-step branch samples lives there.)
    worst_bad = 0
    for mag in SCALE_S:
        th = theta_of(float(mag))
        y = -30.0
        while y <= 30.0:
            got = _in_polygon(rot((0.0, y), -th), fan)
            want = abs(y) <= feed(float(mag)) + 1e-9
            if abs(abs(y) - feed(float(mag))) >= 0.75 and got != want:
                worst_bad += 1
            y += 0.5
    m["stop_law_violations"] = -float(worst_bad)  # margin-style: 0 = clean
    bnd = aperture_points()
    knob_plate = lock_pos_plate()
    m["aperture_rim"] = rotor_r - max(math.hypot(*q) for q in bnd)
    m["aperture_lock"] = polyline_min_dist(knob_plate, bnd, closed=True) \
        - (P["csink_d"] / 2 + 2.0)
    m["rim_clear"] = (P["rim_id"] / 2 - rotor_r) - 0.2
    m["lever_fits_slot"] = P["slot_len"] / 2 - (abs(feed(P["max_stitch"])) + R_LEV)
    # Cover arc slot (world 5..65 deg at R_LOCK): clear of the lever slot.
    arc_pts = []
    for i in range(81):
        ang = lock_angle(0.0) + i
        for rr in (R_LOCK - P["arc_slot_w"] / 2, R_LOCK + P["arc_slot_w"] / 2):
            arc_pts.append((rr * math.cos(math.radians(ang)),
                            rr * math.sin(math.radians(ang))))
    m["arc_clear_slot"] = min(dist_pt_rect(q, P["slot_w"] / 2, P["slot_len"] / 2)
                              for q in arc_pts) - 2.0
    m["arc_in_cover"] = (cover_r - 2.0) - max(math.hypot(*q) for q in arc_pts)
    # Scale ticks/numbers INSIDE the arc; F/R labels beside the lever slot.
    m["scale_fit"] = 1e9
    for s in SCALE_S:
        ang = math.radians(lock_angle(float(s)))
        ux, uy = math.cos(ang), math.sin(ang)
        for rr, half in ((R_LOCK + P["scale_tick_r"], P["scale_tick_len"] / 2),
                         (R_LOCK + P["scale_num_r"], 3.1)):  # 3.1 = half-diagonal of the 5 mm Arial Bold digits (was 2.0 for the 3.4 mm regular digits)
            cx, cy = rr * ux, rr * uy
            m["scale_fit"] = min(m["scale_fit"],
                                 (cover_r - 1.0) - (math.hypot(cx, cy) + half))
            m["scale_fit"] = min(m["scale_fit"],
                                 dist_pt_rect((cx, cy), P["slot_w"] / 2,
                                              P["slot_len"] / 2) - 2.0)
    # Knob vs lever, coupled per setting (world frame).
    worst = 1e9
    for mag in SETTINGS:
        kp = lock_pos_world(mag)
        for lp in ((0.0, feed(mag)), (0.0, -feed(mag)), (0.0, 0.0)):
            worst = min(worst, math.hypot(kp[0] - lp[0], kp[1] - lp[1]))
    m["knob_clear_lever"] = worst - (P["knob_d"] / 2 + R_LEV + 0.5)
    m["knob_on_cover"] = cover_r - (R_LOCK + P["knob_d"] / 2)
    return (min(m.values()) >= 0), m


def optimize():
    ok, m = check_candidate()
    cands = []
    if ok:
        score = (TRAVEL, min(m.values()), -42.0)
        cands.append((score, R_LOCK, PHI_FIXED, TRAVEL, DIRECTION, 42.0, m))
    return cands


def choose(cands):
    """The v2 geometry is a deliberate pick, not a grid optimum: knob at
    R30 in the upper right sweeping 60 deg (CudaStitch-like authority,
    10 deg per mm of stitch), plate D84. Fails loudly if the Wednesday
    inputs push it infeasible, so the refit is a conscious redesign."""
    assert cands, "chosen v2 geometry is not feasible — revisit R_LOCK/PHI_FIXED/TRAVEL"
    return cands[0]


if __name__ == "__main__":
    cands = optimize()
    if not cands:
        print("NO FEASIBLE GEOMETRY")
        raise SystemExit(1)
    score, r_lock, phi0, travel, direction, rotor_r, m = choose(cands)
    print("CHOSEN v2:")
    print(f"  r_lock={r_lock} knob plate angle={phi0} world arc "
          f"{lock_angle(0):.0f}..{lock_angle(6):.0f} deg, plate travel +/-{travel}")
    print("  margins:", {k: round(v, 2) for k, v in m.items()})
    bnd = aperture_points()
    print(f"aperture: {len(bnd)} boundary pts, max radius "
          f"{max(math.hypot(*q) for q in bnd):.2f} mm")
    print(f"knob hole (plate frame): {tuple(round(v, 2) for v in lock_pos_plate())}")
    for s in SCALE_S:
        print(f"  m={s}: plate {theta_of(float(s)):+.0f} deg, knob world "
              f"{lock_angle(float(s)):.0f} deg at "
              f"{tuple(round(v, 1) for v in lock_pos_world(float(s)))}")
