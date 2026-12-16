# TuffSew stitch regulator — engineering review of the v0.1 concept

Review of `TuffSew_regulator_requirements_for_Muse.md` (2026-10-26). No measurements yet — this is a design review only, not a fitted part. All dimensions below are the brief's provisional numbers.

## What checks out

**The ellipse math is correct.** For a point lever on the vertical centerline, the stop distance is `y = 1/sqrt(sin²θ/a² + cos²θ/b²)`. With a=7, b=30, the geometric stop runs 30.0 mm at 0° down to 7.7 mm at 65° (24.3 at 10°, 17.2 at 20°, 11.6 at 35°, 9.0 at 50°). The symmetry argument is also sound *for that ideal case*: a centered ellipse is 180°-symmetric, so a centered, straight, point lever gets equal ± stops at every angle.

**The rim-bearing idea is the right call.** A central pivot screw would sit exactly where the lever needs to be at zero feed. Capturing the disc by its rim avoids that, and it is what makes the Singer-style single-plate experience possible without a central axle.

**The brief already flags the two biggest risks correctly:** the underside lock nut is unsolved, and geometric symmetry does not prove equal sewn stitches. Both are real.

## Findings, in order of importance

### 1. The point-lever math overstates the long stop for a real lever

A real lever has diameter, and near the long setting the ellipse narrows to a point. The lever contacts the ellipse walls before its center reaches the geometric tip. For the unrotated ellipse (a=7, b=30), the actual maximum center stop is:

| Lever diameter | Point model | Actual (circle-in-ellipse) |
|---|---|---|
| 5 mm | 27.5 mm | 27.3 mm |
| 6 mm | 27.0 mm | 26.4 mm |
| 8 mm | 26.0 mm | 23.9 mm |

An 8 mm lever loses 2 mm of travel at the long end. The error shrinks at short settings, where contact is on the flatter part of the rotated ellipse. Practical consequence: do not set the 0°/65° angle range from the point formula. Set it from the measured lever diameter and the machine's actual lever throw (see checklist). If the machine's own internal stop is shorter than ~24–27 mm, the 0° setting is dead travel.

### 2. The lock design and the window size are in conflict — prefer the tang alternative

As modeled, the lock knob (9 mm dia) rides in the cover's center window at radius 29 mm, so the window must stay at 68 mm diameter. That leaves only **1 mm of radial overlap** holding the 70 mm disc under the cover — thin for a printed part carrying a spring-loaded lever, and the knob clears the window edge by only 0.5 mm.

The brief's alternative (a tang on the rotor rim running in an arc slot in the fixed retainer) solves two problems at once: it frees the window to shrink (giving 3–5 mm of rim capture) and it eliminates the trapped-nut-below-the-base problem entirely, since the clamp is on top. **Recommendation: make the rim tang the primary lock design, not the fallback.** The base then needs no arc slot at all, which simplifies it.

### 3. Counterbore in the model is flush with the rotor, not below it

The mount-screw counterbore runs from z=2.2 to z=5.2, and the rotor bottom sits at z=5.2. Screw heads would be exactly coplanar with the rotor's sliding face — zero clearance, so the disc will drag on the heads. Deepen the counterbore so head tops sit at least 0.5 mm below the rotor plane, or raise the rotor clearance.

### 4. Symmetry depends entirely on the lever path measurement

