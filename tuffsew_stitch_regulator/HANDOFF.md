# TuffSew stitch-length regulator — handoff for continued design work

**Status:** work in progress, NOT a fitted or tested part. The current CAD is
provisional: it is built from two caliper measurements Aaron supplied plus
photo estimates and assumed values. Final geometry waits on Aaron measuring
the machine on Wednesday night, 2026-10-28. Do not present any dimension in
this package as verified fit unless it is tagged MEASURED below.

**Owner:** Aaron (Meta employee; this is a personal project). Machine: TuffSew
Deluxe Super portable walking-foot sewing machine (Thompson walking-foot
clone family). Fabrication: Bambu Lab A1 + AMS, taps and dies, ordinary metal
hardware available. Aaron prefers parametric/configurable CAD and Python.

**What "done" looks like:** a 3D-printable replacement for the external
stitch-length regulator plate in which ONE adjustment sets matching forward
and reverse stitch lengths, with the familiar user experience of a Singer
15-91/201 or a Reliable CudaStitch. Validate by: unpowered fit check, full
adjustment-range travel check, then sew tests forward and reverse on scrap at
several settings. Equal *sewn* stitch lengths are the goal, not just equal
geometric lever stops.

---

## 1. How the machine works today, and what is wrong with it

The machine originally had a plain, unmarked plate with a vertical lever
slot (see §4). It now wears a Sailrite EZ Set plate (see §5) with two
independently adjustable stop pins. The lever moves upward for forward and
downward for reverse (per the design brief — but see the open conflict in
§8.1: the Singer photos show lever DOWN = longest forward stitch, and it is
not yet confirmed which convention the TuffSew follows). The lever is
spring-loaded back toward forward.

The problem with the Sailrite setup: forward and reverse stops are set
independently, so matching lengths depend on two separate adjustments staying
put. The goal is a single rotating plate whose shaped opening sets both stops
at once, so one knob position guarantees matched forward/reverse lengths.

Desired operation (from the brief): loosen one lock; place the spring-loaded
lever at the desired forward setting; move the rotating stop plate against
the lever; tighten the lock; push the lever to its reverse stop for
backtacking; release to return to forward. A one-time calibration should be
possible if the feed linkage differs by direction.

---

## 2. Reference 1 — Reliable CudaStitch: the northstar (photo 07)

The CudaStitch is the factory regulator on Reliable Barracuda machines
(700BZ / 700BW). Per Aaron, the Barracuda is "a very upgraded Thompson
walking-foot clone" — the same machine family as the TuffSew, so it is a
closer mechanical reference than the Singer. Its hidden internal geometry is
NOT confirmed; do not assume it.

**What photo 07 shows** (Reliable Corporation product shot of a Barracuda
Command 700BZ, front view):

- A white rectangular plate held by FOUR corner screws.
- A central vertical lever slot with the lever (knurled knob on top) in it.
- A scale on the LEFT of the slot: F (forward) 6..1 above a centre line,
  R (reverse) 1..6 below it, with up/down arrows. Symmetric about zero.
- A black knurled knob on the RIGHT side, travelling in a curved (arc) slot.
  A small lock icon sits below the knob. The knob is the single adjustment.
- Max stitch 6 mm (confirmed from the 700BW product page).

**What to take from it (the UX target):** one knob, on the right side of the
plate, travelling a curved arc; a symmetric F/R scale in millimetres; four
peripheral fasteners; 6 mm maximum stitch. This is the experience the TuffSew
part must reproduce.

**What NOT to take from it:** any internal geometry. The CudaStitch's
regulating plate, pivot/capture arrangement, and cam profile are hidden
behind its cover. The TuffSew mounting (two mid-plate screws, see §4) also
differs from the Barracuda's four-corner pattern — do not assume the
CudaStitch plate bolts onto the TuffSew.

---

## 3. Reference 2 — the base TuffSew plate (photos 04, 05, 06)

These are Aaron's ruler photos of the machine's ORIGINAL plate (cast metal,
silver-grey), removed from the machine. This plate defines the mounting
interface the new part must fit.

**What the photos show:**

- A rectangular cast plate, roughly 84 × 65 mm (photo estimate ±2 mm).
- A central vertical CHANNEL with a raised U-shaped inner frame; inside it
  runs the central lever slot, ~9.5 mm wide.
- TWO OBLONG mounting slots, horizontal, one on each side of the channel at
  mid-height. These are the machine's two original mounting screws. Their
  pitch is **1.75 in = 44.45 mm** (MEASURED by Aaron — this corrected an
  earlier ~43 mm photo estimate; at 1.45 mm off, Ø5.5 clearance holes would
  have bound).
- FOUR circular corner marks: undrilled bosses, roughly a 50 × 52 mm
  rectangle (photo readings spread 41–53 mm with perspective — calipers
  needed). They are NOT drilled. Whether new screws go into these bosses or
  into the casting is an open question (see §8.3).
- The plate sits against a flat machine face (no recess visible).

**Identity note:** CONFIRMED by Aaron 2026-10-27 (photos 04/05 shown back
to him and validated): the loose silver plate with the steel ruler on it
is the **backside of the original TuffSew feed-regulator plate**. The
ruler photos are back views — the flat face pictured is the face that
sits against the machine. Aaron confirms from the plate that the machine
face is **flat, with no recesses** (see also §13.2). The Wednesday
machine check no longer needs to confirm this plate's identity.

**What to take from it:** the mounting interface (pitch, oblong slots,
slot width/length) and the footprint the new assembly must cover or
overhang knowingly. The current design's footprint is 88 × 110 mm — it
OVERHANGS the original 84 × 65 mm plate. Wednesday's machine-face flatness
check must cover the full 88 × 110 mm, not just the old plate footprint.

---

## 4. Reference 3 — the Sailrite EZ Set "upgrade" being replaced (photos 02, 03)

Sailrite EZ Set Stitch Length Plate, SKU 105511, currently installed on the
TuffSew. Sold for Sailrite Ultrafeed machines; adapted here.

**What the photos show:**

- Photo 02 (installed on a blue Ultrafeed LSZ): a tall (~2:1) black plate
  with a symmetric ±6 mm scale (6 mm marks at both ends, arrows pointing
  outward), a single central mounting screw visible, and TWO knurled
  thumbscrew stop posts on a vertical threaded rod — one above, one below —
  that the lever rests against. The lever is spring-loaded to rest against
  the upper (+6 mm) stop.
- Photo 03 (bare product shot): the same plate plus its hardware — threaded
  rod, star washers, nut. The central slot and the ±6 mm scale markings are
  visible on the plate face.

**Why it is being replaced:** two independent stop pins = two independent
adjustments. Forward and reverse lengths can drift apart; setting a matched
pair is fiddly. The rotating-plate design replaces both pins with one shaped
opening.

**Discrepancy to resolve Wednesday:** the installed Sailrite plate shows a
SINGLE central mounting screw, while the brief assumes the TuffSew has TWO
original mounting holes (confirmed by Aaron's 44.45 mm pitch measurement and
by the two oblong slots in photos 04–06). Reconcile on the machine: which
holes does the Sailrite plate actually use, and are both original holes free?

