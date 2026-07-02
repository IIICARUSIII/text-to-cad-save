"""Text-to-CAD router test: L-shaped stepper motor mounting bracket.

Units are millimeters. Origin is centered on the base plate footprint. The
base bottom is at Z=0 and the rear long edge of the base is at Y=+25. The
vertical plate's rear face is flush with that rear long edge.
"""

from __future__ import annotations

import platform
import sys
import types


def _prepare_build123d_runtime() -> None:
    """Avoid optional font and 3MF initialization issues on this Windows host."""

    if "lib3mf" not in sys.modules:
        module = types.ModuleType("lib3mf")
        enum = type(
            "EnumStub",
            (),
            {
                "MicroMeter": 1,
                "MilliMeter": 2,
                "CentiMeter": 3,
                "Inch": 4,
                "Foot": 5,
                "Meter": 6,
                "Other": 10,
                "Model": 11,
                "Support": 12,
                "SolidSupport": 13,
            },
        )
        meta = type(
            "Lib3MFMeta",
            (type,),
            {"__getattr__": lambda cls, name: type(name, (), {})},
        )
        module.Lib3MF = meta(
            "Lib3MF",
            (),
            {"__file__": "lib3mf_stub.py", "ModelUnit": enum, "ObjectType": enum},
        )
        sys.modules["lib3mf"] = module

    # The model does not use text, but build123d scans Windows fonts at import.
    platform.system = lambda: "Linux"  # type: ignore[assignment]


_prepare_build123d_runtime()

from build123d import Align, Box, Cylinder, Pos, Rot, chamfer  # noqa: E402


BASE_WIDTH = 80.0
BASE_DEPTH = 50.0
BASE_THICKNESS = 8.0

WALL_WIDTH = 80.0
WALL_HEIGHT = 45.0
WALL_THICKNESS = 8.0

EDGE_CHAMFER = 1.0

M5_CLEARANCE_DIAMETER = 5.5
M3_CLEARANCE_DIAMETER = 3.4
MOTOR_CENTER_DIAMETER = 22.0

BASE_HOLE_EDGE_OFFSET = 8.0
MOTOR_HOLE_PATTERN = 30.0

REAR_EDGE_Y = BASE_DEPTH / 2.0
WALL_CENTER_Y = REAR_EDGE_Y - WALL_THICKNESS / 2.0
WALL_CENTER_Z = BASE_THICKNESS + WALL_HEIGHT / 2.0
MOTOR_CENTER_Z = WALL_CENTER_Z

BASE_HOLE_CENTERS = tuple(
    (sx * (BASE_WIDTH / 2.0 - BASE_HOLE_EDGE_OFFSET), sy * (BASE_DEPTH / 2.0 - BASE_HOLE_EDGE_OFFSET))
    for sx in (-1.0, 1.0)
    for sy in (-1.0, 1.0)
)

MOTOR_M3_HOLE_CENTERS = tuple(
    (sx * MOTOR_HOLE_PATTERN / 2.0, MOTOR_CENTER_Z + sz * MOTOR_HOLE_PATTERN / 2.0)
    for sx in (-1.0, 1.0)
    for sz in (-1.0, 1.0)
)


def gen_step():
    """Return a monolithic bracket with base holes and a NEMA-style mount."""

    base = Pos(0.0, 0.0, BASE_THICKNESS / 2.0) * Box(
        BASE_WIDTH,
        BASE_DEPTH,
        BASE_THICKNESS,
        align=(Align.CENTER, Align.CENTER, Align.CENTER),
    )
    wall = Pos(0.0, WALL_CENTER_Y, WALL_CENTER_Z) * Box(
        WALL_WIDTH,
        WALL_THICKNESS,
        WALL_HEIGHT,
        align=(Align.CENTER, Align.CENTER, Align.CENTER),
    )
    bracket = base + wall
    bracket = chamfer(bracket.edges(), length=EDGE_CHAMFER)

    for x_pos, y_pos in BASE_HOLE_CENTERS:
        bracket -= Pos(x_pos, y_pos, BASE_THICKNESS / 2.0) * Cylinder(
            radius=M5_CLEARANCE_DIAMETER / 2.0,
            height=BASE_THICKNESS + 4.0,
            align=(Align.CENTER, Align.CENTER, Align.CENTER),
        )

    wall_cut_length = WALL_THICKNESS + 4.0
    bracket -= Pos(0.0, WALL_CENTER_Y, MOTOR_CENTER_Z) * Rot(90.0, 0.0, 0.0) * Cylinder(
        radius=MOTOR_CENTER_DIAMETER / 2.0,
        height=wall_cut_length,
        align=(Align.CENTER, Align.CENTER, Align.CENTER),
    )

    for x_pos, z_pos in MOTOR_M3_HOLE_CENTERS:
        bracket -= Pos(x_pos, WALL_CENTER_Y, z_pos) * Rot(90.0, 0.0, 0.0) * Cylinder(
            radius=M3_CLEARANCE_DIAMETER / 2.0,
            height=wall_cut_length,
            align=(Align.CENTER, Align.CENTER, Align.CENTER),
        )

    bracket.label = "text_to_cad_l_stepper_motor_mount"
    return bracket
