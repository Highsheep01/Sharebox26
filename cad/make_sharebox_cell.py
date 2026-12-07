"""Write every Sharebox cell template into one coloured STEP file.

Cells sit side by side. They are not stacked into the cabinet. Each cavity
size is the inside width x height x depth in millimetres. The door is open
about the left hinge.

  gray   carcass
  blue   door
  yellow hinge axis
  amber  hinge knuckles, they swing with the door
  red    lock body, fixed on the right wall
  orange lock bolt, fixed, pointing at the door
  green  strike plate, on the inside of the door
  lime   bolt target, on the strike plate

Open in Fusion: File → Open → sharebox_cell_standard.step
"""

import math
from pathlib import Path

WALL = 8.0
DOOR_THICK = 6.0
DOOR_GAP = 1.5
DOOR_MARGIN = 4.0
DOOR_ANGLE_DEG = -55.0
CELL_GAP = 70.0

FRONT = DOOR_THICK + DOOR_GAP

# Inside width, height, depth. Drinks share one template.
CELLS = (
    ("pen", 185.0, 100.0, 55.0),
    ("pencil", 220.0, 80.0, 50.0),
    ("tissue", 160.0, 130.0, 100.0),
    ("sanitary", 165.0, 130.0, 65.0),
    ("mask", 200.0, 130.0, 55.0),
    ("notes", 160.0, 130.0, 70.0),
    ("usb", 90.0, 70.0, 50.0),
    ("charger", 150.0, 100.0, 70.0),
    ("power_bank", 170.0, 100.0, 50.0),
    ("calculator", 190.0, 110.0, 50.0),
    ("tool_kit", 110.0, 240.0, 90.0),
    ("umbrella", 100.0, 300.0, 100.0),
    ("drink", 95.0, 260.0, 95.0),
)

GRAY = (0.62, 0.64, 0.67)
BLUE = (0.18, 0.42, 0.78)
YELLOW = (0.95, 0.78, 0.12)
AMBER = (0.90, 0.52, 0.08)
RED = (0.78, 0.14, 0.16)
ORANGE = (0.98, 0.48, 0.08)
GREEN = (0.12, 0.62, 0.34)
LIME = (0.62, 0.86, 0.18)


def fmt(value):
    return f"{value:.6f}"


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def mul(a, scale):
    return (a[0] * scale, a[1] * scale, a[2] * scale)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def length(a):
    return math.sqrt(dot(a, a))


def unit(a):
    return mul(a, 1.0 / length(a))


class Step:
    def __init__(self):
        self.lines = []

    def add(self, body):
        index = len(self.lines) + 1
        self.lines.append(f"#{index}={body};")
        return index

    def text(self):
        header = "\n".join(
            [
                "ISO-10303-21;",
                "HEADER;",
                "FILE_DESCRIPTION(('Sharebox standard cell, door open, millimetres'),'2;1');",
                "FILE_NAME('sharebox_cell_standard.step','2026-12-07T00:00:00',('Sharebox26'),(''),'Sharebox26','Sharebox26','');",
                "FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }'));",
                "ENDSEC;",
                "DATA;",
            ]
        )
        return header + "\n" + "\n".join(self.lines) + "\nENDSEC;\nEND-ISO-10303-21;\n"