**Reliability of these photos:** layout and proportions only. No scale
reference, product shot is oblique — no absolute dimensions can be read from
them.

---

## 5. Reference 4 — the Singer 201 / 15 mechanism (photos 01, 08–14)

The Singer stitch-length regulator is the MECHANISM reference: the design to
imitate in architecture and derivation method — never by copying its profile.

**Parts (from the Central Michigan Sewing Supplies listing, photo 01,
SKU VO1862):** Simanco 45306 fixed indicator cover, 45308 regulating-plate
assembly, 45307 shaped regulating plate. The listing states fitment for
15-87, 15-88, 15-90, 15-91, 201, 201-2, 201K. The brief also cites the Singer
15-91 instruction manual (p. 20) and the Sailrite Ultrafeed guidebook
(p. 61) — see `brief/` for links.

**How the mechanism works (established from Aaron's photos + captions,
2026-10-27):**

- There is NO pivot pin. The regulating (aperture) plate is a flat disc
  CAPTURED between the fixed cover and a circular recess (depression) in
  the machine head. It rotates within that constrained depression about the
  plate centre.
- The silver knob's threaded stud passes through an ARC SLOT in the cover
  and is retained by a nut on the aperture plate (square nut + stud visible
  on the cloth in photo 11). Moving the knob along the arc slot rotates the
  aperture plate. Tightening the knob locks it by friction.
- The stitch lever passes through the cover's straight vertical slot AND
  through the shaped opening in the aperture plate. The opening's edge is a
  CAM: as the plate rotates, the edge moves the lever's permitted travel.
- The shaped opening is a WIDE opening with a stepped edge (photos 01, 11):
  effectively ONE working cam edge, because the Singer lever is spring-loaded
  against it. The TuffSew design needs TWO working walls (a forward stop AND
  a reverse stop in one opening), so its opening is a narrow uniform-width
  slot, not a copy of the Singer's wide opening.
- The cover carries the scale in STITCHES PER INCH (30 / 20 / 15 / 12 / 8 /
  7 / 6 visible in the photos) — NOT millimetres. Do not copy the numbers.
- On the Singer the knob sits in the LOWER-LEFT position and the lever DOWN
  is the LONGEST FORWARD stitch (photo 08). On the CudaStitch the knob is on
  the RIGHT, and Aaron expects the TuffSew to match the CudaStitch (knob on
  the right). For the TuffSew, Aaron's direction is: knob in the UPPER-RIGHT
  quadrant, CLOCKWISE rotation restricts (shortens) the stitch, and the
  aperture shape is the Singer's flipped over the horizontal axis.

**What the individual photos show (see §11 index for the full list):**

- 01: listing shot — regulating plate (left, shaped aperture + 3 holes) and
  cover (right: straight slot, arc slot, SPI scale). Cleanest view of both
  parts and their relative layout.
- 08: assembled on the machine, lever down (longest forward), knob
  lower-left. Establishes the Singer's lever convention and knob side.
- 09: aperture plate + cover held together, nut visible — how the two parts
  connect and disconnect.
- 10: both plates on cloth — knob hole in the lower-left quadrant of the
  aperture plate; Aaron's caption gives the mirror direction (upper-right,
  clockwise, flipped aperture).
- 11: aperture plate face-on — the wide stepped opening, two holes, the
  square retaining nut and lever stud on the cloth.
- 12: cover (arc slot + straight slot) beside the aperture plate, with the
  machine head's circular recess visible behind — the depression the plate
  rotates in.
- 13: both plates held in front of the machine, cover scale legible.
- 14: cover close-up — straight slot, arc slot, SPI scale (20 / 12).

**What to take from it:** the captured-plate architecture, the knob-through-
arc-slot drive, the nut retention, and the DERIVATION METHOD (below). What
NOT to take: the aperture profile shape (it encodes the Singer's own lever
arc and feed map), the SPI scale, the knob side, or any absolute dimension —
the Singer parts are a different size from the TuffSew's.

**Derivation method (the important transferable idea):** the aperture is a
cam profile computed from the machine's own measurements, not traced from a
photo. Measure the lever path (positions at 7+ settings, fit arc/spline) and
the sew-tested feed map (lever position vs sewn stitch length, forward and
reverse separately). Then: spine = lever centres inverse-rotated into the
plate frame at each setting; walls = spine offset by the lever radius along
the spine normal (the true envelope of the lever discs); end caps =
semicircles of the end discs (tangent to both walls, no cusps). Verify
numerically that every lever disc is contained/tangent before building.
The current model's `optimize.py` implements exactly this; replace its
`feed()` map and lever-path function with measured data and it regenerates
the aperture.

---

## 6. Dimensions

Status tags: MEASURED = Aaron's caliper/tape measurement. PHOTO EST = read
from ruler photos (±2 mm, perspective-affected). PROVISIONAL = assumed value
in the current model, to be replaced Wednesday. BRIEF = placeholder from the
original brief, superseded.

### 6.1 Machine interface

| Item | Value | Status |
|---|---|---|
| Mount-screw pitch | 1.75 in = 44.45 mm, horizontal, left/right of the vertical slot | MEASURED (2026-10-26) |
| Central slot length | 2.5 in = 63.5 mm | MEASURED (2026-10-26) |
| Central slot width | 9.5 mm | PHOTO EST (slot edges, two grounding passes agree) |
| Original plate size | ~84 × 65 mm | PHOTO EST ±2 mm |
| Corner bosses | ~50 × 52 mm rectangle, undrilled | PHOTO EST (spread 41–53 mm — calipers needed) |
| Mount holes | Ø5.5 clearance (assumed), counterbore Ø10 × 3.5 deep | PROVISIONAL |
| Machine-face flatness region to check | 88 × 110 mm (current design footprint) | To verify Wednesday |
| Head recess | None known — face assumed flat; base provides the capture pocket | To confirm Wednesday |
| Lever diameter at contact plane | Ø6 mm | PROVISIONAL |
| Lever swept path | Straight vertical (assumed) | PROVISIONAL — arc vs straight is make-or-break |
| Feed map | 4.5 mm lever travel per mm of stitch (27 mm at s=6) | PROVISIONAL — machine property, NOT derived from slot length |
| Max stitch | 6 mm | From Sailrite/CudaStitch class; confirm by sew test |
| Lever direction | Brief: up = forward, down = reverse, spring toward forward | CONTESTED — see §8.1 |
| Return spring | Arrangement/force unknown; Sailrite spring reuse unknown | To measure Wednesday |
| Max protrusion / envelope | Unknown (handwheel, casting, underside clearance) | To measure Wednesday |

### 6.2 Current model geometry (SolidCraft, `model/`)

