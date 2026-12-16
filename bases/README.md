# Sewing machine bases

Python that writes printable bases for sewing machines as SolidCraft designs, built headless with
`solidcraft-cli`. One generator makes every base. Each machine is a short profile in `machines/`
that lists its measurements and picks a style for the seat, the handles and the hinges.

| Machine | Profile | Matches |
| --- | --- | --- |
| TuffSew Super Deluxe (the larger bed) | `machines/tuffsew_super_deluxe.toml` | GPT's v8 79.35 mm print set: every part identical (`verify.py`) |
| Singer 66 | `machines/singer_66.toml` | GPT's v4 Singer 66 base, plus a #8-32 hold-down insert |

GPT's files are not kept here: the original zip is `TuffSew_and_Singer66_base_designs.zip` (Dec 2026).

`as_printed/` keeps sets that were actually printed, as they were printed, since the generator has moved
on since. `as_printed/tuffsew_super_deluxe_2026-11-28/` is the TuffSew base on the shelf (an earlier GPT
version than v8: its U frames differ around the rear hinge area, and the handwheel cartridge by 1.6 mm),
with the end coupon and fit gauges printed for it.

## Build

```sh
python3 build.py singer_66             # out/singer_66/
python3 build.py all                   # every profile in machines/ (not the _template)
python3 build.py singer_66 --set rim_height=80         # try a value without editing the profile
python3 build.py singer_66 --style hinges=sailrite_cartridge --variant hinged   # out/singer_66-hinged/
python3 print_project.py singer_66     # out/singer_66/singer_66_base-A1.3mf, Bambu A1 project
```

Each build writes `out/<machine>/`:

- `<file>.sc` is the SolidCraft design. Every part is a component, shown assembled. It has the
  parameter table, the joints that take the base apart, and the motion study "Open frame and expose
  both tenons". The optional bolt counterbores and nut pockets are a configuration, "Counterbored
  bolts with captive nuts".
- `<file>.step` is the assembly.
- `stl/*.stl` has one STL per printed part, each laid on the face it prints on.
- `report.txt` gives each part's volume and size, says whether it is a closed solid, lists any
  overlaps between parts, and gives the clearance under the bed.
- `parameters.txt` lists every parameter: its expression, value and note.

`out/` and `build/` are not kept in git: rebuild them. When a set is about to be printed, copy its
`out/<machine>/` into `as_printed/<machine>_<date>/` and commit that. The command script that was run goes
in `build/<machine>.json`. A TuffSew build takes about 8 seconds.

`print_project.py` lays the STLs out on A1 plates with the plate tool from `printable-steam-engines`
(`scripts/plates.py`), slices every plate in Bambu Studio as a check, and writes the project with a
table of times (.txt) and a drawing of the plates (.svg). Settings: PETG, 0.20 mm Standard, 4 walls,
15 % cubic, tree support at 28°, auto brim (the comparison of patterns and walls is in print_project.py).
The Singer 66 comes to four plates: each U frame alone, and each floor half with a tenon.

The design stands on its own. Every sketch point and feature size is an expression of the named
parameters, so you can change a size in SolidCraft's parameter table and the design rebuilds. Tested
in-file edits include bed length and depth, rim height, wall thicknesses, seat drop, hinge pitch,
tenon size and the corner radii. Two kinds of change need the generator instead:

- changing a style;
- turning a radius from 0 to non-zero, or back.

## Checks

```sh
python3 verify.py singer_66 other.sc   # part by part against another design, inspect.compare
python3 overhangs.py singer_66         # faces past 45 degrees, each part the way up it prints
./edit_test.sh out/singer_66/singer_66_base.sc rim_height=75mm end_wall=20mm   # in-file edits
```

## How the base goes together

- **Two U frames.** Each is one end wall with half of each long rail. They meet at two seams, 20 mm
  apart front to back (`seam_stagger`).
- **Loose tenons.** One tenon goes across each seam, 60 mm into each frame (`tenon_engagement`).
  Each tenon has two through bolts on each side of its seam: eight M4 or #8 bolts with washers and
  nuts in all.
  - The mortise has a 90° pitched top, so it prints without support in an upright frame.
  - The bolt holes through the rails are teardrops for the same reason.
- **Floor.** It is in two halves, glued at a 15 mm half lap. The floor slides into grooves in all four
  walls before the frames close. The groove roofs slope up at 30°, the angle the printed 3-inch U
  coupon showed prints without support. Each floor edge is sloped to match. Seal the lap and the
  floor's edges against oil.