def add_oriented_box(step, name, origin, axis_x, axis_y, axis_z):
    order = (
        (0, 0, 0),
        (1, 0, 0),
        (1, 1, 0),
        (0, 1, 0),
        (0, 0, 1),
        (1, 0, 1),
        (1, 1, 1),
        (0, 1, 1),
    )
    corners = []
    for i, j, k in order:
        corners.append(add(origin, add(add(mul(axis_x, i), mul(axis_y, j)), mul(axis_z, k))))

    points = [
        step.add(f"CARTESIAN_POINT('',({fmt(x)},{fmt(y)},{fmt(z)}))") for x, y, z in corners
    ]
    vertices = [step.add(f"VERTEX_POINT('',#{point})") for point in points]
    pairs = (
        (0, 1),
        (1, 2),
        (2, 3),
        (3, 0),
        (4, 5),
        (5, 6),
        (6, 7),
        (7, 4),
        (0, 4),
        (1, 5),
        (2, 6),
        (3, 7),
    )
    edges = {}
    for start, end in pairs:
        direction = sub(corners[end], corners[start])
        edge_length = length(direction)
        if edge_length < 1e-6:
            raise ValueError(f"{name} has a zero-length edge")
        direction_id = step.add(
            "DIRECTION('',("
            + ",".join(fmt(item / edge_length) for item in direction)
            + "))"
        )
        vector = step.add(f"VECTOR('',#{direction_id},{fmt(edge_length)})")
        sx, sy, sz = corners[start]
        origin_id = step.add(f"CARTESIAN_POINT('',({fmt(sx)},{fmt(sy)},{fmt(sz)}))")
        line = step.add(f"LINE('',#{origin_id},#{vector})")
        edges[(start, end)] = step.add(
            f"EDGE_CURVE('',#{vertices[start]},#{vertices[end]},#{line},.T.)"
        )

    loops = (
        (0, 3, 2, 1),
        (4, 5, 6, 7),
        (0, 1, 5, 4),
        (2, 3, 7, 6),
        (0, 4, 7, 3),
        (1, 2, 6, 5),
    )
    faces = []
    for loop in loops:
        oriented = []
        for index, current in enumerate(loop):
            nxt = loop[(index + 1) % 4]
            if (current, nxt) in edges:
                edge = edges[(current, nxt)]
                sense = ".T."
            else:
                edge = edges[(nxt, current)]
                sense = ".F."
            oriented.append(step.add(f"ORIENTED_EDGE('',*,*,#{edge},{sense})"))
        edge_loop = step.add("EDGE_LOOP('',(" + ",".join(f"#{item}" for item in oriented) + "))")
        bound = step.add(f"FACE_OUTER_BOUND('',#{edge_loop},.T.)")
        ox, oy, oz = corners[loop[0]]
        edge_a = sub(corners[loop[1]], corners[loop[0]])
        edge_b = sub(corners[loop[2]], corners[loop[1]])
        normal = unit(cross(edge_a, edge_b))
        x_axis = unit(edge_a)
        origin_id = step.add(f"CARTESIAN_POINT('',({fmt(ox)},{fmt(oy)},{fmt(oz)}))")
        z_axis = step.add("DIRECTION('',(" + ",".join(fmt(item) for item in normal) + "))")
        x_id = step.add("DIRECTION('',(" + ",".join(fmt(item) for item in x_axis) + "))")
        placement = step.add(f"AXIS2_PLACEMENT_3D('',#{origin_id},#{z_axis},#{x_id})")
        plane = step.add(f"PLANE('',#{placement})")
        faces.append(step.add(f"ADVANCED_FACE('',(#{bound}),#{plane},.T.)"))

    shell = step.add("CLOSED_SHELL('',(" + ",".join(f"#{face}" for face in faces) + "))")
    return step.add(f"MANIFOLD_SOLID_BREP('{name}',#{shell})")


def add_color(step, solid_id, rgb):
    colour = step.add("COLOUR_RGB(''," + ",".join(fmt(channel) for channel in rgb) + ")")
    fill_colour = step.add(f"FILL_AREA_STYLE_COLOUR('',#{colour})")
    fill = step.add(f"FILL_AREA_STYLE('',(#{fill_colour}))")
    surface = step.add(f"SURFACE_STYLE_FILL_AREA(#{fill})")
    side = step.add(f"SURFACE_SIDE_STYLE('',(#{surface}))")
    usage = step.add(f"SURFACE_STYLE_USAGE(.BOTH.,#{side})")
    assignment = step.add(f"PRESENTATION_STYLE_ASSIGNMENT((#{usage}))")
    return step.add(f"STYLED_ITEM('',(#{assignment}),#{solid_id})")


def rotate_z(vector, angle):
    cosine = math.cos(angle)
    sine = math.sin(angle)
    return (
        vector[0] * cosine - vector[1] * sine,
        vector[0] * sine + vector[1] * cosine,
        vector[2],
    )


def obb_from_frame(origin, axis_x, axis_y, axis_z):
    axes = (unit(axis_x), unit(axis_y), unit(axis_z))
    halves = (length(axis_x) / 2.0, length(axis_y) / 2.0, length(axis_z) / 2.0)
    center = add(origin, mul(add(add(axis_x, axis_y), axis_z), 0.5))
    return center, axes, halves


def overlaps_obb(first, second):
    center_a, axes_a, halves_a = first
    center_b, axes_b, halves_b = second
    delta = sub(center_b, center_a)
    tests = list(axes_a) + list(axes_b)
    for i in range(3):
        for j in range(3):
            direction = cross(axes_a[i], axes_b[j])
            if length(direction) > 1e-8:
                tests.append(unit(direction))
    for direction in tests:
        distance = abs(dot(delta, direction))
        radius_a = sum(halves_a[i] * abs(dot(axes_a[i], direction)) for i in range(3))
        radius_b = sum(halves_b[i] * abs(dot(axes_b[i], direction)) for i in range(3))
        if distance + 0.02 >= radius_a + radius_b:
            return False
    return True