| Item | Value |
|---|---|
| Architecture | Captured plate, NO pivot pin. Rotor Ø84 in a Ø84.5 rim pocket in the base, capped by the cover; rotates about the plate centre. |
| Rotor | Ø84 × 3 mm disc; envelope aperture (below); Ø5 knob-stud hole (tap M5) |
| Base | Ø88 × 5 mm disc + rim ring (Ø88 OD / Ø84.5 ID × 3 mm tall, z 5–8) + 16 × 14 mm ears top/bottom (ear centres y ±48) |
| Cover | Ø88 × 3 mm disc + ears; central slot 63.5 × 9.5; arc slot 6 mm wide, radius 18 mm, 5°..55° |
| Footprint | 88 × 110 mm |
| Stack (Z) | Base 0–5; rotor in pocket 5–8; cover 8–11; knob stud 5–12; knob grip 11–17 |
| Knob | Lofted grip Ø16 → Ø12 × 6 mm + Ø5 stud; lock radius 18 mm; rest angle 30° (zero at mid-arc); travel ±25° (50° total, 4.17°/mm); clockwise = shorter stitch |
| Scale | Symmetric 6..0..6 on the arc (Sailrite pattern), 2.5 mm numerals, F/R labels outside the numbers at the two ends |
| Aperture | True envelope slot, uniform 6 mm width; spine curvature radius 30.9 mm; max aperture radius 30 mm; rim wall 12 mm; branch separation exactly 6.0 mm; knob hole clears aperture by 5.7 mm |
| Mounts | Pitch 44.45 mm, Ø5.5 holes, Ø10 × 3.5 counterbores (heads below rotor plane); cover screws M3 into base ears (no casting drilling in this design) |

### 6.3 Brief placeholders (superseded — do not use)

The original brief's provisional table (envelope 86 × 104, pitch 50, disc
Ø70, lever slot 14 × 78, ellipse 14 × 60, lock radius 29) was placeholder
geometry. The photo measurements and Aaron's corrections supersede all of
it. The brief's OpenSCAD concept model (included in `brief/`) is a geometry
sketch only: rim-supported rotor + centred elliptical aperture, placeholder
lock, no nut retention, no clearance design. Do not build from it.

---

## 7. Current model — what exists and how to run it

Location in this zip: `model/`. Source of truth: `generate.py` (parameter
table + emitters) + `optimize.py` (clearance grid search + envelope
derivation). Running `generate.py` re-emits five SolidCraft JSON scripts
(`base.json`, `rotor.json`, `cover.json`, `knob.json`, `assembly.json`).
The JSON command list IS the feature tree (dimensioned sketches, parametric
features, separate parts, labeled features, grouped per part) — STEP cannot
carry a feature tree, so the deliverable format is these scripts PLUS STEP
exports. Native `.solidcraft` designs are also included.

**Tooling:** SolidCraft 0.24.0. The headless CLI used here was extracted
from the official Linux AppImage
(`~/workspace/solidcraft_dl/squashfs-root/usr/bin/solidcraft-cli` on the
originating machine — not included in this zip). Commands:

```bash
solidcraft-cli run <part>.json --out <part>.step --save <part>.solidcraft
solidcraft-cli run assembly.json --out assembly.step --save assembly.solidcraft  # run from model/, parts beside it
solidcraft-cli snapshot --in assembly.solidcraft --out x.png --view iso
solidcraft-cli snapshot drive_fwd.json --in assembly.solidcraft --out x.png --view iso  # driven state
```

If SolidCraft is unavailable, the STEP files are the portable fallback, but
they carry B-rep geometry only — the feature history is NOT recoverable
from STEP. Re-modeling parametrically (e.g. in CadQuery/Build123d, which
Aaron also uses) from the STEP + the dimension tables in §6 is the honest
fallback; do not claim a STEP import is parametric.

**Verification done on the current model (2026-10-27):**

- All four part scripts + assembly run clean; assembly solves with no
  conflicts. Volumes: base 29,961 / rotor 15,465 / cover 16,785 / knob
  1,044 mm³.
- Joint solve: base 0 dof, cover 0, rotor 1 dof, knob 1 dof (revolute
  about the plate centre line, ±25° limits). Driving to +25°/−25° puts the
  knob at (10.32, 14.74) / (17.93, 1.57) — exactly the two arc-slot ends;
  base and cover do not move.
- Envelope containment re-checked numerically: every lever disc
  (s = −6..+6) tangent to the aperture walls (min centre-to-wall 2.94 mm
  vs lever radius 3.0; shortfall is polyline chord error in the check, the
  model arcs are exact); spine curvature 30.9 mm; rim wall 12 mm.
- Snapshots in `model/`: `assembly_rest.png`, `assembly_fwd.png`,
  `assembly_rev.png`, `rotor_top.png` (crescent aperture + knob hole).

**Known SolidCraft quirks** (learned the hard way; in `model/README.md`):
disc diameters must be sketch dimensions, not parameter expressions; a
parameter must not be both `parameters.add`-ed and dimension-defined
(the `rim_id` pocket diameter lives only as a dimension); hole/fillet
features take no name — label via `timeline.rename` after creating all of a
type; `timeline.group` needs one contiguous run; face-sketch cuts default to
the outward normal; rim fillets must be ordered disc → fillet → aperture
cut; `eval` bbox is mesh-derived (rotor Y-min reads −40.87, disc is whole);
component designs cannot be script-exported (issue #886) — assembly scripts
are hand-authored.

---

## 8. Design history in brief (full record: `review/`)

1. **Brief + OpenSCAD concept (2026-10-26):** rim-supported rotating plate,
   centred elliptical aperture, placeholder lock. Review found the ellipse
   math sound for an ideal point lever but unverified for a real lever.
2. **GPT mock-up (photo 15):** right stack/lock concept (base → rotating
   plate → cover, knob on rotor through arc slot), but a made-up asymmetric
   aperture blob, no dimensions, inconsistent panels. Illustration only.
3. **Dimensioned concept drawings** (`superseded/`): base 80×84, rotor Ø70
   with 14×60 ellipse, rim-tang lock. Superseded by the Singer direction.
4. **Singer direction (2026-10-26):** round stack, offset pivot, shaped cam
   aperture from lever stops, scale on the arc. First SolidCraft build:
   pivot (−15,−10), 0–6 one-directional — then corrected to bidirectional
   ±25° after Aaron flagged the missing reverse range.
5. **Corrections folded (2026-10-26/27):** pitch 43→44.45 mm; slot
   60→63.5 mm; feed map decoupled from slot length (a coupling bug had
   stretched it and pushed the cam through the rim); base pivot bore added;
   cam tip cusp flaw flagged (sharp ~32° wedge, 2.62 mm to rim) and fixed by
   construction with semicircle end caps; scale numerals 3.5→2.5 mm (3.5 mm
   glyphs overlap and the deboss boolean fails); scale-fit check fixed to
   test every mark's actual position.
6. **Captured-plate correction (2026-10-27):** Aaron's Singer photos showed
   there is no pivot — the offset-pivot/pin model was deleted and rebuilt
   about the plate centre with the rim-pocket capture, knob upper-right,
   clockwise-restricts. This is the current model.

---

## 9. Open questions and Wednesday measurement checklist

### 9.1 Conflicts / decisions needing Aaron (do not guess)

1. **Lever-direction sign (CONTESTED).** Brief: up = forward, down =
   reverse. Singer photo 08: lever DOWN = longest FORWARD stitch. If the
   TuffSew follows the Singer, the feed map sign flips. The model carries
   this as one parameter (`FEED_SIGN` in `optimize.py`); the aperture
   mirrors on flip. Wednesday's F/R extreme lever positions settle it.
2. **Four-corner drilling.** Aaron said the CudaStitch-style design "will
   require extra drilled and tapped screws on the four corners." The
   current design sidesteps this (cover screws into base ears; no casting
   drilling). Confirm acceptable, or decide: screws into the original
   plate's corner bosses (casting untouched, original plate becomes the
   fixed base) vs into the casting itself (permanent).