The whole concept rests on the lever traveling on a straight line through the ellipse center. If the lever swings on an arc (very likely — it's a pivoted lever), or its lateral position shifts with height, the ± stops are no longer symmetric, and no centered ellipse fixes that. The fix would then be an offset or asymmetric aperture, or a calibration map — not a geometry tweak. This is the single most important Wednesday measurement: the lever's full 3D swept path at forward extreme, zero, and reverse extreme, including any lateral shift and depth change.

### 5. Even perfect geometry may not give equal stitches

Feed geometry and timing can differ by direction (the brief notes this). The sew test at multiple settings on project material is the actual acceptance test, not the geometry. Plan on a one-time calibration: if reverse consistently sews, say, 5% short, the aperture or the angle scale gets a compensating offset.

### 6. Smaller items

- **Cover fasteners:** 4 corner screws (3.3 mm holes) into a 5 mm printed base will not hold threads under vibration. Use heat-set inserts or through-bolts with nuts.
- **Base lever slot (14 × 78):** must clear the lever's full swept volume, including any arc deviation. Width 14 mm is only adequate if the lever is slim and its path is close to straight — verify by measurement.
- **Return spring vs. slot friction:** the printed slot edges add friction the original open slot didn't have. Test spring return with the motor off before sewing; if return is sluggish, the rotor slot needs a low-friction lining or the rotor needs to be nylon rather than PLA/PETG.
- **Wear:** the contact point on the ellipse moves with angle, so you can't armor just the extremes. Treat the rotor as a cheap replaceable wear part, or print it in nylon.
- **Mounting holes:** confirm which holes are the originals vs. holes the Sailrite plate added, and that the machine face under an 86 × 104 mm base is flat and clear of the handwheel and casting bosses.
- **Lock creep:** a single hand knob on a stud can creep under vibration and spring load. Use a star knob with a large washer, or a cam lever, and check it after a sew session.

## Wednesday measurement checklist

Bring calipers, a steel ruler, a camera, and scrap of the project material. Photograph everything straight-on with a ruler in frame.

1. **Mounting holes.** Center-to-center pitch; screw diameter and thread; head diameter; maximum usable screw length (hole depth); which holes are original vs. Sailrite.
2. **Lever.** Diameter at the intended contact plane; position at zero feed (mark it on the casting with tape); forward-extreme and reverse-extreme positions measured from zero; lateral shift and depth/height change through the travel (this decides whether the ellipse works at all).
3. **Zero feed and stitch map.** Find true zero feed (sew until the fabric doesn't advance). Then at 4–5 lever positions, sew forward and reverse on project material and measure stitch length over 10 stitches each way. This is the calibration data.
4. **Envelope.** Outline of the area the base can occupy; clearance to handwheel, casting bosses, and the Sailrite spring; maximum protrusion from the machine face; flatness of the face.
5. **Return spring.** Force to move the lever (a luggage scale works); does it return fully on its own; can the Sailrite spring be reused (photo + dimensions).
6. **Singer 201 reference (optional).** Photos of the fixed cover and regulating plate assembled and removed, at short and long settings, showing pivot and locking details.

## Suggested order of work after measurements

1. Recompute the aperture from the measured lever diameter and throw; set the angle range from real numbers, not 0–65°.
2. Redesign the lock as a rim tang + arc slot in the retainer; drop the base arc slot and the underside nut.
3. Print fit-check parts first (base + rotor, no motor power): verify unobstructed lever and handwheel travel through the full range, spring return, and lock hold.
4. Sew forward/reverse on scrap at multiple settings; apply a calibration offset if directions differ systematically.
5. Then produce the dimensioned drawing and final printable components.

## Concept drawings (2026-10-26, from photo-derived dims — NOT build-ready)

GPT's mock-up (user-supplied) assessed: stack order (base → rotor → cover), two original screws + four cover screws, rim capture, and knob-on-rotor through an arc slot are all right — that last one is the rim-tang lock. But its rotor opening is a made-up asymmetric blob, not a derived profile (an asymmetric opening gives mismatched F/R stops unless the lever path itself is asymmetric); it has no dimensions; its cover slot is drawn far wider than the real ~9.5 mm slot; its two panels are geometrically inconsistent (knob point at the rotor rim vs arc slot at a smaller radius); and its stack needs no drilling at all, leaving the four-corner drilling note unresolved.

Dimensioned concept drawings built from the photo measurements (script + PNGs):

- `~/workspace/your_files/TuffSew_regulator_drawings.py`
- `~/workspace/your_files/TuffSew_regulator_plan_views.png` (front / rotor / base)
- `~/workspace/your_files/TuffSew_regulator_section_stack.png` (section + exploded stack)

Design as drawn: base 80×84×5, mount pitch 43, counterbored; ring Ø76/Ø70.7 with an 85° gap for the tang; rotor Ø70×3, provisional 14×60 elliptical aperture, 8-wide tang to R38, M5 stud at R32; cover 80×84×3, 60×9.5 central slot, R32 arc slot 9 wide, 65° travel; knob Ø16 clamps the tang to the cover face; 4× M3 cover screws into heat-set inserts in the base — no new holes in the casting. Stack 11 mm, knob top 19 mm. The 80 mm width overhangs the original 65 mm plate by 7.5 mm/side — Wednesday must check the machine face is flat over 80×84.

## Photo-derived measurements (2026-10-26, from the ruler photos — estimates ±2 mm, calipers rule Wednesday)

Original TuffSew plate, measured off the two ruler photos (scale calibrated from the ruler's own inch marks, ~253–254 px/inch):

- Overall: ~84 mm long × ~65 mm wide. The brief's 86 × 104 envelope is bigger than the real plate in both dimensions, and the 70 mm disc alone is wider than the plate — the new assembly will overhang the original plate's footprint, so the machine-face clearance check is now critical.
- Mounting holes: oblong slots, pitch ~43 mm (brief guessed 50 mm — corrected), midway along the plate, one on each side of the central channel, channel centered between them.
- Central slot: ~60 mm long × ~9.5 mm wide (brief guessed 14 × 78). Lever travel is bounded by ~60 mm minus lever diameter — roughly ±27 mm for a 6 mm lever — which puts the ellipse's 0° long stop right at the travel limit. The angle range must be set from this, not from 0–65°.
- Four corner bosses: undrilled, roughly 50 × 52 mm rectangle (top/bottom photo readings spread 41–53 mm with perspective — calipers needed). These are the four-corner screw positions for a CudaStitch-style retainer.

CudaStitch reference (Reliable Barracuda 700BZ photo + 700BW page):

- The Barracuda is an upgraded Thompson walking-foot clone — same machine family as the TuffSew — so its regulator is a sibling-machine reference, closer than the Singer. Its plate: four corner screws, curved knob arc slot, symmetric F/R scale 1–6, central lever slot.
- The 700BW page confirms 6 mm max stitch; it carries no mechanism detail.
- Four-corner mounting requires drilling and tapping (user-accepted; he has taps and dies). Open question: whether the screws go into the original plate's four corner bosses (casting untouched, original plate becomes the fixed base) or into the casting itself (permanent). The boss reading is the cleaner one and should be confirmed.

## SolidCraft parametric model (2026-10-26, Singer-like redesign — current)

Supersedes the dimensioned concept drawings above. Aaron's direction: model it
more like the Singer plate — round stack, offset pivot, shaped cam aperture
derived from the lever stops, thumbscrew/lock knob in the cover's arc slot,
stitch scale on the arc. Built and verified in SolidCraft 0.24.0 (CLI).

Location: `~/workspace/your_files/TuffSew_solidcraft/` — `README.md` there has
run commands, change points, and the Wednesday measurement list. Scripts are
the feature tree (STEP cannot carry one); the generator `generate.py` is the
source of truth and re-emits all six scripts.

Geometry (provisional, photo-derived, optimizer-checked):
- Pivot (−15, −10) from centre; lock radius 18 mm; travel 45° CCW,
  7.5°/mm stitch; rotor Ø84 × 3; cover/base Ø88 with 16 × 14 ears;
  **footprint 88 × 110** (supersedes the 80 × 84 concept footprint — Wednesday's
  machine-face flatness check must cover 88 × 110).
- Stack: base 0–5, rotor 5–8, cover 8–11, knob stud 5–11, grip 11–17, pin 0–10.
- Lever assumed Ø6, straight vertical path, linear feed map L(s) = 4.5·s;
  mounts pitch 43, Ø5.5, Ø10 × 3.5 counterbores; slot 60 × 9.5.
- Cam aperture: spline envelope of the lever-stop contact points
  inverse-rotated about the pivot into rotor coordinates, offset by lever
  radius. Upper boundary (0, 3) → (23.89, 7.68); lower (0, −3) →
  (−18.54, −34.75); max aperture radius ≈ 39.4 (rim wall ≈ 2.6 mm).

Parts: base (disc + ears + slot/ear holes + counterbores + rim fillet),
rotor (disc + rim fillet + cam aperture/pivot/lock cut), cover (disc + ears +
slots/arc slot/pivot clearance/ear holes + scale ticks + debossed 0–6 numbers
+ rim fillet), knob (lofted grip + stud + top fillet), pin (shaft + head).
Assembly: rigid base–cover, rigid base–pin, rigid rotor–knob, revolute
base–rotor limited 0–45°.

Verification (2026-10-26): all scripts run clean, assembly solves with no
conflicts; volumes match hand calculations (base 28,712 / rotor 11,565 /
cover 16,819 / knob 1,044 / pin 284 mm³); joint solve gives rotor + knob
exactly 1 dof; drive to 45° moves the knob to the far end of the arc slot;
snapshots confirm the cam shape and the stack. Known quirks: rotor rim fillet
must be ordered disc → fillet → aperture cut (kernel limitation); `eval`
bbox Y-min −40.87 for the rotor is a mesh-reporting artifact (disc complete
in the snapshot).

Open decisions carried forward: the cover screws into the base ears — no
casting drilling required in this design (sidesteps, does not answer, the
four-corner drilling question); the loose silver plate in the ruler photos is
assumed to be the original TuffSew plate; all dimensions are photo estimates
±2 mm pending Wednesday's calipers.

## Correction 2026-10-26: mount pitch, slot length, feed-map coupling, base pivot bore

Aaron's measurements from the new plate photos (not photo estimates):
- Mount pitch is **1.75" (44.45 mm)**, not the ~43 mm read off the earlier
  ruler photos. The original mounts are oblong slots, horizontal, left and
  right of the vertical central slot. The base's counterbored mounts were
  already horizontal (matching the photos) — the top/bottom ears carry only
  the new M3 cover screws, not machine mounts — but the pitch was 1.45 mm
  off, which would have bound the screws. Fixed to 44.45 mm.
- Central slot is **2.5" (63.5 mm)**, not 60 mm. Fixed.
- The slot-length change exposed a modeling coupling: the feed map had been
  defined as slot-travel × s/6, so lengthening the slot stretched the feed
  map (28.75 mm at s=6) and pushed the cam aperture through the rotor rim
  for travel ≥ 40°. Fixed by decoupling: feed map is now 4.5 mm lever travel
  per mm of stitch (27 mm at s=6, provisional machine property), and the
  slot only bounds it (27 + 3 mm lever radius = 30 mm fits the 31.75 mm
  half-slot, 1.75 mm spare). The verified set is restored: pivot (−15,−10),
  lock radius 18, travel 45°, rotor Ø84, aperture rim margin 0.12.
- Base pivot bore added: Ø5 through-hole at (−15,−10). The pin's shaft spans
  z 0–8 through the base (0–5) and rotor (5–8); the original base had no
  hole there, so the pin could not have been installed. The cover's Ø10
  hole captures the pin head, retaining the pin.
- Rebuilt and re-verified 2026-10-26: base 28,448 / rotor 11,565 / cover
  16,719 / knob 1,044 / pin 284 mm³; assembly solves with no conflicts.

## Tip-strength flaw flagged by Aaron 2026-10-26 (fix pending, folds into Wednesday's rebuild)

The rotor's cam aperture ends in sharp cusps where the circular end-cap arc
meets the upper/lower splines. Measured from the current geometry:
- Lower (max-stitch) tip at (−18.54, −34.75): the boundary turns ~148° there,
  so the void comes to a ~32° pointed wedge, with only 2.62 mm of material
  to the rotor rim. Thin wall + sharp re-entrant notch + a print-head
  reversal at the tip: this is the fragile one, and Aaron is right that it
  will not be strong.
- Upper tip at (23.89, 7.68): ~86° boundary turn (~94° void corner), but
  16.9 mm of material to the rim — a print-quality corner, not a breakage
  risk.
- The end-cap arc itself does not bulge past the spline endpoints (arc max
  radius 39.38 mm = the lower tip's radius), so the 2.62 mm rim wall is the
  true minimum; the problem is the cusp shape, not the wall thickness.
Fix (planned, not yet built): replace the circular end-cap arc with a
tangent-continuous spline that leaves UP[-1] along the upper spline's end
tangent and arrives at LO[-1] along the lower spline's end tangent — no
cusps at all, and the s=6 contact points stay exactly on the boundary (a
plain fillet would trim them back and shift the max-stitch stop). Apply
when the cam regenerates from Wednesday's lever/feed measurements.

## Correction 2026-10-27: bidirectional travel + true cam envelope (rebuilt)

Aaron, looking at the model snapshot: the control plate as designed had no
range of motion to go backward AND forward — zero sat at one end of the
travel, and the rotor only swung one way. He directed a re-envision of the
Singer rotating plate, noting the TuffSew runs opposite-handed to the
Singer (his qualifier: "I think"). The rebuild is zero-centred and
bidirectional, and rebuilding it exposed a deeper flaw in the first
model's cam math:

- **The first aperture construction was approximate, and wrong off-axis.**
  It plotted the pin's top/bottom contact points (0, y±r) inverse-rotated
  into rotor coordinates. That locus is the true cam envelope only when
  the pivot lies on the slot axis. With the pivot 18 mm off-axis, the
  signed version of that construction folds on the reverse side: the
  aperture boundary passed 0.014 mm from a lever centre at s=−2.5 — the
  pin disc would have stuck straight through the wall. The one-directional
  model only survived because its single lobe stayed on the gentle side,
  and its aperture was never checked for pin containment (the checks
  covered pivot/lock/rim clearances only). Its aperture was also loose:
  max radius 39.4 mm with a 2.6 mm rim wall at the folded tip.
- **The fix is the true envelope.** The lever-centre spine in rotor
  coordinates, offset by the lever radius along the spine normal, with
  semicircle end caps (the end discs' own circles, tangent to both
  walls). The pin is tangent to both walls at every setting, both
  directions, no play, no interference. The tip-strength flaw is resolved
  by construction: there are no cusps anywhere, and the rim wall is
  16.7 mm. Verified numerically (min centre-to-wall 2.97 mm vs radius
  3.0; spine curvature radius 20.2 mm; branch separation exactly 6.0 mm).
- **Chosen geometry** (deliberate pick, not the optimizer's travel-maximal
  top rank): pivot (−15,−10) kept, lock radius 18, rest angle 120°,
  travel **±25°** (4.17°/mm), direction +1 (CCW from zero = forward, lever
  up — the assumed hand; Wednesday's F/R extremes confirm or flip it with
  a one-line `DIRECTION` change, aperture mirrors). ±25° has the gentlest
  spine in the feasible set, most robust to Wednesday's lever-path
  correction re-shaping the spine; larger travels tighten the spine curve
  toward the folding limit. All 16 optimizer margins ≥ 0.77 mm.
- **Two more bugs found by the rebuild.** (1) The optimizer's `scale_fit`
  check was radial from the plate centre, but the scale orbits the pivot:
  it passed a phi0=140 layout whose F-end numbers fell off the disc. Now
  every mark's actual position is tested. (2) 3.5 mm scale numerals at 13
  marks in 50° of arc overlap each other and the ticks, and the deboss
  boolean fails outright; numerals are now 2.5 mm, with F/R labels inside
  the arc slot.
- **Rebuilt and re-verified 2026-10-27:** all scripts run clean, assembly
  solves with no conflicts; volumes base 28,448 / rotor 15,619 / cover
  16,549 / knob 1,044 / pin 284 mm³; joint solve rotor + knob exactly 1 dof
  (limits ±25°); drives to +25° and −25° put the knob at each end of the
  arc slot; snapshots `assembly_fwd.png`, `assembly_rev.png`,
  `rotor_top.png` confirm. The stale one-directional `assembly_max.png`
  was removed. Wednesday's measurements still govern the final numbers:
  lever diameter, swept path (arc vs straight re-shapes the spine), and
  the F/R feed map and rotation hand.

## 2026-10-27 (afternoon) — Captured-plate correction: the pivot is deleted

- **Aaron's Singer 201 photos (5 images, 13:17 PDT) correct the mechanism
  architecture.** There is no pivot in the Singer's regulator: the aperture
  plate is a disc *captured* between the cover and a recess in the machine
  head, rotating within the constrained depression about the plate centre.
  The silver knob's stud passes through the cover's arc slot and is retained
  by a nut on the aperture plate; moving the knob rotates the plate. The
  offset-pivot model built that morning (pivot pin through base and rotor,
  revolute joint about (−15,−10)) does not match how the real mechanism
  works, and is deleted.
- **Translation to the TuffSew.** The TuffSew head has no recess (flat
  face, Sailrite plate screwed flat), so the printed base provides the
  capture: a rim ring (Ø88 disc, Ø84.5 pocket, 3 mm tall) whose pocket
  holds the Ø84 rotor with a 0.25 mm/side slip fit, capped by the cover.
  The rotor rotates about the plate centre line. The knob's M5 stud passes
  through the cover's arc slot into the rotor's tapped knob hole;
  tightening locks by friction against the cover, as on the Singer.
- **Layout direction (Aaron's words).** Knob in the *upper-right* quadrant
  (like the CudaStitch; the Singer's is lower-left). Clockwise rotation
  *restricts* the stitch length. The aperture hole "should look similar
  but flipped over the horizontal axis" vs the Singer's. Implemented:
  rest angle 30°, arc 5°..55°, direction +1 (CCW from zero = longer
  stitch, so clockwise motion shortens it). The envelope is re-derived
  about the centre; the resulting crescent sweeps from the lower-right
  (reverse end) through the centre to the upper area (forward end), with
  the knob hole clear of the slot by 5.7 mm.
- **Lever-direction conflict, flagged not resolved.** The brief says up =
  forward, down = reverse. The first Singer photo shows the lever DOWN
  at the longest FORWARD stitch. These disagree about the TuffSew only if
  the TuffSew follows the Singer's convention — unconfirmed. The model
  keeps the brief's sign (`FEED_SIGN = 1`); Wednesday's F/R extreme lever
  positions settle it, and the flip is one line (`FEED_SIGN = -1`, the
  aperture mirrors, nothing else changes).
- **New checks for the centre-pivot layout.** The pivot-clearance checks
  are gone (no pivot hardware). Added: rim slip-fit check, and a *coupled*
  knob-vs-lever check (at each setting the knob disc and the lever disc
  must clear — the knob legitimately overhangs the central slot in plan
  at the top end, bridging it, so the old whole-slot clearance test was
  the wrong test). Scale/label checks now test every mark's actual
  position from the centre, including the F/R labels outside the numbers.
- **Rebuilt and re-verified 2026-10-27 (afternoon):** all four part
  scripts run clean, assembly solves with no conflicts; volumes base
  29,961 / rotor 15,465 / cover 16,785 / knob 1,044 mm³; joint solve rotor
  + knob exactly 1 dof (revolute about the centre line, ±25°); drives to
  +25°/−25° put the knob at (10.32, 14.74) / (17.93, 1.57), exactly the
  arc-slot ends; envelope containment re-checked (min centre-to-wall
  2.94 mm vs radius 3.0, chord error; spine curvature 30.9 mm; rim wall
  12 mm; branch separation exactly 6.0 mm). `pin.json` and the pin
  exports are removed; the knob carries the drive function now. One
  build bug: `rim_id` was both a parameter and a sketch dimension —
  SolidCraft refuses that; the pocket diameter now lives only as the
  dimension.
- **Still open for Wednesday:** lever-direction sign (above), swept path,
  feed map, recess-or-flat confirmation, rotation-hand confirmation, and
  the four-corner drilling question (still sidestepped: cover screws into
  base ears, no casting drilling).
