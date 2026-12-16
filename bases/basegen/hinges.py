"""Hinges at the back of the bed, at the casting's two hinge holes (hinge_first_axis, hinge_second_axis).

sailrite_cartridge  A boss on the outside of the rear rail holds a removable printed cartridge at each
                    hinge hole; a round hinge receiver (Sailrite's, 1.08 in) seats in the cartridge.
                    The cartridge is held by two screws into heat-set inserts in the boss, so a
                    different receiver needs only a new cartridge.
none                No hinge hardware (the machine lifts straight out).

A style declares its parameters (declare), adds bosses and pockets to the U frame each hinge hole
falls in (frame) and makes any separate printed parts (parts).
"""


def stations(b):
    return (("Needle", "hinge_first_axis"), ("Handwheel", "hinge_second_axis"))


class SailriteCartridge:
    @staticmethod
    def declare(b):
        p, dv = b.p, b.derived
        p("hinge_cartridge_width", 64, "Removable receiver block width along frame")
        p("hinge_cartridge_depth", 31, "Receiver block front to back")
        p("hinge_cartridge_height", 19, "Removable receiver block height")
        p("hinge_cartridge_gap", 0.25, "Per-face sliding cartridge fit")
        p("hinge_cartridge_radius", 2, "Cartridge plan corner radius")
        p("hinge_mount_pitch", 46, "Cartridge retaining bolt center spacing")
        p("hinge_mount_y", 17, "Cartridge screws behind rear inner wall")
        p("hinge_mount_clearance_diameter", 4.5, "Cartridge screw clearance diameter")
        p("hinge_mount_head_diameter", 8.5, "Cartridge screw head counterbore")
        p("hinge_mount_head_depth", 4.5, "Cartridge screw head depth")
        p("hinge_insert_pilot_diameter", 5.6, "Trial M4 insert pilot, verify insert datasheet")
        p("hinge_insert_pilot_depth", 8, "Blind pilot including screw-tip space")
        p("hinge_receiver_diameter", 27.432, "Sailrite listed 1.08 inch outside diameter")
        p("hinge_receiver_diametral_gap", 0.4, "Total receiver-pocket allowance")
        p("hinge_receiver_recess", 7.5, "PROVISIONAL receiver seat depth")
        p("hinge_receiver_y", 6, "Receiver axis behind rear inside face")
        p("hinge_receiver_screw_x", 0, "Receiver fixing screw offset from receiver center")
        p("hinge_receiver_screw_y", 4, "Receiver screw rearward offset")
        p("hinge_boss_border", 4, "Extra width/depth outside cartridge")
        p("hinge_boss_ramp_start", 25.4, "Rear boss 45 degree ramp starts above floor")
        dv("hinge_cartridge_bottom", "rim_height-hinge_cartridge_height")
        dv("hinge_boss_projection", "rear_opening_face+hinge_cartridge_depth+hinge_boss_border-frame_depth")

    @staticmethod
    def frame(b, side, hw, body):
        d = b.d
        for name, axis in stations(b):
            if b.frame_of(axis, "rear_seam") != side:
                continue
            k = d.sketch("%s | Rear hinge boss ramp" % body,
                         ["%s-hinge_cartridge_width/2-hinge_boss_border" % axis, "frame_depth", 0], (0, 1, 0), (0, 0, 1))
            k.poly((0, "hinge_boss_ramp_start"), ("hinge_boss_projection", "hinge_boss_ramp_start+hinge_boss_projection"),
                   ("hinge_boss_projection", "rim_height"), (0, "rim_height"))
            k.done()
            d.extrude("%s | Rear hinge boss" % body, k, "hinge_cartridge_width+2*hinge_boss_border", "join", body, (1, 0, 0))
            k = d.sketch("%s | Cartridge seat outline" % body,
                         ["%s-hinge_cartridge_width/2-hinge_cartridge_gap" % axis, "rear_opening_face-3",
                          "hinge_cartridge_bottom"])
            k.rounded_rect(0, 0, "(hinge_cartridge_width+2*hinge_cartridge_gap)",
                           "(hinge_cartridge_depth+3+hinge_cartridge_gap)", "(hinge_cartridge_radius+hinge_cartridge_gap)")
            k.done()
            d.extrude("%s | Open cartridge pocket" % body, k, "hinge_cartridge_height+1", "cut", body, (0, 0, 1))
            for lr, s in (("Left", "-1"), ("Right", "1")):
                d.cylinder("%s | %s cartridge heat-insert pilot" % (body, lr), body,
                           ["%s+(%s)*hinge_mount_pitch/2" % (axis, s), "rear_opening_face+hinge_mount_y",
                            "hinge_cartridge_bottom-hinge_insert_pilot_depth"],
                           "hinge_insert_pilot_diameter", "hinge_insert_pilot_depth", "Z")

    @staticmethod
    def parts_list():
        return [("%s U frame" % n, "%s hinge cartridge" % n, "%s hinge cartridge removal" % n)
                for n in ("Needle", "Handwheel")]

    @staticmethod
    def parts(b):
        d = b.d
        for name, axis in stations(b):
            body = "%s hinge cartridge" % name
            d.component(body)
            k = d.sketch("%s | Removable cartridge outline" % body,
                         ["%s-hinge_cartridge_width/2" % axis, "rear_opening_face", "hinge_cartridge_bottom"])
            k.rounded_rect(0, 0, "hinge_cartridge_width", "hinge_cartridge_depth", "hinge_cartridge_radius")
            k.done()
            d.extrude("%s | Cartridge thickness" % body, k, "hinge_cartridge_height", "new", body, (0, 0, 1))
            ry = "rear_opening_face+hinge_receiver_y"
            d.cylinder("%s | Receiver seating pocket" % body, body, [axis, ry, "rim_height-hinge_receiver_recess"],
                       "hinge_receiver_diameter+hinge_receiver_diametral_gap", "hinge_receiver_recess+1", "Z")
            d.cylinder("%s | Receiver fixing heat-insert pilot" % body, body,
                       ["%s+hinge_receiver_screw_x" % axis, "%s+hinge_receiver_screw_y" % ry,
                        "rim_height-hinge_receiver_recess-hinge_insert_pilot_depth"],
                       "hinge_insert_pilot_diameter", "hinge_insert_pilot_depth+1", "Z")
            for lr, s in (("Left", "-1"), ("Right", "1")):
                x = "%s+(%s)*hinge_mount_pitch/2" % (axis, s)
                d.cylinder("%s | %s retaining screw passage" % (body, lr), body,
                           [x, "rear_opening_face+hinge_mount_y", "hinge_cartridge_bottom-1"],
                           "hinge_mount_clearance_diameter", "hinge_cartridge_height+2", "Z")
                d.cylinder("%s | %s retaining screw head seat" % (body, lr), body,
                           [x, "rear_opening_face+hinge_mount_y", "rim_height-hinge_mount_head_depth"],
                           "hinge_mount_head_diameter", "hinge_mount_head_depth+1", "Z")
            d.look([body], "#5b6770", "Cartridge")
            d.print_on(body, ["%s+hinge_mount_pitch/4" % axis, "rear_opening_face+hinge_cartridge_depth/2",
                              "hinge_cartridge_bottom"], "%s_hinge_cartridge" % name)


class NoHinge:
    @staticmethod
    def declare(b):
        pass

    @staticmethod
    def frame(b, side, hw, body):
        pass

    @staticmethod
    def parts(b):
        pass


STYLES = {"sailrite_cartridge": SailriteCartridge, "none": NoHinge}