3. **Knob fastening.** Current: M5 stud threaded into the rotor (tap M5),
   friction lock. Singer uses a nut on the aperture plate. Decide tap vs
   nut (a nut under the rotor needs pocket-floor clearance — not modeled).
4. **Recess or flat?** Confirm the TuffSew head face is flat with no
   recess the rotor could register in. If a recess exists, its dimensions
   may replace the printed rim pocket.
5. **Rotation hand / knob quadrant.** Confirm clockwise-restricts and
   upper-right knob against the real machine (currently per Aaron's
   2026-10-27 direction).

### 9.2 Wednesday measurements (Aaron measures after returning Wed night)

- Lever diameter at the contact plane.
- Zero-feed position.
- Lever positions at forward/reverse extremes (INCLUDING which direction
  is forward — see 9.1.1).
- Full 3D swept path: arc vs straight, height/depth and lateral change
  (make-or-break: an arced path re-shapes the spine/aperture).
- Feed map: lever position vs SEWN stitch length, forward and reverse
  separately, at multiple lengths, on project material (direction-dependent
  feed differences go here; one-time calibration).
- Mount holes: pitch (confirm 44.45), thread, counterbore room, screw
  lengths, head clearance below the rotor plane.
- Return-spring arrangement and force; whether the Sailrite spring is
  reusable.
- Max protrusion / envelope: handwheel, casting, underside clearance for
  any clamp/nut; knob access in all positions.
- Machine-face flatness over 88 × 110 mm.
- Original-plate identity confirmation; Sailrite mounting-hole
  reconciliation (§4 discrepancy); corner-boss positions/diameters.
- Loose silver plate identity (assumed: Sailrite/TuffSew plate).

### 9.3 When data lands

Replace `feed()` and the lever-path function in `optimize.py`, re-run the
optimizer (it rejects infeasible sets loudly — never silently fall back),
regenerate via `generate.py`, rebuild, re-verify (joints, drives,
containment), and re-check the aperture shape against the Singer photos'
handedness before calling it done.

---

## 10. Guidance for the next model

**Do:**

- Treat ALL photo-derived numbers as provisional until Aaron's calipers
  govern. Never make an exhaustive-negative claim about search coverage
  that cannot be backed (a standing lesson from this project: an early
  "checked Emmaline, nothing closer" claim was corrected by Aaron's own
  find the same week).
- Derive the aperture from measurements via the envelope method (§5).
  Keep the feed map decoupled from the slot length — the slot only bounds
  it.
- Keep the design parametric (JSON config / parameter table driving the
  model; separate bodies per material if multi-material printing is used).
  Aaron's stack: Bambu A1 + AMS, Bambu Studio; CadQuery/Build123d and
  SolidCraft are all live options — ask which lane the deliverable should
  be in before rebuilding in a new kernel.
- Design for the contact surfaces: the lever bears on the aperture walls
  repeatedly. Use metal inserts/pins or a hardened contact where repeated
  impact would damage print, and pick a robust print orientation. Consider
  wear, vibration loosening of the knob, and spring force in the lock.
- Validate in the order: unpowered fit → full-range travel → sew tests
  (forward + reverse, several settings, project material) → adjust the
  feed map/calibration once, from sewn results.
- Fold Aaron's corrections in the same turn, never debate them; verify
  numerically (containment, dof, drives) before calling a geometry sound.

**Do not:**

- Copy the Singer aperture profile visually, or the Singer SPI scale, or
  the Singer knob side. The profile encodes another machine's geometry.
- Present placeholder/provisional dimensions as a fitted part.
- Reintroduce a pivot pin through the plate centre — it would obstruct the
  lever at zero feed and contradicts the Singer mechanism. The capture is
  the rim pocket (or the head recess, if one exists).
- Drill the casting on assumption. The four-corner question (§9.1.2) is
  Aaron's call.
- Assume the lever path is straight/vertical, or that forward and reverse
  feed maps are identical. Both are Wednesday measurements.
- Claim a part is verified from a search result, a listing page, or a
  screenshot. Listing/marketing copy (e.g. the 700BW page) confirms almost
  nothing about mechanism detail.

---

## 11. Photo index

All photos were supplied by Aaron (WhatsApp), Oct 2026. Files in `photos/`
are the originals, renamed. The photos are no longer kept in the repo; this index records what each showed.
"Take" = what the next model should extract.
"Reliability" = how far the photo alone can be trusted.

