# TuffSew matched forward/reverse stitch regulator — design brief

**Status:** Concept for discussion and engineering review. Dimensions are provisional; no fit, kinematic, material, or sewing validation has been performed. Aaron will measure his machine after returning Wednesday night.

## Goal

Design a 3D-printable replacement for the external stitch-length regulator plate on a TuffSew Deluxe Super portable walking-foot sewing machine. One adjustment should set matching forward and reverse stitch lengths, with the familiar user experience of a Singer 15-91/201 or Reliable CudaStitch. Aaron has a 3D printer, taps and dies, and can add ordinary metal hardware. He prefers a Singer-inspired single rotating slotted plate rather than the finer rack-and-pinion mechanism used by Necchi.

## Current machine and desired operation

The machine originally had a plain, unmarked plate with a vertical lever slot. It now has a Sailrite EZ Set plate with two independently adjustable stop pins. Its lever moves upward for forward and downward for reverse; the current setup is spring-loaded back toward forward. The two original mounting screws are positioned midway up the plate, one on each side and fairly close to the central slot. Four corner mounting screws visible on the CudaStitch are inspiration, not assumed compatible with the TuffSew casting. Avoid drilling or tapping the casting if possible.

Desired sequence: loosen one lock; place the spring-loaded lever at the desired forward setting; move the rotating stop plate against the lever; tighten the lock; push the lever to its reverse stop for backtacking; release to return to forward. Equal actual stitch lengths are the goal, preferably at several settings. A one-time calibration should be possible if linkage geometry or feeding differs by direction. Lever travel and the precise point/plane of contact must be measured, not assumed straight or purely vertical.

## References

- Singer 15-91 instructions, printed page 20: https://ismacs.net/singer_sewing_machine_company/manuals/15-91.pdf . The stitch length lever is set and the thumbscrew moved until the inside regulating plate contacts the lever; the opposite lever limit is meant to match the stitch length.
- Singer parts pictured: Simanco 45306 fixed indicator cover, 45308 regulating-plate assembly, and shaped regulating plate (45307). Geometry and actual pivot arrangement on Aaron's machine need direct inspection; do not claim this proposal reproduces Singer geometry.
- Reliable CudaStitch on Barracuda machines uses one locking adjustment and matching reverse; its hidden geometry is not confirmed. User supplied a front photo showing a curved knob path and four peripheral fasteners.
- Sailrite Ultrafeed LS feed transmission, printed page 61: https://directus.sailrite.com/assets/649bb6b3-697d-4d80-8a7b-c13adf85adfa/Ultrafeed_LS_Guidebook.pdf . It illustrates a related pivoting feed regulator and slide block, not verified identical to the TuffSew.
- Necchi service manual, printed pages 56–59: https://www.supsew.com/download/Necchi/Necchi%20Service%20Manual.pdf . Its paired racks and small gear are a useful conceptual benchmark but are not the preferred 3D-printed solution.

## Candidate: rim-supported rotating slotted plate

The proposal is a circular moving plate captured around its circumference between a fixed base and a fixed retainer cover. Center its bearing axis on the lever's zero-feed point at the chosen contact plane. This avoids a central pivot screw obstructing the lever. An elliptical opening is centered in the moving plate, with its major axis initially vertical. The lever passes through the opening and contacts its upper or lower boundary. Rotating the plate changes the opening available along the lever path. Since the ellipse is centrally symmetric, for a centered, straight lever path and a rotationally symmetric lever contact profile, the geometric upper and lower limits are symmetric about zero at any plate angle. This does not prove the sewn stitch lengths are equal.

Fasten the fixed base using the two original machine holes, using counterbores so screw heads sit below the rotor. A raised peripheral bearing ring on the base locates the disc. The retainer attaches to the base at four corners (not to four new holes in the machine) and overlaps the disc rim. Provide operating clearance, mechanical hard stops, a replaceable low-friction bearing surface if necessary, and a one-knob lock that holds against lever spring force and vibration.

