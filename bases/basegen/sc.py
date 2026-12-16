"""Write a SolidCraft design from Python, as a command script for `solidcraft-cli run`.

A Design collects parameters, components, sketches and features. Every size goes into the design as
an expression of named parameters ("frame_length-end_wall"), so the saved .sc opens in SolidCraft with
its parameter table and can be edited there on its own; Python evaluates the same expressions (Design.ev)
for the few things that need a number: edge picks for fillets and chamfers, and the checks.

Sketch points are expressions too. An arc is given by its two ends and its centre, running
counter-clockwise from start to end (SolidCraft's own convention), and the generator works out the
through point SolidCraft wants.
"""
import json
import math
import re

UNITS = re.compile(r"(?<=[\d.)\s])\s*(mm|deg)\b")


def _fmt(v):
    """A number as SolidCraft text: short, no float noise."""
    if isinstance(v, str):
        return v
    v = round(float(v), 6)
    s = ("%.6f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def P(x):
    """Wrap an expression in brackets unless it is a plain name or number."""
    s = _fmt(x)
    return s if re.fullmatch(r"-?[\w.]+", s) else "(%s)" % s


def _along(base, r, k):
    """base + r*k as an expression, k a plain number (a cosine or sine)."""
    k = round(k, 12)
    if k == 0:
        return base
    b = "" if _fmt(base) == "0" else P(base)
    if abs(k) == 1:
        term = P(r)
    else:
        term = "%s*%s" % (P(r), repr(abs(k)))
    if not b:
        return term if k > 0 else "-" + term
    return "%s%s%s" % (b, "+" if k > 0 else "-", term)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


class Design:
    def __init__(self, name):
        self.name = name
        self.params = {}          # name -> dict(expr, comment, unit, favorite)
        self.values = {}          # name -> float, as SolidCraft would evaluate it
        self.cmds = []            # the command script, without parameters (they go first)
        self.names = set()        # feature and sketch names: SolidCraft wants them unique
        self.bodies = {}          # body name -> component name
        self.component_name = None
        self.suppressed = []      # features to suppress at the end
        self.prints = {}          # body -> (point on its print face, STL file name)
        self.configs = {}         # configuration name -> features it brings back from suppressed

    # ------------------------------------------------------------ parameters
    def param(self, name, expr, comment, unit="mm", favorite=True):
        """Add a parameter: a number (in `unit`) or an expression of parameters added before it."""
        if name in self.params:
            raise ValueError("parameter %s added twice" % name)
        if isinstance(expr, (int, float)):
            text = _fmt(expr) + (" mm" if unit == "mm" else "")
        else:
            text = expr
        self.params[name] = {"expr": text, "comment": comment, "unit": unit, "favorite": favorite}
        self.values[name] = self.ev(text, unit_of=name)
        return name

    def ev(self, expr, unit_of=None):
        """The value of an expression, in mm (lengths) or degrees (angles), as SolidCraft evaluates it."""
        if isinstance(expr, (int, float)):
            return float(expr)
        text = UNITS.sub("", expr)
        env = dict(self.values)
        env.update(sqrt=math.sqrt, abs=abs, min=min, max=max, pi=math.pi,
                   tan=lambda a: math.tan(math.radians(a)), sin=lambda a: math.sin(math.radians(a)),
                   cos=lambda a: math.cos(math.radians(a)),
                   atan=lambda x: math.degrees(math.atan(x)))
        try:
            return float(eval(text, {"__builtins__": {}}, env))
        except Exception as e:
            raise ValueError("can't evaluate %r%s: %s" % (expr, " for " + unit_of if unit_of else "", e))

    # ------------------------------------------------------------ structure
    def _name(self, name):
        if name in self.names:
            raise ValueError("feature or sketch name used twice: %s" % name)
        self.names.add(name)
        return name

    def raw(self, command, **params):
        self.cmds.append({"command": command, "params": params})

    def component(self, name, grounded=False):
        """Start a component (a part of the assembly); its features follow until the next one."""
        self.raw("component.activate", component="root")
        self.raw("component.create", name=name, grounded=grounded)
        self.component_name = name

    # ------------------------------------------------------------ sketches
    def sketch(self, name, origin, x_dir=(1, 0, 0), y_dir=(0, 1, 0)):
        return Sketch(self, self._name(name), origin, x_dir, y_dir)

    # ------------------------------------------------------------ features
    def _scope(self, op, body):
        if op == "new":
            self.bodies[body] = self.component_name
            return {"body_name": body}
        return {"targets": [body]}

    def extrude(self, name, sketch, distance, op, body, direction="positive", taper=None):
        """Extrude a finished sketch. direction is positive or negative along the sketch normal, or a
        world direction such as (0, 0, 1), which picks the sign from the sketch's normal."""
        if isinstance(direction, tuple):
            n = sketch.normal
            dot = sum(a * b for a, b in zip(n, direction))
            if abs(dot) < 0.999:
                raise ValueError("%s: extrude direction %s is not along the sketch normal %s" % (name, direction, n))
            direction = "positive" if dot > 0 else "negative"
        p = {"sketch": sketch.name, "distance": _fmt(distance), "operation": op, "direction": direction,
             "name": self._name(name)}
        if taper is not None:
            p["taper"] = _fmt(taper)
        p.update(self._scope(op, body))
        self.raw("solid.extrude", **p)
        return name

    def loft(self, name, sketches, op, body):
        p = {"sections": [{"sketch": s.name} for s in sketches], "operation": op, "name": self._name(name)}
        p.update(self._scope(op, body))
        self.raw("solid.loft", **p)
        return name

    def box(self, name, body, corner, length, width, height, op="cut"):
        p = {"corner": [_fmt(c) for c in corner], "length": _fmt(length), "width": _fmt(width),
             "height": _fmt(height), "operation": op, "name": self._name(name)}
        p.update(self._scope(op, body))
        self.raw("solid.box", **p)
        return name

    def cylinder(self, name, body, base, diameter, height, axis="Z", op="cut"):
        """A cylinder from the centre of its base along axis ("X", "Y", "Z" or a vector)."""
        p = {"base": [_fmt(c) for c in base], "diameter": _fmt(diameter), "height": _fmt(height),
             "axis": axis if isinstance(axis, str) else list(axis), "operation": op, "name": self._name(name)}
        p.update(self._scope(op, body))
        self.raw("solid.cylinder", **p)
        return name

    def chamfer(self, name, body, edges, distance):
        self.raw("solid.chamfer", body=body, edges=[[round(self.ev(c), 4) for c in e] for e in edges],
                 distance=_fmt(distance), name=self._name(name))
        return name

    def fillet(self, name, body, edges, radius, overflow="roll_past"):
        """Round edges picked by a point on each. roll_past (the way fillets built before 0.6x) lets a
        round run over a short face beside it; keep_edges, the new default, fails there when the
        design's parameters change and the faces beside the edge get narrower."""
        self.raw("solid.fillet", body=body, edges=[[round(self.ev(c), 4) for c in e] for e in edges],
                 radius=_fmt(radius), overflow=overflow, name=self._name(name))
        return name

    def suppress(self, feature, config=None):
        """Suppress a feature in the default build; a configuration name brings it back in that row."""
        self.suppressed.append(feature)
        if config:
            self.configs.setdefault(config, []).append(feature)

    def look(self, bodies, colour, name):
        self.raw("appearance.assign", bodies=list(bodies), color=colour, name=name)

    def print_on(self, body, point, stl):
        """Mark the face a part prints on (a point on it), and the STL it is written to."""
        self.prints[body] = ([round(self.ev(c), 4) for c in point], stl)

    # ------------------------------------------------------------ output
    def script(self, save_as=None, stl_dir=None, step=None):
        cmds = []
        for n, p in self.params.items():
            q = {"name": n, "expression": p["expr"], "comment": p["comment"]}
            if p["unit"] != "mm":
                q["unit"] = p["unit"]
            if not p["favorite"]:
                q["favorite"] = False
            cmds.append({"command": "parameters.add", "params": q})
        cmds += self.cmds
        cmds.append({"command": "component.activate", "params": {"component": "root"}})
        if self.suppressed:
            cmds.append({"command": "timeline.suppress", "params": {"features": self.suppressed,
                                                                    "suppressed": True}})
        if self.configs:
            for f in sorted({f for fs in self.configs.values() for f in fs}):
                cmds.append({"command": "config.column", "params": {"feature": f}})
            cmds.append({"command": "config.row", "params": {"name": "Default", "reply": "short"}})
            for name, fs in self.configs.items():
                cmds.append({"command": "config.row", "params": {"name": name, "from": "Default", "reply": "short",
                                                                 "values": {f: "false" for f in fs}}})
            cmds.append({"command": "config.activate", "params": {"row": "Default"}})
        for body, (pt, stl) in self.prints.items():
            cmds.append({"command": "body.print_face", "params": {"body": body, "point": pt}})
        if save_as:
            cmds.append({"command": "file.save", "params": {"path": save_as}})
        if step:
            cmds.append({"command": "file.export_step", "params": {"path": step}})
        if stl_dir:
            for body, (pt, stl) in self.prints.items():
                cmds.append({"command": "file.export_stl",
                             "params": {"path": "%s/%s.stl" % (stl_dir, stl), "bodies": [body],
                                        "lay_on_print_faces": True, "chord": 0.05}})
        return {"commands": cmds}

    def write(self, path, **kw):
        with open(path, "w") as f:
            json.dump(self.script(**kw), f, indent=1)


class Sketch:
    """A closed outline on a placed plane. Points are (x, y) in the plane, each a number or expression."""

    def __init__(self, design, name, origin, x_dir, y_dir):
        self.d, self.name = design, name
        self.origin, self.x_dir, self.y_dir = origin, x_dir, y_dir
        self.normal = cross(x_dir, y_dir)
        design.raw("sketch.create", name=name,
                   plane={"origin": [_fmt(c) for c in origin], "x_dir": list(x_dir), "y_dir": list(y_dir)})
        self.open = True

    def _pt(self, p):
        return [_fmt(p[0]), _fmt(p[1])]

    def line(self, *points, closed=False):
        self.d.raw("sketch.line", points=[self._pt(p) for p in points], **({"closed": True} if closed else {}))
        return self

    def poly(self, *points):
        return self.line(*points, closed=True)

    def arc(self, start, end, centre, r=None):
        """An arc counter-clockwise from start to end about centre. Give its radius r as an expression and
        the through point SolidCraft keeps is written as an expression too (centre + r at the mid angle),
        so the arc follows the parameters when they are changed in the design. Without r the through
        point is a fixed number: fine for a traced outline whose ends move only a little."""
        ev = self.d.ev
        s, e, c = [(ev(p[0]), ev(p[1])) for p in (start, end, centre)]
        a0 = math.atan2(s[1] - c[1], s[0] - c[0])
        a1 = math.atan2(e[1] - c[1], e[0] - c[0])
        while a1 <= a0:
            a1 += 2 * math.pi
        mid = (a0 + a1) / 2
        if r is not None:
            through = [_along(centre[0], r, math.cos(mid)), _along(centre[1], r, math.sin(mid))]
        else:
            rr = math.hypot(s[0] - c[0], s[1] - c[1])
            through = [round(c[0] + rr * math.cos(mid), 6), round(c[1] + rr * math.sin(mid), 6)]
        self.d.raw("sketch.arc.three_point", start=self._pt(start), end=self._pt(end), through=self._pt(through))
        return self

    def arc3(self, start, through, end):
        """An arc through three points, each an expression."""
        self.d.raw("sketch.arc.three_point", start=self._pt(start), end=self._pt(end), through=self._pt(through))
        return self

    def rounded_rect(self, x0, y0, w, h, r):
        """A rectangle from (x0, y0), w by h, its corners rounded to r (all expressions). r may be 0."""
        X1, Y1 = "%s+%s" % (P(x0), P(w)), "%s+%s" % (P(y0), P(h))
        if self.d.ev(r) <= 0:
            return self.poly((x0, y0), (X1, y0), (X1, Y1), (x0, Y1))
        xa, xb = "%s+%s" % (P(x0), P(r)), "%s-%s" % (X1, P(r))
        ya, yb = "%s+%s" % (P(y0), P(r)), "%s-%s" % (Y1, P(r))
        self.line((xa, y0), (xb, y0))
        self.arc((xb, y0), (X1, ya), (xb, ya), r)
        self.line((X1, ya), (X1, yb))
        self.arc((X1, yb), (xb, Y1), (xb, yb), r)
        self.line((xb, Y1), (xa, Y1))
        self.arc((xa, Y1), (x0, yb), (xa, yb), r)
        self.line((x0, yb), (x0, ya))
        self.arc((x0, ya), (xa, y0), (xa, ya), r)
        return self

    def circle(self, centre, diameter):
        self.d.raw("sketch.circle.center", center=self._pt(centre), diameter=_fmt(diameter))
        return self

    def done(self):
        self.d.raw("sketch.finish")
        self.open = False
        return self