def frame(x0, y0, z0, x1, y1, z1):
    return (
        (x0, y0, z0),
        (x1 - x0, 0.0, 0.0),
        (0.0, y1 - y0, 0.0),
        (0.0, 0.0, z1 - z0),
    )


def shift_x(origin, axis_x, axis_y, axis_z, x_offset):
    return (add(origin, (x_offset, 0.0, 0.0)), axis_x, axis_y, axis_z)


def cell_parts(outer_w, outer_h, inner_d):
    wall = WALL
    hinge_x = DOOR_MARGIN
    hinge_y = DOOR_THICK / 2.0
    mid_z = wall + (outer_h - 2 * wall) / 2.0
    knuckle = min(18.0, (outer_h - 28.0) / 2.0)
    lock_w = min(34.0, outer_w - 2 * wall - 20.0)
    lock_h = min(56.0, outer_h - 2 * wall - 16.0)
    lock_d = min(36.0, inner_d - 18.0)
    lock_x1 = outer_w - wall
    lock_x0 = lock_x1 - lock_w
    lock_y0 = FRONT + 8.0
    lock_z0 = mid_z - lock_h / 2.0
    door_right = outer_w - DOOR_MARGIN
    strike_w = min(40.0, door_right - (hinge_x + 1.9) - 18.0)
    strike_h = min(64.0, outer_h - 2 * DOOR_MARGIN - 16.0)
    parts = [
        ("bottom", GRAY, False, (0, FRONT, 0, outer_w, FRONT + inner_d + wall, wall)),
        ("top", GRAY, False, (0, FRONT, outer_h - wall, outer_w, FRONT + inner_d + wall, outer_h)),
        ("left_wall", GRAY, False, (0, FRONT, wall, wall, FRONT + inner_d + wall, outer_h - wall)),
        ("right_wall", GRAY, False, (outer_w - wall, FRONT, wall, outer_w, FRONT + inner_d + wall, outer_h - wall)),
        ("back", GRAY, False, (wall, FRONT + inner_d, wall, outer_w - wall, FRONT + inner_d + wall, outer_h - wall)),
        ("hinge_axis", YELLOW, False, (hinge_x - 0.4, hinge_y - 0.4, 3.4, hinge_x + 0.4, hinge_y + 0.4, outer_h - 3.4)),
        ("hinge_cap_lower", YELLOW, False, (hinge_x - 1.8, hinge_y - 1.8, 0.4, hinge_x + 1.8, hinge_y + 1.8, 3.2)),
        ("hinge_cap_upper", YELLOW, False, (hinge_x - 1.8, hinge_y - 1.8, outer_h - 3.2, hinge_x + 1.8, hinge_y + 1.8, outer_h - 0.4)),
        ("door", BLUE, True, (hinge_x + 1.9, 0, DOOR_MARGIN, door_right, DOOR_THICK, outer_h - DOOR_MARGIN)),
        ("hinge_knuckle_lower", AMBER, True, (hinge_x + 0.85, 1.2, 12, hinge_x + 1.75, 4.8, 12 + knuckle)),
        ("hinge_knuckle_upper", AMBER, True, (hinge_x + 0.85, 1.2, outer_h - 12 - knuckle, hinge_x + 1.75, 4.8, outer_h - 12)),
        ("lock_body", RED, False, (lock_x0, lock_y0, lock_z0, lock_x1, lock_y0 + lock_d, lock_z0 + lock_h)),
        ("lock_bolt", ORANGE, False, (lock_x0 + 6, 9.2, mid_z - 5, lock_x1 - 8, lock_y0 - 0.6, mid_z + 5)),
        ("strike_plate", GREEN, True, (door_right - 8 - strike_w, DOOR_THICK + 0.25, mid_z - strike_h / 2, door_right - 8, DOOR_THICK + 2.4, mid_z + strike_h / 2)),
        ("bolt_target", LIME, True, (door_right - 16 - strike_w * 0.45, DOOR_THICK + 2.55, mid_z - 8, door_right - 16, DOOR_THICK + 3.7, mid_z + 8)),
    ]
    return parts, hinge_x


