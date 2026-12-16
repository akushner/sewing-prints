# TuffSew Stitch-Length Regulator — SolidCraft Model

Singer-like replacement regulator plate for the TuffSew Deluxe Super walking-foot
machine. Captured-plate mechanism (no pivot pin): the regulating plate sits in a rim
pocket in the base and is capped by the cover, rotating about the plate centre.
The knob's screw passes through the cover's arc slot and drives the plate,
so moving the knob rotates the plate. The knob sits in the upper-right quadrant
(like the CudaStitch, not the Singer's lower-left) and rotates clockwise/downward to
restrict the stitch length. The aperture shape follows the Singer's derivation
method (not its profile), flipped over the horizontal axis: a true-envelope slot
**v2 aperture (2026-10-27, replaces the v1 crescent — see below):** the knob
sets a stitch *magnitude* 0–6 mm and the lever chooses direction by hand
(up = forward, down = reverse; the TuffSew lever is **not spring-loaded** —
Aaron 2026-10-27: neither the Singer 15/201 nor the TuffSew has a spring-loaded
feed lever). At the locked plate angle for magnitude m the lever travels the
full segment between the two cam branches and is stopped beyond both ends.
The aperture is that segment fan swept by the lever disc: a wide bowtie
opening in the same family as the Singer 45307 plate's wide shaped opening,
derived from this machine's numbers, not traced from the Singer. The v1
narrow crescent (stops stitched together each at its own plate angle) could
not pass the lever from forward to reverse at any locked setting — Aaron
spotted it from the renders, and the lever-pin rig proved it (84.8 mm³ =
the whole pin buried in the plate). Do not print a v1 rotor.

**Part names (Singer Simanco numbers, listing VO1862 / photo 01):**

| This design | Singer name | File |
|---|---|---|
| Fixed indicator cover (carries the mm scale) | **45306 Fixed Indicator Cover** | `cover.*` |
| Rotating shaped aperture plate | **45307 Shaped Regulating Plate** | `rotor.*` |
| Printed base with capture pocket (stands in for the Singer casting's recess; no Singer number) | **TuffSew Base — Recess Substitute** | `base.*` |
| Lock knob (Singer thumb-screw analogue) | **Locking Thumb Knob** | `knob.*` |
| Assembly of the above (extends the Singer's 45308 assembly with the TuffSew base + knob) | TuffSew Regulating-Plate Assembly (cf. Singer **45308**) | `assembly.*` |

File names stay short so the assembly's relative references hold; the Singer
names are on the components, bodies, timeline groups and every feature inside
the native designs, where they read as a build recipe.

**Build assumptions (question form timed out 2026-10-27, defaults chosen):**
Singer names inside the designs with short file names; **PETG** clearances
(0.25 mm/side plate slip fit, Ø5.5 mount clearance — say the word to change
for PLA or nylon); exports **STEP + STL per part** for Bambu Studio.

## What is here

| File | What it is |
|---|---|
| `generate.py` | Source of truth. Parameter table + cam optimizer output + emitters for all scripts. Edit here, re-run, and every script regenerates. |
| `optimize.py` | Grid search that found the lock/travel/rotor set with all clearances satisfied, about the plate centre. Re-run after Wednesday's measurements change the inputs. |
| `base.json`, `rotor.json`, `cover.json`, `knob.json` | SolidCraft scripts. The command list **is** the feature tree: a `parameters.add` dimension table per part, dimensioned sketches (disc/pocket/knob diameters dimension-driven), extrude new/join/cut, counterbore holes, a lofted knob grip, fillets **and chamfers**, debossed scale text — every feature descriptively named (see below) and gathered into one named timeline group per part. |
| `assembly.json` | Separate components (base / 45307 plate / 45306 cover / knob) + joints: cover rigid to base (4× M3 clamp), knob rigid to plate (the screw), plate revolute about the plate centre in the base pocket with ±25° limits. Open it to assemble/drive; print from the individual parts. |
| `*.step`, `*.solidcraft` | Exported STEP (AP242) and native SolidCraft designs for each part and the assembly. |
| `*.stl` | Per-part (and assembly) STL for Bambu Studio slicing. |
| `assembly_rest.png`, `assembly_fwd.png`, `assembly_rev.png`, `rotor_top.png` | Snapshots: assembly at zero, driven to +25° (forward max) and −25° (reverse max), rotor top view showing the envelope cam aperture. |
| `drive.json`, `drive_fwd.json`, `drive_rev.json` | One-command joint drives to +25° (drive.json and drive_fwd.json) and −25° (drive_rev.json), used for the extreme snapshots. |

## Geometry (all provisional until Wednesday's calipers)

- **No pivot pin.** The rotor is captured radially by the base's rim pocket
  (Ø84.5 pocket, Ø84 rotor, 0.25 mm/side slip fit) and axially by the
  cover sandwich. It rotates about the **plate centre (0, 0)**. The
  earlier offset-pivot design (pivot at (−15, −10), pin through base and
  rotor, revolute joint about the pin) is deleted: Aaron's Singer 201
  photos (2026-10-27) show the real mechanism has no pivot — the plate
  is captured in a recess in the Singer's casting and the knob drives
  it. **The TuffSew head is confirmed flat with no recess (Aaron,
  2026-10-27)**, so the printed base provides the capture pocket the
  Singer gets from its casting. The base bolts to the casting on the
  two original screws (44.45 mm pitch); **four M3 screws — two per ear,
  top and bottom, at x = ±10 mm, y = ±48 mm — clamp the cover to the
  base only** and sandwich the rotor. No new holes in the casting.
- **Knob (v3)**: lock radius **30 mm**, knob world arc **−45°..+35°**
  on the right side (plate travel ±40°, **80° total, 13.3° per mm**),
  following Aaron's CudaStitch reading (photo estimate: ~80–90° of
  sweep at ~0.4× plate width radius; perspective-limited). Clockwise/
  downward travel = shorter stitch. The scale inside the arc reads
  magnitude **0..6 mm**; F/R label the lever-slot ends.
- **Feed lever (show/test, not printed)**: **Ø6 round rod** (Aaron
  2026-10-28; earlier models used a flat bar ¾ of the slot width),
  pivoting 50.8 mm (2 in) behind the base, 12.5 mm of
  exposed rod + 12.5 mm grip beyond the cover face (25 mm total,
  Aaron). Grip after his knob close-up: collar, tapered barrel, top
  recess (smooth — true knurling is hundreds of tiny cuts). It is a
  separate component on its own swing joint, so it can be driven
  against the plate; a disabled-by-default contact set
  (`Contact - Lever stops on 45307 aperture walls`) makes app drives
  stop on the walls when enabled. Parameters in `optimize.py` P.
- **Rotor** Ø84 × 3 mm; **cover/base** Ø88 with 16 × 14 mm ears; **footprint 88 × 110 mm**.
- **Stack (Z)**: base 0–5, rim pocket 5–8 (rotor sits in it, 5–8), cover
  8–11, knob stud 5–12, grip 11–17.
- **Lever** assumed Ø6, straight vertical path, linear feed map L(s) = 4.5·s
  (signed: +s forward/up, −s reverse/down).
- **Lever direction CONFIRMED (Aaron, 2026-10-27): up = forward, down =
  reverse.** `FEED_SIGN = 1` in `optimize.py` is correct for the TuffSew;
  the Singer's down=forward convention does not carry over. Wednesday's
  sew test is a confirmation, not an open question — do not flip without
  sewn evidence to the contrary.
- **Cam aperture**: the TRUE ENVELOPE of the lever discs about the plate
  centre — the lever-centre spine in rotor coordinates, offset by the
  lever radius along the spine normal. The pin is tangent to both walls
  at every setting, both directions, with no play and no interference.
  End caps are semicircles of the end discs (the pin's own circles),
  meeting the walls tangentially: no cusps, no fragile tips. The slot
  passes through the plate centre (zero feed is the centre of the
  straight slot). Spine curvature radius 30.9 mm (lever radius 3 mm),
  so the envelope is nowhere near folding. Max aperture radius 30 mm,
  rim wall 12 mm.
- **Scale**: symmetric 6..0..6 on the arc (Sailrite pattern), 2.5 mm
  numerals, F/R labels outside the numbers at the two ends. (3.5 mm
  numerals overlap at 13 marks in 50° of arc and the deboss boolean
  fails; 2.5 mm clears.)
- **Casting mounts** (MEASURED 2026-10-31): pitch **1.75" (44.45 mm)**
  between **#6-40** threaded casting holes, centred on the casting
  opening (2.75" x 0.75", horizontally centred on the 3.75" x 7" face:
  1.5" + 0.75" + 1.5"). Screws are #6-40 UNF x 1/4" with **flat,
  untapered 5/16" (7.94 mm) heads - so NO countersink**: the base has
  **oblong counterbored slots**: O3.9 clearance slotted
  `mount_slot_extend` (1/8") each side of nominal along the pitch
  line, flat counterbore O8.8 x **2.6 mm deep** from the pocket floor
  (`mount_cbore_d/depth`; was 3.8 at the old 5 mm floor - at the
  1/8 in floor that punched through the back, Aaron caught it
  2026-11-01). 2.6 seats flat/pan/cheese heads (<= 2.6 tall; a 3.5 mm
  socket head would stand proud - don't use one) below
  the pocket floor (the 45307 plate slides over it), leaves a 1.2 mm
  web under the head, and a 1/4" screw protrudes ~5 mm past the back
  - double Aaron's 1/8" minimum thread engagement. The earlier
  10-32/82 deg countersink design is superseded (the casting holes
  were not 10-32). #6-40 in socket/button head (Home Depot search
  shows M6, which is NOT this) - order by "6-40 UNF" online; button
  head (1.75 tall) or socket head (3.5 tall) both fit the bore.
- **Wing clamp screws** (updated 2026-11-01): **#4-40 screws from the
  front into glue-in #4-40 brass hex nuts in the back of the base
  wings** (Aaron bought #4-40, Bolt Depot 2536, ASME B18.2.2: AF
  1/4" = 6.35 max, height 3/32" = 2.49 max; the earlier #8-32 spec is
  superseded). Cover and base-wing holes O3.1 (major 2.845 + close
  clearance). Wing recesses: hex AF 6.65, depth 2.8, with **conical
  roofs** tapering to the screw hole (support-free printing; the
  shallower #4 recess makes the cone a gentle ~30 deg from vertical).
  Glue nuts flush with the back plane or the base rocks on them.
  Suggested screw: **#4-40 x 3/8"** (cover 3 + wing roof 3.1 + nut
  2.5 ~ 8.6 mm; 3/8" = 9.5 leaves a thread proud into the recess,
  harmless). The rotor's #8-32 knob screw is unchanged.
- **Feed map** (provisional): 4.5 mm lever travel per mm of stitch (27 mm at
  s=6). This is a property of the machine's feed mechanism, NOT of the slot —
  the slot only bounds it (27 + 3 mm lever radius = 30 mm fits the 31.75 mm
  half-slot with 1.75 mm to spare). An earlier version wrongly tied the feed
  map to the slot length; that coupling is removed.
- **Knob fastening (updated 2026-10-28, Aaron's #8-32 spec):** a
  **#8-32 × 3/8 flat head screw** (ASME B18.6.3, from Aaron's spec
  sheet) stands in the 45307 plate: 82° countersink on the **back
  face** (`Cut - Countersink for #8-32 flat head, back face, head
  recessed (loft)` between dimensioned Ø8.20 / Ø3.75 circles),
  depth 2.56 mm = head height 2.31 (0.091") + **0.25 mm recess**, so
  the seated head face sits 0.25 mm above the plate's back sliding
  surface and cannot rub the pocket floor; shaft up through the
  45306 arc slot; the Locking Thumb Knob taps onto it. Rotor hole is
  the **#29 tap drill Ø3.45** (0.136") — printed plain, Aaron taps
  #8-32 after printing. Screw spec used throughout: shank/thread
  major Ø4.17 (0.164"), head Ø7.92 (0.312"), countersink mouth
  Ø8.20 (≈ flush diameter 0.322"), tap drill Ø3.45 (#29 for #8-32;
  #25 Ø3.80 would be #8-36), close clearance Ø4.31 (#18) where a
  clearance hole is needed. **Engagement warning:** in the 3 mm
  plate the countersink leaves only 0.44 mm of straight tap wall
  (under one 32-TPI pitch) — the head seat locates the screw and
  the knob (Ø3.45 bore through its 6 mm grip, ~7 threads) does the
  clamping; treat the rotor tap as anti-rotation, and use a drop of
  threadlocker on assembly. The screw itself is modelled as
  hardware (`screw.*`, head loft + shank, threads not modelled) and
  sits in the assembly on a rigid joint so the seat can be seen.
- **Knob fastening (2026-10-27 decision, superseded by the above):**
  the final part does not tap the 3 mm printed rotor and does not use a
  heat-set insert in it — 3 mm is too thin for a durable M5 insert
  (pull-out strength is low, install heat warps the disc, and the
  insert OD eats into the 5.7 mm wall between the knob hole and the
  aperture). Final hardware: an **M5 flathead steel screw captured in
  the rotor** (90° countersink from below, head flush with the rotor
  underside so it clears the pocket floor), shaft up through the
  cover's arc slot, and a **printed knob grip with a captive M5 nut**
  (hex pocket) on top; tightening the knob clamps the cover by friction,
  as on the Singer. No plastic threads carry the clamp load, and the
  rotor stays a cheap replaceable wear part. The current CAD still
  emits a plain Ø5 hole and a printed stud: tap the hole M5 for the
  unpowered fit-check prototype; the countersink + hex-pocket knob
  change lands with the post-Wednesday rebuild, when rotor thickness
  is final. A boss with a brass insert remains the fallback if the
  rotor is thickened to ≥6 mm around the knob hole.

## Feature tree (what you will see in the SolidCraft timeline)

Every sketch and feature is named for what it does, so the list reads as
the build recipe. Techniques: **dimensioned sketches** drive all disc,
pocket and knob diameters; **extrude** (new/join/cut) builds and cuts;
**loft** tapers the knob grip; **hole** (counterbore) makes the casting
mounts; **fillet** breaks the top rims; **chamfer** breaks the underside
edges; **emboss (deboss)** sinks the scale numerals.

- **TuffSew Base — Recess Substitute** (`base.json`, 48 commands):
  `Sketch - Base disc outline (dimensioned D88)` → `Base disc - main plate
  blank (extrude)`; `Sketch - Clamp ears…` → `Clamp ears - tabs for 4x cover
  screws (join)`; `Sketch - Lever slot + 4x cover-screw holes` → `Cut - Lever
  slot and cover-screw holes (through)`; two counterbored `Mount hole R/L -
  casting screw…`; `Sketch - Capture rim outer disc (dimensioned D88)` →
  `Capture rim - pocket wall blank (join)`; `Sketch - Capture pocket
  (dimensioned D84.5 slip fit)` → `Cut - Capture pocket for 45307 plate`;
  `Fillet - Capture rim top edge break`; `Chamfer - Base underside handling
  break`.
- **45307 Shaped Regulating Plate** (`rotor.json`, 22 commands):
  `Sketch - 45307 plate disc outline (dimensioned D84)` → `45307 plate disc
  blank (extrude)`; `Fillet - 45307 rim edge break (before aperture cut)`;
  `Chamfer - 45307 underside handling break`; `Sketch - Cam aperture envelope
  + knob screw hole` (four fit-point splines over the 120-point
  fan-swept boundary + the knob hole circle) → `Cut - Cam aperture and
  knob hole (through)`.
- **45306 Fixed Indicator Cover** (`cover.json`, 66 commands):
  `Sketch - 45306 cover disc outline (dimensioned D88)` → blank; ears sketch
  → `Cover clamp ears - tabs for 4x base screws (join)`; `Sketch - Lever slot
  + knob arc slot + 4x ear holes` → through cut; `Sketch - Stitch scale tick
  marks (13x, on knob arc)` → tick cut; `Sketch - Scale numerals 6..0..6 +
  F/R labels (text)` → `Deboss - Scale numerals and F/R labels`; `Fillet -
  45306 rim top edge break`; `Chamfer - 45306 underside handling break`.
- **Locking Thumb Knob** (`knob.json`, 23 commands):
  `Sketch - Knob grip base circle (dimensioned D16)` + `Sketch - Knob grip
  top circle (dimensioned D12)` → `Knob grip - tapered loft D16 to D12`;
  `Sketch - Knob stud circle (dimensioned D5, M5)` → `Knob stud - M5 screw
  shank (join…)`; `Fillet - Knob grip top edge break`; `Chamfer - Knob grip
  base lead-in break`.
- **Assembly** (`assembly.json`): four separate components (`Comp - …`
  carrying the names above) with `Joint - Cover clamped to base (4x M3,
  rigid)`, `Joint - Knob screwed to 45307 plate (rigid)` and `Joint - 45307
  plate rotation in base pocket (+/- travel)` (revolute, ±25°).

To touch a part up: edit the parameter or the sketch dimension in the
native design (or in `generate.py` and re-run), and the timeline rebuilds.
Disc diameters are sketch dimensions by design (SolidCraft refuses a
diameter that is both a parameter and a dimension).


## Manipulating the assembly, and where the sketches live

**Moving it:** yes — the assembly is made to be driven. It has one
moving joint, `Joint - 45307 plate rotation in base pocket (magnitude
0-6)` (revolute about the plate centre, limits ±30°). In the app, drag
the plate/knob or drive that joint (Assemble panel); headlessly:

```bash
$CLI snapshot drive_long.json  --in assembly.solidcraft --out long.png  --view iso   # m=6
$CLI snapshot drive_short.json --in assembly.solidcraft --out short.png --view iso   # m=0
$CLI run      drive_long.json  --in assembly.solidcraft --results   # drive + read back
```

A drive clamps at the joint limits (not an error); read `moved` in the
reply — a chain joined to nothing grounded answers `moved: false` with
a reason. Contact sets (`contact.create` + drive) will stop the motion
where bodies would pass through each other; `inspect.interference` and
`joint.sweep` answer "what hits what, where" without moving anything —
`acceptance.py` is a worked example of both driving and interfering.

**Editing:** the assembly itself holds components, placements and
joints — no part sketches, and that is expected. Each component is a
*linked* insert of its part design, so sketches, dimensions and
parameters live in `base.solidcraft` / `rotor.solidcraft` /
`cover.solidcraft` / `knob.solidcraft`. Open the part, edit a dimension
or a feature input (`d1`, `d2`, … in the Parameters panel — every
sketch dimension and feature input is one), and the assembly picks it
up through the link (`component.update_links` if it does not refresh).
Two editing lanes, both parametric:

1. **In the app, per part:** open e.g. `rotor.solidcraft`, change
   `rotor_d`, `aperture_clear`, a sketch dimension, etc. Best for
   touching up one feature and watching it rebuild.
2. **Headless, whole model:** edit `optimize.py` (feed map, plate
   angle law, lock radius) or the parameter table in `generate.py`,
   then `python3 generate.py` and the CLI rebuild loop under "How to
   run". This is the Wed/Thu refit lane, and the only way the cam
   aperture regenerates, since its spline points are computed.

Driving the assembly never edits a part; it only changes joint values,
so drive it back to m=3 (drive 0) before saving if you want the file to
open at the mid setting.

**Seeing the rotor:** in the assembled stack the plate is visible the
way it is on the machine — **through the cover's slots** (its surface
and aperture sweep past the lever slot and arc slot as you drive the
knob). The pocket rim hides the plate's edge from the side, and the
pocket floor from below; that is the capture working, not a display
fault, and hiding the base does not change what the slots show. For a
full-disc view, hide the base component or set its body opacity down
(select body → Appearance); an earlier build shipped the base at 35%
opacity for exactly that, superseded 2026-10-28 by Aaron's material
appearances below (base opaque brass again).
(Display note, 2026-10-28: the base's pocket floor once rendered as a
solid disc in shaded view — Aaron's app and the CLI alike — while the
B-rep, section views, volume and STL all showed the pocket, slot and
holes correctly. Cause: the floor face was inherited from the early
base disc, cut before the rim/pocket existed, and its display
tessellation filled it. Fixed by cutting the mount slots, seats and
lever slot AFTER the pocket, so those cuts generate the floor face;
the pocket now renders correctly in shaded view.)

**Appearances (Aaron 2026-10-28, assembly only, cosmetic):** base and
cover **Brass - Polished**, 45307 plate and #8 screw **Stainless Steel
- Brushed**, thumb knob **Aluminum - Anodized Black**, lever rod
**Copper** with its grip faces stainless, numerals **ABS - Red**. The
library appearances also export: `assembly.3mf` carries per-body
`displaycolor` (brass `#D0AC58`, stainless `#BABFC6`, black `#2C2E32`,
red `#C42828`, copper `#CC7A50`) and body names, ready for Bambu
Studio's colour-to-filament mapping.

**Two-colour cover (Bambu AMS):** the 0–6 numerals and F/R are a
separate print body, `numbers.*` — glyph plugs that sit in the
cover's deboss (same glyph table as the deboss,
`scale_glyph_items()` in `generate.py`, so they cannot drift).
Glyphs are **Arial Bold at 5.0 mm, digits rotated so their tops
point radially outward** toward their ticks (F/R upright), standing
**0.4 mm proud** (exactly 2 layers at 0.2; `letter_proud`). Why
(Aaron 2026-11-21): the old 3.4 mm regular digits have a ~0.45 mm
stroke — one 0.4 mm nozzle line — and sliced as hollow, fragmenting
outlines (fine on a 0.2 mm nozzle, but ~10 h). Arial Bold at 5 mm
measures ~0.93 mm stroke (two full lines); upright at that size the
digits touched and merged, so the rotation is what buys the size.
Verified by slicing `cover_print_single.3mf` in Bambu Studio
(0.4 mm nozzle, 0.20 mm Strength): top layers are solid filled
glyphs. Note the built-in Liberation Sans has no bold face — Arial
is an installed system font on Aaron's Mac, so the design resolves
it there. In Bambu Studio load **`cover_print_single.3mf`** — cover + numerals
as ONE object with ten parts and the two display colours attached —
assign filament 1 to the cover part and filament 2 to the ten glyph
parts (0-6, F, R, divider bar), and print FACE-UP: the glyphs sit in a
0.6 mm deboss (3 layers at 0.2) and stand 0.4 mm proud, so the
contrast colour spans the top layers. (Loading the older multi-object `assembly.3mf` made Bambu
split the assembly into loose objects, recenter and arrange them —
glyph confetti, a vertical lever pole; that file is a colour
reference, not a print layout, and is now wrapped as a single
component object too.) Fallback: load `cover.stl`, add `numbers.stl`
as a part of the same object (shared origin — they align exactly) and
give it filament 2. The deboss alone still reads fine single-colour.

## How to run

```bash
CLI=~/Developer/solidcraft/target/release/solidcraft-cli   # this machine
cd ~/Developer/TuffSew_regulator_handoff/TuffSew_regulator_handoff/model
python3 generate.py                 # regenerate all scripts
for p in base rotor cover knob screw leverarm numbers; do
  $CLI run $p.json --out $p.step --save $p.solidcraft
done
$CLI run assembly.json --out assembly.step --save assembly.solidcraft
# per-part STL for Bambu Studio (print the parts, not the assembly),
# plus the colour-carrying assembly 3MF (cover + numerals printing):
for p in base rotor cover knob numbers; do $CLI run $p.json --out $p.stl; done
$CLI run assembly.json --out assembly.3mf
$CLI snapshot --in assembly.solidcraft --out assembly_rest.png --view iso
$CLI snapshot drive_fwd.json --in assembly.solidcraft --out assembly_fwd.png --view iso
$CLI snapshot drive_rev.json --in assembly.solidcraft --out assembly_rev.png --view iso
$CLI snapshot --in rotor.solidcraft --out rotor_top.png --view top
```

Run `assembly.json` from this directory: it references the part `.solidcraft`
files by relative path. The `save` flag writes the native design; `run` on a
script is idempotent and safe to re-run.

## How to change it

- **Thicknesses, hole sizes, fillet radii, knob dimensions**: named parameters
  in each script (`base_t`, `rotor_t`, `knob_d`, …). Edit the value in
  `generate.py`'s parameter table and re-run, or edit the parameter inside
  SolidCraft's UI.
- **Disc diameters** (`base_d`, `rotor_d`, `cover_d`, `rim_d`, `rim_id`): driven
  by a sketch dimension, not by `parameters.add` (SolidCraft refuses a
  parameter that is both). Change the dimension value in the sketch.
- **Lock radius / rest angle / travel / rotor radius**: change the choice in
  `generate.py` (`choose()` in `optimize.py`) and re-run `optimize.py` first —
  it re-checks all clearances and rejects infeasible sets. The chosen set
  is picked deliberately (clockwise-restricts hand, ±25° travel, rotor 42,
  lock radius 18, rest angle nearest 30°) with a loud assert if it leaves
  the feasible set — it is NOT simply the optimizer's top-ranked candidate,
  because the ranking maximises travel and the tightest-spine candidates
  are the least robust to Wednesday's lever-path correction.
- **The cam aperture**: the envelope point tables are produced by
  `optimize.py` from the lever-path / feed model. Replace the lever path /
  feed map there, and the aperture regenerates. The aperture is only valid
  while the spine curvature radius stays above the lever radius + 1 mm
  (`spine_curve` margin) — the optimizer enforces it.
- **Lever-direction sign**: `FEED_SIGN` in `optimize.py` (+1 = brief's
  up-forward; −1 = Singer's down-forward). One line, then regenerate.

## Wednesday's measurements replace these inputs

Lever diameter at the contact plane; zero-feed position; lever positions at
F/R extremes (direction itself is **confirmed**: up = forward, down =
reverse — Wednesday measures the positions, not the sign); **full 3D swept
path** (arc vs straight is make-or-break); feed map (lever position vs
sewn stitch length, F and R separately, multiple lengths, on project
material); mount-hole pitch / thread / counterbore room; max protrusion;
**machine-face flatness over 88 × 110 mm** (the current footprint — the
face itself is confirmed flat with no recess, Aaron 2026-10-27). No
return spring to measure: the lever is not spring-loaded, and no Sailrite
spring retrofit is planned.

## Verification done (2026-10-28, v4 rod + capsule aperture + colours)

- **Acceptance (SolidCraft, `acceptance.py`, log in
  `acceptance_results.txt`): 16/16 ALL PASS** with the Ø6 round rod —
  free (0.00 mm³) at both stops and centre for m = 0/1/3/6, blocked
  beyond (+2.5 mm past nominal, +1.5 at m=6, ±3.5 at m=0). First rod
  build FAILED at m=0 (rod free at ±3.5): the flat bar's rectangular
  sweep balloons where the settings' channels cross, and the bar's
  corners were doing the pinching. The sweep is now the rod's true
  ellipse-swept footprint (`aperture_points()` in `optimize.py`), and
  the zero bite is back (0.52 mm³ at ±3.5, 3.89 at ±4.5).
- Appearances verified in rendered snapshots (brass/stainless/copper/
  black/red) and in `assembly.3mf`, whose `<basematerials>` carry the
  five display colours against the per-body names.
- Numerals: `numbers.step/.stl` export the nine glyph bodies (0–6, F,
  R); positions come from the same `scale_glyph_items()` table as the
  cover deboss. In-assembly snapshot shows the red glyphs flush in the
  brass cover.

## Verification done (2026-10-27, v3 bar-swept aperture) — superseded

- **Acceptance (SolidCraft, `acceptance.py`, log in
  `acceptance_results.txt`): 16/16 PASS** with the pivoting bar —
  free (0.00 mm³) at both stops and centre for m = 0/1/3/6, blocked
  beyond (tested +2.5 mm past nominal, +1.5 at m=6; +3.5 at m=0).
  Known behaviour, by construction: first wall contact lands
  ~1.5–2.5 mm of lever travel past nominal at mid/low settings
  (neighbouring settings' rectangles bulge the union wall at the
  centreline) and the zero pinch has ~±2.5 mm of dead play — both are
  absorbed by the sew-test calibration, and `joint.sweep` puts a
  number on it (at m=1 the lever stops at −5.24°, bar corner on the
  wall at (−3.56, 8.40), i.e. 5.25 mm travel vs 4.5 nominal).
- Rotor rebuild is ~7 s (was >2 min with the 352-point corner-forced
  boundary; the sketch solve and spline boolean scale with fit-point
  count). Boundary is now 120 smoothed radial samples in 4 splines.

## Verification done (2026-10-27, v2 aperture) — superseded, kept for history

- All four part scripts run clean; assembly solves with **no conflicts**,
  four separate bodies/components.
- Volumes: base 34,540 / plate (rotor) 14,088 / cover 17,916 / knob
  1,022 mm³. (Base ears rise the full base_t + rotor_t to meet the cover
  ears at z=8 — at base_t alone they left a 3 mm air gap under the cover
  ears and the 4× M3 clamp screws bore on nothing; Aaron spotted it in
  the side render, 2026-10-27.)
- **Stop law (analytic):** lever centre inside the fan ⟺ within the set
  travel, verified at every setting in `optimize.py` (0 violations);
  margins: rim wall 8.5 mm, knob-hole-to-aperture wall 3.7 mm,
  knob-to-lever 1.2 mm, all ≥ 0 (full table from `python3 optimize.py`).
- **Stop law (SolidCraft, `acceptance.py`, results in
  `acceptance_results.txt`):** with a Ø6 lever pin in the assembly and
  the plate joint-driven to each setting — pin at both stops and at
  centre: **0.00 mm³** rotor/lever overlap (free); pin 1.5 mm beyond
  either stop: solid overlap (blocked) at m = 0, 1, 3 and 6, both
  directions. **16/16 PASS.** (The first v2 fan ended at exactly 6 mm
  and the 6 mm stop wedged ~1.5 mm soft on its round end cap; the fan
  now overruns to 6.75 mm so the working stop sits on the cam branch —
  9.69 mm³ blocked. Smaller volumes at m = 0/1 are thin-sliver
  penetrations into the narrow pinch walls, not misses.)
- Feature names verified in the native designs themselves (script
  round-trip of `rotor.solidcraft` / `cover.solidcraft` shows the
  descriptive sketch/feature names above, e.g. `Chamfer - 45307
  underside handling break`, `Deboss - Scale numerals and F/R labels`).
- Joint solve: base 0 dof, cover 0, rotor **1 dof**, knob **1 dof**
  (revolute about the plate centre line, limited ±25°). Driving to +25°
  and −25° puts the knob at (10.32, 14.74) and (17.93, 1.57) — exactly the
  two ends of the arc slot (5° and 55°); base and cover do not move.
- Numeric envelope checks on the emitted aperture: every lever disc
  (s = −6..+6) is tangent to the aperture walls (min centre-to-wall
  2.94 mm vs lever radius 3.0, the shortfall is polyline chord error);
  spine curvature radius 30.9 mm; rim wall 12 mm; branch separation
  exactly 6.0 mm (the pin diameter); knob hole clears the aperture by
  5.7 mm (7.7 mm to the polygon, less the hole radius).
- Rotor top view confirms the cam: smooth crescent slot through the
  centre, uniform width, semicircular end caps, no cusps, knob hole in
  the upper-right quadrant clear of the slot.

## Known limitations

- **STEP carries no feature tree.** The tree lives in the `.json` scripts and
  the `.solidcraft` files. STEP is the export only.
- **Rotor rim fillet ordering.** SolidCraft 0.24.0's kernel refuses (or reduces
  to zero) a rim fillet on the rotor once the aperture is in the same sketch.
  The script works around it: disc → fillet → aperture cut. Same result, and
  the fillet is a real 0.5 mm edge break.
- **Rotor bbox quirk.** `eval` reports the rotor's bbox Y-min as −40.87 instead
  of −42. The disc is complete (see `rotor_top.png`); this is the CLI's
  mesh-derived bbox, not missing geometry.
- **Script export from a design with components is refused** (SolidCraft #886).
  Assembly scripts are hand-authored; the part scripts are generated.
- **Face-sketch cuts default to the outward normal** (cutting air). The scripts
  use `direction: "negative"` or `through_all` where a cut must go into the
  part — copy that pattern when adding features.
- **A parameter must not be both `parameters.add`-ed and dimension-defined.**
  The base script hit this with `rim_id` (parameter + pocket dimension):
  the pocket diameter lives only as the sketch dimension `rim_id`.

## Decisions (Aaron, 2026-10-27)

- **Lever direction:** up = forward, down = reverse. `FEED_SIGN = +1`. Closed.
- **Mounting:** base to casting on the two original screws only; four M3
  screws (two per ear, top and bottom) clamp cover to base and sandwich
  the rotor. No drilling into the casting. Closed — this replaces the
  old "four-corner drilling" open question.
- **Head face:** flat, no recess. The printed base's rim pocket is the
  capture, standing in for the Singer casting's recess. Closed (Wednesday
  still verifies flatness over the 88 × 110 mm footprint).
- **Knob quadrant / hand:** upper-right, arc 5°..55°, clockwise/downward
  = shorter stitch, per the CudaStitch. Closed.
- **Knob fastening:** captive M5 flathead screw in the rotor + printed
  knob with a captive M5 nut (see Geometry above). The tapped-hole CAD
  is prototype-only. Closed, CAD change lands post-Wednesday.

Plate identity **confirmed** (Aaron, 2026-10-27): the silver plate in
the ruler photos (04/05) is the backside of the original TuffSew
feed-regulator plate, and its flat back confirms the machine face is
flat with no recesses. All photo-estimate dimensions taken from it
remain provisional until calipers govern on Wednesday.