- **Seat** (`seat`), where the bed rests:
  - `rebate`: the walls run in under the bed by `wall_inset`, and a ledge round all four carries it.
    `notches` in the profile cut clearances in that ledge for lugs under the casting.
  - `corner_braces`: four triangular braces in the corners carry the bed. Their undersides taper at
    30° from vertical, so they print without support.
- **Handles** (`handles`):
  - `cast_u_plate`: the TuffSew's cast U handle. Its plate sits flush in a 2.8 mm seat and the
    casting goes in a pocket behind it. Four bolts per end, with the washer and nut in 14 mm
    counterbores inside.
  - `none`: no handles.
- **Hinges** (`hinges`):
  - `sailrite_cartridge`: a boss on the back of the rear rail at each bed hinge hole. A printed
    cartridge drops into the boss and is held by two M4 screws into heat-set inserts. A Sailrite
    hinge receiver (1.08 in) seats in the cartridge. Another receiver needs only a new cartridge.
  - `none`: the machine lifts straight out.
- **Feet.** Four M3 heat-set inserts in the bottom, at the corners, hold the rubber feet.
- **Hold-down** (`[hold_down]` in the profile, optional): a brass heat-set insert in the top of the
  rim for a thumbscrew that keeps the front of the bed down when the machine is lifted by its head or
  carried in a case (the hinges hold the back). `wall = "end"` puts it in the top of an end wall,
  `offset` back from the front face; `wall = "front"` puts it in the top of the front rail, `offset` in
  from the end. The pilot is 5.7 mm by 9.3 mm (`pilot`, `depth`), a trial size for M4 or #8-32 inserts
  up to 5/16 in long; `screw_clearance` adds a hole below it so a longer screw fits.
  - Singer 66: #8-32 × 5/16 in, in the handwheel end wall (front right, out of the way of sewing),
    1¼ in back from the front face.
  - TuffSew: M4 in the front rail, 55 mm from the handwheel end, for a catch arm not yet designed.

## A new machine

Copy `machines/_template.toml` to `machines/<name>.toml` and measure the following:

1. The bed casting: its length and depth (`casting_length`, `casting_depth`).
2. How the bed should sit: the rim height, and how far below the rim the bed rests.
3. The deepest part under the bed through a full turn of the handwheel (`lowest_part_below_bed`).
   The report then gives its clearance over the floor.
4. If you want hinges: the centres of the hinge holes in the back of the bed.

Then build, read `report.txt`, and look at the design. Print the end coupon or one U frame's corner
before the whole set.

## Adding a style

A style is a class in `basegen/seats.py`, `handles.py` or `hinges.py`, added to that file's
`STYLES`. It has four methods:

- `declare(b)` adds its parameters with `b.p(name, default, note)`;
- `frame(b, side, hw, body)` cuts or adds its features on each U frame (`hw` is true for the
  handwheel end, whose sketches are mirrored with `b.X()`);
- hinges have `parts(b)` for separate printed parts;
- seats have `inset(b)` and `rounds(...)`.

Sketches are drawn in `basegen/sc.py`. Points are expressions. Give an arc its radius as an
expression (`k.arc(start, end, centre, r)`), so that its middle point follows the parameters too.
Without it, an edited parameter bends the arc out of shape.

## Printing notes

- **U frames** print upright, as they stand. The 30° groove roofs, the pitched mortises, the
  teardrop bolt holes and the brace undersides print without support. Supports are needed for:
  - the cast-handle pocket (its roofs, the 2.8 mm plate seat and the 14 mm counterbores). In the
    Singer 66 project's slice, tree support goes only there: up the outside of each end wall to the
    pocket, and inside the end wall under the counterbores;
  - the TuffSew's 2 mm round on the bottom outside edge, which sits on the bed and prints with a
    slight droop.
- **Tenons** lie on a side.
- **Floor halves** print flat. The needle half lies on its bottom; the handwheel half lies on its
  top, so its 15 mm lap lip is on the plate and its glue face prints as a clean top surface. Its
  sloped edges then face down at 30°, the groove roof angle. (GPT's set printed it the other way up,
  with the lip hanging 2.5 mm over the plate.)
- **Hinge cartridges** print as they sit.

## Layout

```
build.py  print_project.py  verify.py  overhangs.py  edit_test.sh   the tools
basegen/sc.py                         SolidCraft command writer: parameters, sketches, features
basegen/build.py                      the box: U frames, tenons, floor, feet, joints
basegen/seats.py handles.py hinges.py the styles
machines/*.toml                       one profile per machine
as_printed/                           sets as they were printed (kept in git)
out/  build/                          generated (not kept in git)
```