def build():
    step = Step()
    context = step.add("APPLICATION_CONTEXT('core data for automotive mechanical design processes')")
    step.add(
        f"APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,#{context})"
    )
    product_context = step.add(f"PRODUCT_CONTEXT('',#{context},'mechanical')")
    product = step.add(
        "PRODUCT('sharebox_cell_templates','sharebox_cell_templates',"
        f"'13 cell templates side by side, door open {DOOR_ANGLE_DEG:.0f} deg',(#{product_context}))"
    )
    formation = step.add(f"PRODUCT_DEFINITION_FORMATION('', '',#{product})")
    def_context = step.add(f"PRODUCT_DEFINITION_CONTEXT('part definition',#{context},'design')")
    definition = step.add(f"PRODUCT_DEFINITION('design','',#{formation},#{def_context})")
    shape = step.add(f"PRODUCT_DEFINITION_SHAPE('', '',#{definition})")

    length_unit = step.add("(\nLENGTH_UNIT()\nNAMED_UNIT(*)\nSI_UNIT(.MILLI.,.METRE.)\n)")
    angle_unit = step.add("(\nPLANE_ANGLE_UNIT()\nNAMED_UNIT(*)\nSI_UNIT($,.RADIAN.)\n)")
    solid_angle = step.add("(\nSOLID_ANGLE_UNIT()\nNAMED_UNIT(*)\nSI_UNIT($,.STERADIAN.)\n)")
    uncertainty = step.add(
        f"UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(0.0001),#{length_unit},"
        "'distance_accuracy_value','confusion accuracy')"
    )
    rep_context = step.add(
        "(\nGEOMETRIC_REPRESENTATION_CONTEXT(3)\n"
        f"GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((#{uncertainty}))\n"
        f"GLOBAL_UNIT_ASSIGNED_CONTEXT((#{length_unit},#{angle_unit},#{solid_angle}))\n"
        "REPRESENTATION_CONTEXT('Context','3D')\n)"
    )

    angle = math.radians(DOOR_ANGLE_DEG)
    hinge_y = DOOR_THICK / 2.0
    cursor = 12.0
    layout = []
    for cell_name, inner_w, inner_h, inner_d in CELLS:
        outer_w = inner_w + 2 * WALL
        outer_h = inner_h + 2 * WALL
        parts, hinge_x = cell_parts(outer_w, outer_h, inner_d)
        layout.append((cell_name, cursor, hinge_x, parts))
        cursor += outer_w + CELL_GAP

    def placed(x_offset, hinge_x, bounds, swing):
        origin, axis_x, axis_y, axis_z = shift_x(*frame(*bounds), x_offset)
        if swing:
            hinge = (x_offset + hinge_x, hinge_y, 0.0)
            origin = add(hinge, rotate_z(sub(origin, hinge), angle))
            axis_x = rotate_z(axis_x, angle)
            axis_y = rotate_z(axis_y, angle)
        return origin, axis_x, axis_y, axis_z

    solids = []
    placed_solids = []
    for cell_name, x_offset, hinge_x, parts in layout:
        for part_name, color, swing, bounds in parts:
            current = placed(x_offset, hinge_x, bounds, swing)
            full_name = f"{cell_name}_{part_name}"
            for other_name, other in placed_solids:
                if overlaps_obb(obb_from_frame(*current), obb_from_frame(*other)):
                    raise ValueError(f"{full_name} intersects {other_name}")
            placed_solids.append((full_name, current))
            solids.append((full_name, color, current))

    solid_ids = []
    styled = []
    for name, color, box_frame in solids:
        solid_id = add_oriented_box(step, name, *box_frame)
        solid_ids.append(solid_id)
        styled.append(add_color(step, solid_id, color))

    origin = step.add("CARTESIAN_POINT('',(0.000000,0.000000,0.000000))")
    z_dir = step.add("DIRECTION('',(0.000000,0.000000,1.000000))")
    x_dir = step.add("DIRECTION('',(1.000000,0.000000,0.000000))")
    placement = step.add(f"AXIS2_PLACEMENT_3D('',#{origin},#{z_dir},#{x_dir})")
    items = ",".join(f"#{item}" for item in solid_ids + [placement])
    brep = step.add(f"ADVANCED_BREP_SHAPE_REPRESENTATION('',({items}),#{rep_context})")
    step.add(f"SHAPE_DEFINITION_REPRESENTATION(#{shape},#{brep})")
    styled_items = ",".join(f"#{item}" for item in styled)
    step.add(
        f"MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION('',({styled_items}),#{rep_context})"
    )
    return step


def main():
    step = build()
    out = Path(__file__).with_name("sharebox_cell_standard.step")
    out.write_text(step.text(), encoding="utf-8")
    print(f"wrote {out}")
    print(f"templates {len(CELLS)}")
    print(" ".join(name for name, *_rest in CELLS))


if __name__ == "__main__":
    main()