| # | File | Date | Subject | Take | Reliability |
|---|---|---|---|---|---|
| 01 | `01_singer_201_listing_vo1862_cover_and_regulating_plate.jpg` | 2026-10-26 | Central Michigan Sewing Supplies listing VO1862: Singer cover (45306) + regulating plate (45308), fits 15-87/88/90/91, 201/201-2/201K | Both parts side by side: cover's straight + arc slots and SPI scale; plate's shaped aperture + 3 holes; relative layout | Listing photo; parts identity from the listing text, which Aaron supplied |
| 02 | `02_sailrite_ezset_installed_on_ultrafeed.jpg` | 2026-10-26 | Sailrite EZ Set (SKU 105511) installed on a blue Ultrafeed | Tall plate, ±6 mm scale, two stop posts, single central screw, spring-to-+6 behaviour | Proportions only; no absolute dims |
| 03 | `03_sailrite_ezset_product_shot.jpg` | 2026-10-26 | Sailrite EZ Set bare product + hardware (rod, washers, nut) | Plate layout, scale placement, hardware set | Proportions only; oblique view |
| 04 | `04_tuffsew_original_plate_ruler_vertical.jpg` | 2026-10-26 | Original TuffSew plate, ruler vertical | Length, channel, oblong mount slots, corner bosses | Photo estimates ±2 mm; perspective-affected |
| 05 | `05_tuffsew_original_plate_ruler_horizontal.jpg` | 2026-10-26 | Same plate, ruler horizontal | Width, mount-slot spacing, slot width | Photo estimates ±2 mm |
| 06 | `06_tuffsew_original_plate_no_ruler.jpg` | 2026-10-26 | Same plate, clear view, no ruler across the face | Channel + U-frame + bosses unobstructed; plate against the machine face | Layout only |
| 07 | `07_cudastitch_barracuda_700bz_front.jpg` | 2026-10-26 | Reliable Barracuda Command 700BZ with CudaStitch | NORTHSTAR UX: 4 corner screws, F/R scale, knob on the right in a curved slot, 6 mm max | Product shot; internals hidden — UX only |
| 08 | `08_singer201_assembled_lever_down_longest_forward.jpg` | 2026-10-27 | Singer 201 assembled, lever down, knob lower-left | Lever-down = longest forward (Singer convention); knob side on the Singer | Aaron's caption is the evidence; photo confirms it |
| 09 | `09_singer201_aperture_plate_and_cover_nut.jpg` | 2026-10-27 | Aperture plate + cover, nut connection | How the plates join/separate; nut retention of the knob stud | Direct observation |
| 10 | `10_singer201_plates_on_cloth_knob_lower_left.jpg` | 2026-10-27 | Both plates on cloth | Knob hole lower-left quadrant; Aaron's mirror direction (upper-right, clockwise, flipped aperture) | Caption + photo |
| 11 | `11_singer201_aperture_plate_face_square_nut_stud.jpg` | 2026-10-27 | Aperture plate face-on; square nut + lever stud on cloth | Wide stepped aperture (one working edge); knob fastening hardware | Direct observation; plate held rotated — orientation is not mounted orientation |
| 12 | `12_singer201_cover_and_plate_head_recess.jpg` | 2026-10-27 | Cover + aperture plate beside the machine head | Cover arc + straight slots; the circular head recess the plate rotates in | Direct observation of the recess |
| 13 | `13_singer201_plates_held_cover_scale.jpg` | 2026-10-27 | Both plates held in front of the machine | Cover scale legibility (SPI), plate/cover relationship | Direct observation |
| 14 | `14_singer201_cover_closeup.jpg` | 2026-10-27 | Cover close-up | Straight slot, arc slot, SPI scale (20/12) | Direct observation |
| 15 | `15_gpt_mockup_stack_concept_illustration_only.jpg` | 2026-10-26 | GPT-generated mock-up: "as seen on machine" + "under the cover" | Stack concept only (base → plate → cover, knob on arc slot). Aperture blob is a placeholder — NOT geometry | Illustration only; assessed 2026-10-26, right stack, wrong aperture |
| 16 | `16_superseded_render_0905_correction.jpg` | 2026-10-27 | CAD render sent with the 09:05 rotation correction | Record of the layout Aaron critiqued (knob/scale upper-left, shaped aperture) as lacking forward/reverse range. SUPERSEDED — do not build from it | Provenance unconfirmed; value is as a record of the corrected flaw |

Photos NOT included: Aaron's desk-feet photos and the BORA Centipede
screenshot sent the same week (unrelated threads), and the sewing-table /
webbing material (separate projects).

---

## 12. File map of this zip

```
HANDOFF.md                  This file.
brief/
  TuffSew_regulator_requirements_for_Muse.md   Aaron's original brief (2026-10-26),
                                               incl. reference links and the OpenSCAD concept model.
review/
  TuffSew_regulator_review.md                  Engineering review + dated correction history.
model/
  README.md, generate.py, optimize.py           Source of truth + run/change instructions.
  base.json, rotor.json, cover.json, knob.json, assembly.json
                                                SolidCraft scripts = feature tree.
  base.step, rotor.step, cover.step, knob.step, assembly.step
                                                STEP exports (geometry only).
  base.solidcraft, rotor.solidcraft, cover.solidcraft, knob.solidcraft, assembly.solidcraft
                                                Native SolidCraft designs.
  drive.json, drive_fwd.json, drive_rev.json    Joint drives to ±25°.
  assembly_rest.png, assembly_fwd.png, assembly_rev.png, rotor_top.png
                                                Verification snapshots.
photos/                     16 photos, see §11 index.
superseded/
  TuffSew_regulator_plan_views.png
  TuffSew_regulator_section_stack.png         Dimensioned concept drawings (offset-pivot /
                                               ellipse / rim-tang era). SUPERSEDED — history only.
```

