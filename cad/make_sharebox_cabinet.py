"""Build the full Sharebox cabinet as one STEP file.

Columns share 8 mm walls. Doors are closed. Cavity depth is 100 mm for
every opening, so the front face is flat. The loose templates in
sharebox_cell_standard.step are left unchanged.

Open in Fusion: File → Open → sharebox_cabinet.step
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import make_sharebox_cell as cell

PLINTH = 80.0
HEADER = 420.0
CAVITY_D = 100.0
SCREEN_W = 600.0
SCREEN_H = 340.0
SCREEN = (0.12, 0.14, 0.18)

# name, size key in CELLS, count from the bottom
COLUMNS = (
    ("pencil", "pencil", 6),
    ("pen", "pen", 6),
    ("mask", "mask", 4),
    ("sanitary", "sanitary", 4),
    ("tissue", "tissue", 4),
    ("notes", "notes", 3),
    ("charger", "charger", 6),
    ("power_bank", "power_bank", 4),
    ("calculator", "calculator", 3),
    ("usb", "usb", 2),
    ("tool_kit", "tool_kit", 3),
    ("umbrella", "umbrella", 4),
    ("water", "drink", 4),
    ("sparkling", "drink", 4),
    ("tea", "drink", 4),
)

HARDWARE = {
    "hinge_axis",
    "hinge_cap_lower",
    "hinge_cap_upper",
    "door",
    "hinge_knuckle_lower",
    "hinge_knuckle_upper",
    "lock_body",
    "lock_bolt",
    "strike_plate",
    "bolt_target",
}


def stack_height(count, inner_h):
    return count * inner_h + (count + 1) * cell.WALL


def aabb(origin, axis_x, axis_y, axis_z):
    return (
        origin[0],
        origin[1],
        origin[2],
        origin[0] + axis_x[0],
        origin[1] + axis_y[1],
        origin[2] + axis_z[2],
    )


def hits(a, b):
    return (
        a[0] < b[3] - 0.02
        and b[0] < a[3] - 0.02
        and a[1] < b[4] - 0.02
        and b[1] < a[4] - 0.02
        and a[2] < b[5] - 0.02
        and b[2] < a[5] - 0.02
    )


def shift(bounds, dx, dz):
    origin, axis_x, axis_y, axis_z = cell.frame(*bounds)
    return (cell.add(origin, (dx, 0.0, dz)), axis_x, axis_y, axis_z)


def add_solid(solids, name, color, box_frame):
    box = aabb(*box_frame)
    for other_name, _color, other in solids:
        if hits(box, aabb(*other)):
            raise ValueError(f"{name} intersects {other_name}")
    solids.append((name, color, box_frame))


def build():
    sizes = {name: (width, height, depth) for name, width, height, depth in cell.CELLS}
    columns = []
    for name, size_key, count in COLUMNS:
        inner_w, inner_h, _depth = sizes[size_key]
        columns.append(
            {
                "name": name,
                "inner_w": inner_w,
                "inner_h": inner_h,
                "count": count,
                "height": stack_height(count, inner_h),
            }
        )

    wall = cell.WALL
    x = 0.0
    for index, column in enumerate(columns):
        column["wall_x"] = x
        column["cavity_x"] = x + wall
        x += wall + column["inner_w"]
        if index == len(columns) - 1:
            x += wall
    total_w = x
    locker_h = max(column["height"] for column in columns)
    total_h = PLINTH + locker_h + HEADER
    back_y0 = cell.FRONT + CAVITY_D
    back_y1 = back_y0 + wall
    header_z = PLINTH + locker_h

    step = cell.Step()
    context = step.add("APPLICATION_CONTEXT('core data for automotive mechanical design processes')")
    step.add(
        f"APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,#{context})"
    )
    product_context = step.add(f"PRODUCT_CONTEXT('',#{context},'mechanical')")
    product = step.add(
        "PRODUCT('sharebox_cabinet','sharebox_cabinet',"
        "'full cabinet, doors closed, millimetres',(#{product_context}))"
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

    solids = []

    def box(name, color, x0, y0, z0, x1, y1, z1):
        add_solid(solids, name, color, cell.frame(x0, y0, z0, x1, y1, z1))

    box("plinth", cell.GRAY, 0, 0, 0, total_w, back_y1, PLINTH)
    box("side_left", cell.GRAY, 0, cell.FRONT, PLINTH, wall, back_y0, header_z)
    box("side_right", cell.GRAY, total_w - wall, cell.FRONT, PLINTH, total_w, back_y0, header_z)
    box("back", cell.GRAY, 0, back_y0, PLINTH, total_w, back_y1, header_z)
    box("header", cell.GRAY, 0, wall, header_z, total_w, back_y1, total_h)

    screen_x = (total_w - SCREEN_W) / 2.0
    screen_z = header_z + (HEADER - SCREEN_H) / 2.0
    box("screen", SCREEN, screen_x, 0, screen_z, screen_x + SCREEN_W, wall, screen_z + SCREEN_H)

    for index, column in enumerate(columns):
        if index < len(columns) - 1:
            top = PLINTH + max(column["height"], columns[index + 1]["height"])
            div_x = column["cavity_x"] + column["inner_w"]
            box(
                f"divider_{index + 1}",
                cell.GRAY,
                div_x,
                cell.FRONT,
                PLINTH,
                div_x + wall,
                back_y0,
                top,
            )
        z = PLINTH
        pitch = column["inner_h"] + wall
        for shelf in range(column["count"] + 1):
            box(
                f"{column['name']}_shelf_{shelf}",
                cell.GRAY,
                column["cavity_x"],
                cell.FRONT,
                z,
                column["cavity_x"] + column["inner_w"],
                back_y0,
                z + wall,
            )
            z += pitch

        parts, _hinge = cell.cell_parts(column["inner_w"] + 2 * wall, column["inner_h"] + 2 * wall, CAVITY_D)
        for opening in range(column["count"]):
            z_off = PLINTH + opening * pitch
            for part_name, color, _swing, bounds in parts:
                if part_name not in HARDWARE:
                    continue
                if part_name == "lock_bolt":
                    x0, _y0, z0, x1, y1, z1 = bounds
                    bounds = (x0, cell.DOOR_THICK + 3.9, z0, x1, y1, z1)
                door_z0 = cell.DOOR_MARGIN
                door_z1 = column["inner_h"] + 2 * cell.WALL - cell.DOOR_MARGIN
                if part_name == "hinge_cap_lower":
                    x0, y0, _z0, x1, y1, _z1 = bounds
                    bounds = (x0, y0, door_z0 + 0.2, x1, y1, door_z0 + 3.0)
                elif part_name == "hinge_cap_upper":
                    x0, y0, _z0, x1, y1, _z1 = bounds
                    bounds = (x0, y0, door_z1 - 3.0, x1, y1, door_z1 - 0.2)
                elif part_name == "hinge_axis":
                    x0, y0, _z0, x1, y1, _z1 = bounds
                    bounds = (x0, y0, door_z0 + 3.2, x1, y1, door_z1 - 3.2)
                elif part_name == "door":
                    x0, y0, z0, _x1, y1, z1 = bounds
                    bounds = (x0, y0, z0, column["inner_w"] + 10.0, y1, z1)
                add_solid(
                    solids,
                    f"{column['name']}_{opening + 1}_{part_name}",
                    color,
                    shift(bounds, column["wall_x"], z_off),
                )

    doors = sum(1 for name, _color, _frame in solids if name.endswith("_door"))
    if doors != 61:
        raise ValueError(f"expected 61 doors, found {doors}")
    if abs(total_w - 2313.0) > 0.1 or abs(total_h - 1740.0) > 0.1:
        raise ValueError(f"cabinet size {total_w:.1f} x {total_h:.1f} does not match the plan")

    solid_ids = []
    styled = []
    for name, color, box_frame in solids:
        solid_id = cell.add_oriented_box(step, name, *box_frame)
        solid_ids.append(solid_id)
        styled.append(cell.add_color(step, solid_id, color))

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
    return step, total_w, back_y1, total_h, doors, len(solids)


def main():
    step, width, depth, height, doors, count = build()
    out = Path(__file__).with_name("sharebox_cabinet.step")
    text = step.text().replace(
        "FILE_NAME('sharebox_cell_standard.step'",
        "FILE_NAME('sharebox_cabinet.step'",
        1,
    )
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out}")
    print(f"size {width:.1f} x {depth:.1f} x {height:.1f} mm")
    print(f"doors {doors}")
    print(f"solids {count}")


if __name__ == "__main__":
    main()