The model's proposed locking stud passes through the rotor and a curved slot in the fixed base. **This is unresolved**: a trapped nut or clamping member below the base must be designed with actual clearance to the machine face. Alternatives include a top-facing tang and arc slot in the fixed retainer, or another arrangement that does not require internal machine modifications. Check that knob clearance, access to original screw heads, rim retention, shaft/lever contact and installation work in all positions. Preserve the spring-loaded forward return without adding force that causes binding.

### Provisional model dimensions — NOT measured

All units mm: fixed envelope 86 × 104; original mounting-hole pitch 50; mounting clearance diameter 5.5; disk diameter 70; base thickness 5; disk thickness 3; cover thickness 3; bearing radial clearance 0.35; fixed lever slot 14 × 78; rotor elliptical aperture half-width 7, half-height 30; illustration angle 0°–65°; lock-stud radius 29. These are design placeholders only. Existing plate photos and angled rulers do not establish these values.

### Mathematical sanity check

For a zero-diameter point traveling on the vertical centerline through the ellipse center, the ideal magnitude of the geometric stop position is

`y = 1 / sqrt(sin(theta)^2 / a^2 + cos(theta)^2 / b^2)`

where `a` is the horizontal ellipse semi-axis, `b` the vertical semi-axis, and `theta` the angle of plate rotation from vertical. The boundaries are at `+y` and `-y`. A real lever has diameter, can travel on an arc, may change lateral position with angle or height, and may contact at a different depth; clearance and matching must be evaluated using its actual swept volume. Also check that the small-angle minimum does not exceed the usable longest travel and that the shorter setting reaches the desired minimum after accounting for lever diameter.

## Measurements needed

1. Two original machine mounting holes: centers, screw sizes, accessible counterbore diameter and permissible screw lengths.
2. Lever axis position and diameter in the intended contact plane; full 3D swept path at forward and reverse extremes and zero, including change in height/depth and lateral position.
3. Actual zero-feed position and a mapping of lever positions to equal forward/reverse measured stitches at multiple lengths, using project material.
4. Envelope and clearance for an external fixed base, rotor, retainer, operating knob, machine casting, handwheel, and underside clamp or captive nut.
5. Existing return spring arrangement and the force needed to move and hold the lever; whether the Sailrite spring can be reused.
6. Singer 201: photos of fixed cover and regulating plate assembled and removed at short and long settings, including pivot and locking details, if a closer Singer geometry proves preferable.

## Deliverable and review criteria

Produce editable parametric CAD, dimensioned drawing, and separate printable components after measurements are supplied. Prototype the fit without the motor powered; verify unobstructed lever and handwheel travel; test a mechanism model through its entire adjustment range; then sew forward and reverse on scrap at multiple settings. Establish the actual symmetry and adjust as needed. Choose robust print orientation and durable stop contact surfaces, with metal inserts or pins where repeated impacts would damage printed material. Avoid presenting placeholder dimensions as a fitted part.

## Current experimental OpenSCAD model

The following model creates a fixed base, a rim-supported rotor and a fixed cover. It is **a conceptual geometry model, not a complete printable design**. In particular, its lock is only a placeholder, nut retention, cover fastener threads and underneath clearance are not designed, and no real machine dimensions or collision checks are available. Preview using `part = "assembly"` and vary `rotor_angle`.