**Reference links (from the brief):** Singer 15-91 manual
(https://ismacs.net/singer_sewing_machine_company/manuals/15-91.pdf, p. 20);
Sailrite Ultrafeed LS guidebook
(https://directus.sailrite.com/assets/649bb6b3-697d-4d80-8a7b-c13adf85adfa/Ultrafeed_LS_Guidebook.pdf,
p. 61); Necchi service manual
(https://www.supsew.com/download/Necchi/Necchi%20Service%20Manual.pdf,
pp. 56–59, rack-and-pinion benchmark — NOT the preferred approach).

---

## 13. Addendum — decisions confirmed 2026-10-27 (Aaron)

Folded into `model/` the same day; supersedes the open items in §9.1
where they conflict.

1. **Lever direction: up = forward, down = reverse.** Confirmed.
   `FEED_SIGN = +1`; the Singer's down=forward convention does not
   apply to the TuffSew. §9.1.1 closed.
2. **Mounting:** the back (base) plate bolts to the casting on the
   **two original screws only** (44.45 mm pitch). **Four M3 screws —
   two per ear, top and bottom — clamp the cover to the base** and
   sandwich the rotating (aperture) plate between them. No new holes
   in the casting. On the Singer the regulating plate sits in a recess
   in the casting under its cover; **the TuffSew has no recess, so the
   printed base's rim pocket serves as the recess.** §9.1.2 and §9.1.4
   closed (flat face confirmed; Wednesday still checks flatness over
   the full 88 × 110 mm footprint).
3. **Knob fastening (delegated, decided):** no tapped 3 mm rotor and
   no heat-set insert in it (too thin: pull-out, install warp, wall to
   the aperture). Final: **M5 flathead steel screw captured in the
   rotor** (countersink from below, head flush) + **printed knob with
   a captive M5 nut**; the current tapped-hole CAD is for the unpowered
   fit-check prototype only. §9.1.3 closed.
4. **Knob quadrant / hand:** follow the Barracuda CudaStitch — knob in
   the **upper right**, travelling a clockwise/downward arc (5°..55°,
   clockwise = shorter stitch). Already the model's layout. §9.1.5
   closed.

Model impact: ears widened 16 → 34 mm to carry two screws each
(x = ±10 mm, y = ±48 mm); regenerated and re-verified 2026-10-27 —
assembly solves with 4 bodies, volumes base 32,209 / rotor 15,465 /
cover 18,124 / knob 1,044 mm³, footprint unchanged at 88 × 110 mm.
Everything else in §9.2 (lever Ø, swept path, feed map, threads,
spring, envelope) still waits on Wednesday's calipers.
5. **Plate identity + flat face (Aaron, 2026-10-27, second confirmation):**
   the ruler photos 04/05 are the **backside of the original TuffSew
   feed-regulator plate** (validated from the photos shown back to
   Aaron). Its flat back matches a **flat machine face with no
   recesses** — the base-pocket-as-recess design (§13.2) stands, and
   the §9.2 identity-confirmation items are closed. Wednesday still
   measures the plate (boss positions/diameters, slot width by
   caliper) and the face flatness over 88 × 110 mm.

6. **Spring correction (Aaron, 2026-10-27):** neither the Singer 15/201
   nor the TuffSew has a spring-loaded feed lever (the Sailrite
   Ultrafeed in photos 02/03 does; that spring is not in this machine
   and Aaron does not plan to retrofit the Sailrite internal feed
   mechanism). Earlier "spring-loaded toward forward" wording in §1,
   §5 and the brief is superseded: the lever is moved by hand both
   ways and stays where it is put. Design impact: none to the current
   geometry — the aperture is already a narrow two-wall envelope slot
   tangent on both walls (the Singer's wide one-working-edge opening
   is the part that would have needed a spring). The lock knob now
   only has to hold against vibration, not spring force. Whether
   Sailrite sells the internal feed-arm/spring parts separately, and
   whether they would fit the TuffSew, is a separate research item —
   the plate design does not wait on it.

7. **Native SolidCraft rebuild (2026-10-27):** the model in `model/` was
   regenerated as native SolidCraft designs with Singer part names —
   **45306 Fixed Indicator Cover** (`cover.*`), **45307 Shaped
   Regulating Plate** (`rotor.*`), **TuffSew Base — Recess Substitute**
   (`base.*`, no Singer number), **Locking Thumb Knob** (`knob.*`) —
   every sketch dimensioned, every feature descriptively named, using
   extrude/join/cut, counterbore holes, a lofted knob grip, fillets,
   chamfers, and debossed scale text. Parts are separate bodies,
   assembled with rigid + ±25° revolute joints; STEP + STL exported per
   part for printing. Verified: 4 bodies, volumes 32,141 / 15,444 /
   18,056 / 1,022 mm³, envelope re-checked from Python (min
   lever-centre-to-wall 3.00 mm vs 3.0 mm lever radius). Built on the
   pre-Wednesday provisional numbers; the same scripts regenerate when
   measured values replace `feed()` and the lever path.

8. **V2 aperture rebuild (2026-10-27, same day — supersedes the v1
   crescent everywhere above):** Aaron rejected the v1 crescent from
   the renders ("will not allow all the way forward all the way
   back"), and the lever-pin rig proved him right (pin at reverse with
   the plate at the 6 mm setting: 84.8 mm³ = the whole pin in solid
   plate; the v1 "tangent at every setting" check had verified each
   stop at its own plate angle instead of both stops at one locked
   angle). V2: the knob sets magnitude 0–6 mm (plate ±30°, 10°/mm);
   the aperture is the lever-segment FAN swept by the lever disc — a
   wide bowtie opening with two cam branches, in the Singer 45307
   family — with a 0.75 mm fan overrun past 6 mm so the top stop sits
   on the branch, not the round cap. Knob moved outboard to R30
   (world arc 5–65°, ~¾-diameter sweep per Aaron's CudaStitch
   reading); scale is magnitude-only inside the arc, F/R moved to the
   lever-slot ends. Verified by `model/acceptance.py`: 16/16 cases
   (free at both stops + centre, blocked 1.5 mm beyond, m = 0/1/3/6,
   both directions) — log in `model/acceptance_results.txt`. Wed/Thu
   refit is unchanged in kind: replace `feed()`/`theta_of()`/lever
   path in `optimize.py`, re-run `generate.py`, re-run acceptance.

9. **Ear-height fix (2026-10-27, Aaron from the side render):** base
   clamp ears extruded only `base_t` (z 0–5) while the cover ears sit
   at z 8–11, leaving a 3 mm air gap the cover screws clamped across.
   Base ears now extrude `base_t + rotor_t` and land on the cover ears
   at z=8 (base volume 32,141 → 34,540 mm³). Assembly manipulation and
   where sketches live are answered in `model/README.md` (assembly =
   linked components driven by its joints; sketches/parameters are
   edited in the individual part designs, or headlessly via
   `generate.py` + `solidcraft-cli`).

10. **V3 (2026-10-27 late): bar-swept aperture, lever arm, Cuda sweep.**
    Aaron's close views of the v2 build showed the Ø6-pin aperture
    clipping the real flat feed bar at 0/1 mm and pinching the centre
    (the "white nubs" in the slot — filed-flush rule adopted: centre
    opening wider than the 9.5 mm cover slot). V3 sweeps the fan by
    the bar itself (7.1 × 6 mm rectangle, tilt through the slab
    included, tilt per setting), plate rotation widened to 80° total
    (13.3°/mm) with the knob arc on the right at R30 (−45..+35°),
    matching Aaron's CudaStitch close-up (photo estimate ~80–90°
    sweep, ~0.4× plate-width radius, perspective-limited). A
    parametric lever arm (pivot 2 in behind the base, 12.5 + 12.5 mm
    beyond the cover face, knob modelled on Aaron's knurled-knob
    photo) rides in the assembly on its own swing joint, with a
    contact set (ships disabled — enabling makes scripted drives pay
    a sweep budget; enable it in the app for physical stops).
    Two rig bugs were caught and fixed on the way: lever angle is
    atan(y/dz), not asin (asin overdrives the bar 3.6 mm at the
    plate), and the 352-point corner-forced boundary both scalloped
    the walls and took >2 min to rebuild (now 120 smoothed radial
    points, ~7 s). Acceptance: `model/acceptance_results.txt`,
    16/16 with the pivoting bar.

