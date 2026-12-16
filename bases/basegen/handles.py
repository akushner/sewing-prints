"""Carrying handles on the two end walls.

cast_u_plate  The TuffSew's cast U handle: its mounting plate sits flush in a shallow seat, the U's
              casting in a pocket behind, four through bolts with the washer and nut counterbored inside.
              The outline was traced from photos of the handle; measure yours.
none          Plain end walls.

handle_center_z sets the handle's height for any style that has one.
"""
from .sc import P


class CastUPlate:
    @staticmethod
    def declare(b):
        p, dv = b.p, b.derived
        p("handle_plate_w", 76.8, "Measured width")
        p("handle_plate_h", 58.6, "Measured height")
        p("handle_flange", 2.8, "Measured rim thickness")
        p("handle_projection", 6, "Measured casting projection")
        p("handle_depth_gap", 0.5, "Back clearance")
        p("handle_seat_gap", 0.3, "Per-edge plate allowance")
        p("handle_cast_gap", 0.5, "Lateral allowance on casting")
        p("handle_outside", 67.4, "Outside span at casting root")
        p("handle_inside", 44.83, "Inside gap at casting root")
        p("handle_top_pitch", 25.4, "Measured upper row spacing")
        p("handle_bottom_pitch", 66.675, "Measured lower row spacing")
        p("handle_bore", 4.7, "Through-hole diameter")
        p("handle_top_edge", 6.1, "Photo-estimated top edge to hole centers")
        p("handle_bottom_edge", 6.2, "Photo-estimated bottom edge to centers")
        p("handle_pin_y", 13.5, "Estimated pin station above plate center")
        p("handle_pin_relief", 6, "Trial weld relief diameter")
        p("handle_tip_y", 22.2, "Photo-estimated arm end above center")
        p("handle_heel_y", -23.4, "Photo-estimated outside bottom of U")
        p("handle_counterbore_diameter", 14, "Inside washer and socket clearance")
        p("handle_counterbore_depth", 4.42, "Inside washer and nut pocket")
        p("handle_downshift", 2.5, "Lower the handle from mid-rim, to keep the upper counterbores below the bed")
        p("handle_center_z", "rim_height/2-handle_downshift", "Handle centre above the floor top")
        dv("handle_pocket_z", "end_wall-handle_flange-handle_projection-handle_depth_gap")
        dv("handle_outer_half", "handle_outside/2+handle_cast_gap")
        dv("handle_inner_half", "handle_inside/2-handle_cast_gap")

    @staticmethod
    def frame(b, side, hw, body):
        d, X = b.d, b.X
        s = -1 if hw else 1               # +Y in the sketch is -Y in the world at the handwheel end
        zc = "handle_center_z"
        d.box("%s | Flush handle plate seat" % body, body,
              [X("handle_flange", hw) if hw else 0, "frame_depth/2-handle_plate_w/2-handle_seat_gap",
               "%s-handle_plate_h/2-handle_seat_gap" % zc],
              "handle_flange", "handle_plate_w+2*handle_seat_gap", "handle_plate_h+2*handle_seat_gap")
        k = d.sketch("%s | Projected casting outline with central scallop" % body,
                     [X("end_wall-handle_pocket_z", hw), "frame_depth/2", zc], (0, s, 0), (0, 0, 1))
        tip, heel = "handle_tip_y+handle_cast_gap", "handle_heel_y-handle_cast_gap"
        k.line(("-handle_outer_half", tip), ("-handle_inner_half", tip), ("-handle_inner_half", 1))
        k.arc(("-handle_inner_half", 1), (-11, -7.4), (-14.3029, -0.4003))
        k.arc((11, -7.4), (-11, -7.4), (0, -8.7871))
        k.arc((11, -7.4), ("handle_inner_half", 1), (14.3029, -0.4003))
        k.line(("handle_inner_half", 1), ("handle_inner_half", tip), ("handle_outer_half", tip), ("handle_outer_half", -8))
        k.arc3((18, heel), ("handle_outer_half-4", -19.5), ("handle_outer_half", -8))
        k.line((18, heel), (-18, heel))
        k.arc3(("-handle_outer_half", -8), ("-handle_outer_half+4", -19.5), (-18, heel))
        k.line(("-handle_outer_half", -8), ("-handle_outer_half", tip))
        k.done()
        d.extrude("%s | Straight clearance pocket for drafted U" % body, k,
                  "handle_projection+handle_depth_gap+.1", "cut", body, (1 if hw else -1, 0, 0))
        inner = X("end_wall-handle_counterbore_depth", hw) if not hw else "frame_length-end_wall"
        outer = 0 if not hw else "frame_length-end_wall"
        for name, dy, dz in (("Upper left", "-handle_top_pitch/2", "handle_plate_h/2-handle_top_edge"),
                             ("Upper right", "handle_top_pitch/2", "handle_plate_h/2-handle_top_edge"),
                             ("Lower left", "-handle_bottom_pitch/2", "-handle_plate_h/2+handle_bottom_edge"),
                             ("Lower right", "handle_bottom_pitch/2", "-handle_plate_h/2+handle_bottom_edge")):
            y = "frame_depth/2+(%d)*(%s)" % (s, dy)
            z = "%s+(%s)" % (zc, dz)
            d.cylinder("%s | %s screw" % (body, name), body, [outer, y, z], "handle_bore", "end_wall", "X")
            d.cylinder("%s | %s screw | Inside washer and nut counterbore" % (body, name), body, [inner, y, z],
                       "handle_counterbore_diameter", "handle_counterbore_depth", "X")
        relief_x = 0 if not hw else X("end_wall-handle_pocket_z", hw)
        for name, dy, dz, dia, hgt in (
                ("Left outer pin weld clearance", "-handle_outer_half", "handle_pin_y", "handle_pin_relief", None),
                ("Left inner pin weld clearance", "-handle_inner_half", "handle_pin_y", "handle_pin_relief", None),
                ("Right outer pin weld clearance", "handle_outer_half", "handle_pin_y", "handle_pin_relief", None),
                ("Right inner pin weld clearance", "handle_inner_half", "handle_pin_y", "handle_pin_relief", None),
                ("Left scallop shoulder relief", "-12", "-7.4", "11 mm", None),
                ("Right scallop shoulder relief", "12", "-7.4", "11 mm", None)):
            d.cylinder("%s | %s" % (body, name), body,
                       [relief_x, "frame_depth/2+(%d)*(%s)" % (s, dy), "%s+(%s)" % (zc, dz)],
                       dia, "end_wall-handle_pocket_z", "X")


class NoHandle:
    @staticmethod
    def declare(b):
        pass

    @staticmethod
    def frame(b, side, hw, body):
        pass


STYLES = {"cast_u_plate": CastUPlate, "none": NoHandle}
