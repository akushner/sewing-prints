"""How the machine's bed rests in the box.

rebate         The walls run in under the bed by wall_inset and a ledge is cut round all four, so the
               bed sits on a continuous ledge with its top near the rim (the TuffSew).
corner_braces  The walls stand clear of the bed; four triangular braces in the corners carry it, their
               undersides tapered for support-free upright printing (the Singer 66).

Each style declares its parameters (declare), says whether the walls run in under the bed (inset),
cuts or adds its features on each U frame (frame), and rounds edges once all cuts are in (rounds).
Every style defines seat_height: the height the bed's underside bears at, above the floor top.
"""
from .sc import P


class Rebate:
    @staticmethod
    def declare(b):
        b.p("wall_inset", 7.9375, "Inward shift of each of the four full-thickness walls beneath the metal bed")
        b.p("end_rebate_relief", 1, "Additional clearance at each end of machine bed recess")
        b.p("original_seat_height", 71.4375, "The machine's bearing plane above the floor top, as made")
        b.p("seat_drop", 1.5, "Lower the machine by this amount")
        b.p("ledge_round", 2, "Round on the ledge's inner edge (0 for none)")
        b.derived("seat_height", "original_seat_height-seat_drop+(rim_height-76.2 mm)")

    @staticmethod
    def inset(b):
        return "wall_inset"

    @staticmethod
    def frame(b, side, hw, body):
        k = b.d.sketch("%s | Radiused bed rebate outline" % body,
                       ["end_wall-wall_inset-end_rebate_relief", "rail_wall-wall_inset", "seat_height"])
        k.rounded_rect(0, 0, "(opening_length+2*end_rebate_relief)", "opening_depth", "inside_corner_radius")
        k.done()
        b.d.extrude("%s | Rebate for bed on all four walls" % body, k, "rim_height-seat_height+1", "cut", body, (0, 0, 1))

    @staticmethod
    def rounds(b, side, hw, body):
        if b.v("ledge_round") > 0:
            # picked on the front rail, clear of the grooves and notches, so the edge keeps its name
            # when the seat height changes (picked on the end wall it took the end groove's name)
            b.d.fillet("%s | Rounded inner ledge" % body, body,
                       [[b.X("end_wall+40", hw), "rail_wall", "seat_height"]], "ledge_round")


class CornerBraces:
    @staticmethod
    def declare(b):
        b.p("seat_drop", 6.35, "Brace top below the rim, before adding rubber")
        b.p("triangle_leg", 25.4, "Each leg of the corner brace")
        b.p("brace_groove_clearance", 6.35, "Brace bottom above the highest part of the floor groove")
        b.p("brace_overhang_angle", 30, "Brace underside taper, measured from vertical", unit="deg")
        b.derived("seat_height", "rim_height-seat_drop")
        b.derived("brace_bottom", "floor_fit_gap/2+brace_groove_clearance")
        b.derived("brace_taper_top", "brace_bottom+triangle_leg/sqrt(2)/tan(brace_overhang_angle)")

    @staticmethod
    def inset(b):
        return None

    @staticmethod
    def frame(b, side, hw, body):
        d = b.d
        x = "end_wall-1 mm" if not hw else "frame_length-end_wall+1 mm"
        for wall, y, ydir in (("Front", "rail_wall-1 mm", 1), ("Rear", "frame_depth-rail_wall+1 mm", -1)):
            xd, yd = (-1 if hw else 1, 0, 0), (0, ydir, 0)
            name = "%s | %s brace" % (body, wall)
            root = d.sketch("%s root" % name, [x, y, "brace_bottom"], xd, yd)
            root.poly((0, 0), (2, 0), (0, 2)).done()
            full = d.sketch("%s full width" % name, [x, y, "brace_taper_top"], xd, yd)
            full.poly((0, 0), ("triangle_leg+2 mm", 0), (0, "triangle_leg+2 mm")).done()
            d.loft("%s | Print ramp" % name, [root, full], "join", body)
            top = d.sketch("%s bearing footprint" % name, [x, y, "brace_taper_top"], xd, yd)
            top.poly((0, 0), ("triangle_leg+2 mm", 0), (0, "triangle_leg+2 mm")).done()
            d.extrude("%s | Full triangular bearing section" % name, top, "seat_height-brace_taper_top", "join", body,
                      (0, 0, 1))

    @staticmethod
    def rounds(b, side, hw, body):
        pass


STYLES = {"rebate": Rebate, "corner_braces": CornerBraces}