11. **#8-32 knob screw (Aaron 2026-10-28, spec sheet supplied):** the
    45307 plate's round hole is now a #8-32 flat head seat on the BACK
    face — 82° countersink, mouth Ø8.20, depth 2.56 (head 2.31 +
    0.25 recess so the head cannot rub the pocket floor), #29 tap
    drill Ø3.45 through the remaining 0.44 mm (tap after printing;
    thin engagement is flagged in the model README — head seat +
    knob nut carry the load). The knob bore is also Ø3.45 to tap
    onto the screw; the screw (#8-32 × 3/8, head Ø7.92, shank Ø4.17)
    is modelled as hardware in the assembly. Open question left with
    Aaron: tapped printed knob (as modelled) vs captive steel nut.

12. **Base fasteners (Aaron 2026-10-28):** casting mounts changed from
    counterbores to **10-32 flat head countersinks** (B18.6.3 head
    Ø0.362"/H0.116", 82°, mouth Ø9.9 → head 0.41 below the pocket
    floor, clear of the rotor; M5 alternative noted in the model
    README — mouth 10.2 at 90°). Wing clamps changed from M3 in
    plastic to **#8-32 round head screws (front) into glue-in #8-32
    hex nuts recessed in the back of the base wings** (hex 9.0 AF ×
    4.2 deep, flush with the back plane; suggested screw #8-32 ×
    7/16"). Casting thread (10-32 vs M5) and depth are Wednesday
    measurements.


### §13.13 Rod lever, capsule aperture, appearances, two-colour numerals (2026-10-28)

- Aaron: the feed lever is **6 mm round, not square**. `leverarm.*` is
  now a Ø6 rod (grip unchanged); aperture half-width follows the rod.
- First rod acceptance **failed at m=0** (no contact at ±3.5 mm): the
  v3 aperture swept the flat bar's rectangle, whose corners had been
  doing the zero pinching, and the smooth rod rode to ~±5 mm. The
  sweep in `aperture_points()` is now the rod's true ellipse-swept
  (capsule) footprint; acceptance re-run **16/16 ALL PASS**, zero bite
  0.52 mm³ at ±3.5 (was 0.97 with the bar).
- Appearances set in the assembly (cosmetic): base + 45306 cover
  **brass**, 45307 plate + #8 screw **stainless**, locking knob
  **anodized black**, lever rod **copper** with **stainless** grip,
  numerals **red**. This replaced the brief translucent-base experiment
  (base opaque again; rotor visibility is through the cover slots).
- Two-colour printing: numerals/F-R are a separate body set
  (`numbers.*`, nine glyph bodies, flush 0.3 mm plugs in the cover
  deboss, glyph table shared with the deboss). `assembly.3mf` carries
  per-body display colours for Bambu Studio filament mapping; or load
  `cover.stl` + `numbers.stl` as one object (shared origin).


### §13.14 Oblong mount slots; pocket display artifact fixed (2026-10-28)

- Aaron: stock TuffSew / Sailrite base plates have **oblong mount
  holes**. Base casting mounts are now slotted countersunk holes:
  Ø5.1 clearance extended **⅛" (3.175 mm) each side of nominal centre**
  along the pitch line (`mount_slot_extend`), 82° seat tapered along
  the slot (mouth 9.9 at pocket floor → 5.1 throat at 2.76 mm depth),
  head still 0.41 mm below the pocket floor anywhere along the slot.
  Implementation: slot through-cut + per-mount tapered slot extrusion
  (a stadium loft boolean failed in-tree; tapered extrude seats the
  same). Base volume 34,589 → 33,235 mm³.
- The "recess not showing" report: geometry was always correct
  (volume, sections at z=2.5/3.5/6.5, STL point tests), but the pocket
  floor face — inherited from the early disc cut, before rim/pocket —
  rendered filled in shaded view (app + CLI). Recut order fixed it:
  mount slots, seats, then lever slot are now cut after the pocket.
  In Aaron's screenshot the blue overlay was the joint axes, and the
  45307 component was hidden (eye slashed) — not a covering body.


### §13.15 Clamp-wing corner radii (2026-10-28)

- Aaron: cover disc is radiused except the rectangular clamp wings.
  `ear_corner_r` = 5 mm fillets on all four wing end corners of BOTH
  the 45306 cover and the base wings beneath (matching silhouettes in
  the stack). Base volume and cover volume drop slightly; no functional
  dimensions change (screw holes, clamp lands untouched).


### §13.16 Tangent-arc clamp wings (2026-10-28, Aaron's sketch fix)

- The wing/disc junction sharp edges (and the earlier corner radii)
  are now done IN THE SKETCH, per Aaron: `ear_profiles()` in
  generate.py draws each wing outline as top edge -> outer corner
  arc (ear_corner_r 5) -> straight side -> shoulder arc
  (wing_arc_r 8) tangent to the side and tangent to the D88 disc ->
  chord inside the disc -> mirrored arcs. Curves are chained by
  point references so the loops close topologically.
- Disc + wings are ONE sketch and ONE extrusion per part (the
  kernel cannot union curved faces meeting at a tangency, and
  refused every solid fillet on the boolean junction edge:
  rectangle ears, embedded rectangles, R2-R4 blends all failed;
  the sketch outline has no junction edge to fillet).
- Base blank now extrudes to full stack height (base_t+rotor_t);
  the pocket cut still forms floor/rim. Volumes: base 33,144 /
  cover 17,599 mm3. All solid ear fillets removed.


### §13.17 Deeper, proud lettering + F/R divider (2026-10-29)

- Aaron: flush 0.3 mm glyphs lost the numerals in the slicer (F/R
  survived). Glyphs now: `letter_depth` 0.6 deboss (3 layers @0.2),
  `letter_proud` 0.3 above the face; inlay bodies z 2.4..3.3 in cover
  coordinates. Print the cover FACE-UP so colour spans the top layers.
- Added the F/R zero dividing line from Aaron's reference photo: a
  25 x 1.2 mm bar (`divider_w/h`) at y=0 left of the lever slot, in
  both the cover deboss and the numerals inlay (body 10 of 10).
  `cover_print_single.3mf` regenerated (10 parts, colours attached).


### §13.18 First caliper measurements; #6-40 counterbores (2026-10-31)

Measured by Aaron: face 3.75" x 7"; casting opening 2.75" x 0.75"
starting 2.3875" up the face, plus a 1.25" circular enlargement
centred over it; opening horizontally centred (1.5 + 0.75 + 1.5);
mount holes #6-40 at 1.75" CtC centred on the opening; screws #6-40
UNF x 1/4", flat untapered heads 5/16" wide; lever O0.225" (5.715 mm)
moving over the full 2.75" opening, sitting ~0.19 mm off-centre
(clearances 0.275"/0.29" - inside the aperture's print clearance, no
model offset taken). Model changes: lever_d 6.0 -> 5.715 (aperture
regenerated, acceptance re-run); mount clearance -> O3.9; 82 deg
countersink seats -> flat oblong counterbores O8.8 x 3.8 deep
(head below pocket floor, ~5 mm thread protrusion past the back vs
the 1/8" minimum). Base fits the face: D88 on 95.25 wide (~3.6/side).
Still open: lever extremes + pivot depth + path offsets (Tier 1
items 3-6), thread depth, sew-test feed maps (Tier 3).


### §13.19 Rocker mechanism measured; aperture on true pivot (2026-10-31)

Aaron's mechanism briefing + Sailrite photos: lever is a FULLY
THREADED rod screwed into a rocker; pivot bore 2" above the opening
bottom (PIVOT_Y +15.875 above the screw line), 1.75" behind the
casting face (PIVOT_DEPTH 44.45); rod attach 1.3875" from opening
bottom (~0.61" below pivot, ATTACH_DEPTH ~38.1 est). Legacy plate
ramp = this eccentricity. Model: optimize.py solves rod height/tilt
vs rocker angle (lever_phi_for_y); aperture capsule now has
PER-END pads (forward tilt 29.7 deg vs reverse 26.6 deg at +-27 mm -
a symmetric pad left the m=6 reverse stop open); aperture_clear
0.5 -> 0.35 (rocker tilts exceed the old pivot estimate). Lever arm
rebuilt: rod z -38.1..+26, joint at the true pivot, knob to measured
dims (1/2" barrel x 11/16, 1/16 taper, 1/4 neck; single-loft and
loft-join attempts failed - knob is neck extrude + tapered extrude
with a deliberate 0.05 mm taper overshoot: exact O12.7-to-O12.7
coincident cylinders panic the kernel union). Acceptance 16/16 ALL
PASS; zero first contact +4.0/-3.75 mm travel (rocker asymmetry,
~0.06 mm stitch at the null). STILL OPEN: rod thread pitch/TPI
(0.225" major is not 1/4-20), rod total length + rocker engagement
(our 11 mm stack vs 0.5" reverse protrusion is tight), lever heights
at F/zero/R vs the screw line, sew-test feed maps, whether the knob
jam-locks against the plate.


### §13.20 Fit-check adjustments (2026-10-31, from Aaron's first print)

Slot 2.5" -> 2.75" (casting opening) with SQUARED ends, flaring
toward the front (SLOT_FLARE 0.75/mm of stack, ~53 deg end walls,
continuous base->cover); base floor 5 -> 3.175 (1/8"); nut recesses
get conical roofs (tapered hex to the screw hole; NOTE kernel order
quirk: cone must come AFTER the pocket cut or the pocket boolean is
rejected as "implausible volume"); rotor 3 -> 2.25 with the #8 seat
as a through-cone (head sinks ~0.16 below the back face); pocket =
rotor + 0.5 spin clearance (base stack now 5.93, full 8.93).
KNOB COLLISION found by acceptance: at full reverse the knob arcs
back (pivot 44 mm behind face) and plowed through cover+rotor
(62 mm3) at its stock thread position - knob moved out (rear at
z=25.5, rod tip 34): Aaron must thread the rod OUT ~8-10 mm vs
stock and confirm >= ~8 mm engagement remains in the rocker.
Aperture clear 0.5 -> 0.35 -> 0.25 across the day (stops kept going
soft as tilts/stacks were corrected). Acceptance 16/16 ALL PASS.
Check on Aaron's printed v1 base: hex recess across-flats (model
used circumscribed radius 4.5 - verify it measures ~9.0 AF, not 7.8).


### §13.21 Wing hardware #8-32 -> #4-40 (2026-11-01)

Aaron bought #4-40 screws+nuts (brass hex, B18.2.2: AF 6.35 max,
height 2.49 max). Model: nut_recess AF 6.65 x 2.8 deep (was 9.0 x
4.2), wing/cover holes O4.31 -> O3.1, cone roof taper now -29.6 deg
(gentler, shallower recess), joint renamed 4x #4-40. Suggested
screw #4-40 x 3/8". Rotor #8-32 knob screw unchanged. Kernel note
settled the same day: sketch.polygon.circumscribed radius is the
APOTHEM (AF = 2 x radius), so recess AFs were always as intended.


### §13.22 Counterbore depth fix (2026-11-01)

Aaron caught it: mount_cbore_depth 3.8 dated from the 5 mm base
floor (1.2 mm web); at the 1/8 in (3.175) floor it punched through
the back and swallowed the narrow #6 shaft slot. Now 2.6 mm:
0.58 mm web, heads <= 2.6 tall seat below the pocket floor (flat /
pan / cheese; NOT socket heads at 3.5), 1/4 in screw engagement
~3.5-5.8 mm past the back either length convention. Verified by
back-view snapshot (narrow stadiums only) and a z=1.0 section
(step visible). Acceptance 16/16 from the same session was run on
the pre-fix base; the counterbore is outside the rotor/lever rig's
contact geometry, so it stands.

### §13.23 Chunky numerals for the 0.4 mm nozzle (2026-11-21)

Aaron's slice (0.4 nozzle, 0.20mm Strength, ~2 h set) showed the
gold numerals fragmenting while the 0.2 nozzle printed them fine
at ~10 h. Measured from the meshes: the 3.4 mm Liberation Sans
regular digits have a ~0.45 mm stroke - exactly one 0.4 nozzle line
width - and Bambu slices them as hollow single-line outlines. The
built-in Liberation Sans has NO bold face (kernel refuses); Arial
Bold is installed on Aaron's Mac. At 5.0 mm Arial Bold measures
~0.93 mm stroke (two full lines), but upright digits at that size
touch neighbours and merge into one extruded body (clean only to
~3.8 mm upright, 0.70 mm stroke). Solution: digits ROTATED so each
glyph top points radially outward toward its tick (baseline along
the tangent), F/R upright, all Arial Bold 5.0; centres stay on the
17 mm arc, glyph boxes stay clear of the tick slots (~0.65 mm).
letter_proud 0.3 -> 0.4 (exactly two 0.2 layers; 0.3 was a half
layer the slicer rounds). Verified by slicing digit coupons and
then cover_print_single.3mf in Bambu Studio CLI (P1S 0.4 machine,
0.20mm Strength process): old = hollow outlines, new top layers
(z 3.2/3.4) = solid filled glyphs; cover slices in ~32 min in that
profile. numbers bodies: still 10 separate, named as before.
Exports refreshed: numbers.step/.stl, cover.step/.stl,
cover_print.3mf, cover_print_single.3mf.

### §13.24 Kernel edge-break regression blocks assembly rebuild (2026-11-21)

solidcraft-cli was rebuilt 2026-11-03 (0.40.0-rc.1) and now refuses
the rim fillet / underside chamfer on BOTH cover and base: the
picked edges' tangent chain runs through the tangent-arc wing
shoulders (junction at (18.1,-41.5)) and SMLib fails with
tangent_chain on, off, fit=reduce/taper, corner=g2, radii to 0.2,
and chamfer - reproduced on a bare disc+wings blank, so it is not
the glyph change. Cover: the two edge-break features are removed
in generate.py (comment marks how to restore them); the cover
prints fine without a 1 mm top edge break. Base: left untouched -
its 2026-11-01 built files stand - but assembly.json now fails at
insert_design because base.solidcraft re-evaluates with a failing
fillet, so assembly.step/.stl/.3mf are STALE as of the §13.23
glyph change (reference only; print files are current). Restore
the base+cover edge breaks and rebuild the assembly when the
kernel fillet is fixed.

### §13.25 SolidCraft 0.46: edge breaks restored, assembly current (2026-11-21)

Aaron pulled solidcraft main (0.46.0); solidcraft-cli rebuilt from
source (cargo build --release --bin solidcraft-cli, ~5 min) and now
reports 0.46.0. The §13.24 regression is mostly fixed: the bare
blank fillets again, and the cover's R1.0 rim fillet builds. Two
adjustments were still needed and are now the design values:
underside chamfers 0.8 -> 0.6 on cover AND base (at 0.8 the chamfer
blend meets the top fillet at the wing shoulders and SMLib cannot
intersect the two blend surfaces), and base rim fillet 1.0 -> 0.8
(base_rim_fillet; at 1.0 the base fillet's result is not a closed
solid). Cover fillet stays R1.0. All seven parts plus cover_print
rebuilt under 0.46, cover_print_single.3mf refreshed, assembly
rebuilt and re-wrapped (assembly.step/.stl/.3mf current again),
acceptance re-run: 16/16 ALL PASS. §13.24's staleness warning is
resolved.