```openscad
/* TUFFSEW CONCENTRIC ROTATING SLOT — ENGINEERING CONCEPT v0.1
   2026-10-26. ALL DIMENSIONS PROVISIONAL. NOT A FITTED OR TESTED PART.

   Central insight: plate is borne around its rim; no axle blocks the
   zero-feed position. The centered elliptical slot has 180-degree symmetry,
   so an ideal centered vertical lever has equal +/- stops at every angle.

   part = assembly, base, rotor, cover; units mm.
   rotor_angle changes the displayed setting, from 0 (long) to 65 (short).
   The lock stud is fixed to the rotor and travels in the base's curved slot.
   Knob/nut and captive clamp hardware are schematic; their packaging below
   the base MUST be solved after measuring machine-face clearance.
   NOT FOR MACHINE OPERATION WITHOUT VALIDATION.
*/
part = "assembly"; // [assembly,base,rotor,cover]
rotor_angle = 35; // [0:1:65]
$fn=100;
plate_w=86; plate_h=104;
mount_spacing=50; mount_d=5.5; // guessed machine holes
lever_slot_w=14; lever_slot_h=78;
base_t=5; rotor_t=3; disk_d=70; radial_clearance=.35;
ring_outer_d=79; cover_t=3; cover_open_d=68;
slot_half_width=7; slot_half_height=30; // elliptical aperture: provisional
stud_r=29; stud_d=4.3;
cover_hole_x=38; cover_hole_y=46; cover_hole_d=3.3;
max_angle=65;
module obround(w,h){hull(){translate([0,(h-w)/2])circle(d=w);translate([0,-(h-w)/2])circle(d=w);}}
module arc_cut(r,d,start,end){for(a=[start:1:end-1]) hull(){for(b=[a,a+1])rotate(b)translate([r,0])circle(d=d);}}
module base(){
 difference(){
  union(){translate([-plate_w/2,-plate_h/2,0]) cube([plate_w,plate_h,base_t]);
   translate([0,0,base_t]) linear_extrude(height=rotor_t+.4) difference(){circle(d=ring_outer_d);circle(d=disk_d+2*radial_clearance);}}
  translate([0,0,-.1]) linear_extrude(height=base_t+.2) obround(lever_slot_w,lever_slot_h);
  for(x=[-mount_spacing/2,mount_spacing/2]) translate([x,0,-.1]) cylinder(d=mount_d,h=base_t+.2);
  // Counterbore heads so rotor clears fixed machine fasteners.
  for(x=[-mount_spacing/2,mount_spacing/2]) translate([x,0,base_t-2.8]) cylinder(d=9,h=3);
  translate([0,0,-.1]) linear_extrude(height=base_t+.2) arc_cut(stud_r,stud_d+1,0,max_angle);
  for(x=[-cover_hole_x,cover_hole_x],y=[-cover_hole_y,cover_hole_y])translate([x,y,-.1])cylinder(d=cover_hole_d,h=base_t+.2);
 }
}
module rotor(){difference(){cylinder(d=disk_d,h=rotor_t);
 translate([0,0,-.1])linear_extrude(height=rotor_t+.2)scale([slot_half_width,slot_half_height])circle(r=1);
 translate([stud_r,0,-.1])cylinder(d=stud_d,h=rotor_t+.2);
}}
module cover(){difference(){translate([-plate_w/2,-plate_h/2,0])cube([plate_w,plate_h,cover_t]);
 translate([0,0,-.1])cylinder(d=cover_open_d,h=cover_t+.2);
 for(x=[-cover_hole_x,cover_hole_x],y=[-cover_hole_y,cover_hole_y])translate([x,y,-.1])cylinder(d=cover_hole_d,h=cover_t+.2);
}}
if(part=="base")base();
if(part=="rotor")rotor();
if(part=="cover")cover();
if(part=="assembly"){
 color("#d5dbdd")base();
 translate([0,0,base_t+.2])rotate([0,0,rotor_angle])color("#e0a13d")rotor();
 translate([0,0,base_t+rotor_t+.4])color([.75,.85,.91,.65])cover();
 // The knob is a placeholder. Clamp nut, underside recess, bearing and
 // handle/lever contact plane have NOT been implemented.
 rotate([0,0,rotor_angle])translate([stud_r,0,base_t+rotor_t+.3])color("#8a4d13")cylinder(d=9,h=5);
}

```
