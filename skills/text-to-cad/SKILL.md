---
name: text-to-cad
description: Unified router for CAD Skills. Use when the user asks for $text-to-cad, text-to-cad, CAD generation, STEP/STL/3MF/GLB/DXF/G-code, CAD Viewer previews, robot URDF/SRDF/SDF files, Bambu handoffs, SendCutSend checks, implicit CAD, or off-the-shelf STEP parts, and Codex should choose the correct CAD Skills workflow automatically.
---

# Text to CAD

Use this skill as the single entry point for the CAD Skills library. Classify
the user's deliverable, then use the most specific downstream skill. Do not
duplicate downstream instructions; route to the owning skill and follow that
skill's workflow, validation, safety gates, and viewer handoff rules.

## Routing

Choose the first matching route:

| User intent | Use |
| --- | --- |
| 3D CAD part or assembly, STEP/STP, STL, 3MF, native GLB, selector refs, measurements, mating, snapshots | `$cad` |
| Open or preview an explicit CAD, DXF, robot, G-code, or implicit CAD file | `$cad-viewer` |
| 2D drawing, flat pattern, profile, panel, gasket, laser/waterjet/router cut layout, DXF | `$dxf` |
| Find or download off-the-shelf STEP files for screws, bearings, motors, connectors, or purchasable components | `$step-parts` |
| URDF robot structure: links, joints, axes, limits, inertials, meshes | `$urdf` |
| MoveIt2 SRDF semantics: planning groups, group states, end effectors, disabled collisions | `$srdf` |
| SDF or SDFormat simulator model/world, Gazebo-oriented description | `$sdf` |
| Slice a mesh into plain FDM G-code, discover slicers, validate G-code | `$gcode` |
| Bambu Lab local-network dry-run, upload, start, pause, cancel, status, or serial discovery after G-code exists | `$bambu-labs` |
| SendCutSend manufacturing preflight for DXF or STEP/STP upload candidates | `$sendcutsend` |
| Browser-native signed-distance-field implicit CAD, `.implicit.js`, `.implicit.mjs` | `$implicit-cad` |

## Multi-Step Requests

For requests with several deliverables, chain the owning skills in dependency
order. Examples:

- "Create a STEP and show it" routes to `$cad`, then `$cad-viewer`.
- "Create a part and slice it" routes to `$cad`, exports a mesh if needed, then
  `$gcode`.
- "Create G-code and send it to my Bambu printer" routes to `$gcode`, then
  `$bambu-labs`; never bypass `$bambu-labs` confirmation and dry-run rules.
- "Create a robot and MoveIt groups" routes to `$urdf`, then `$srdf`, then
  `$cad-viewer` when review is requested or required.

## Defaults

- Put durable generated artifacts under `models/` unless the user names another
  path.
- Prefer STEP-first CAD for physical 3D parts unless the user explicitly asks
  for a 2D DXF, implicit CAD, robot-description file, or simulator file.
- When a request is ambiguous between a 3D CAD model and a 2D drawing, ask one
  concise clarification before routing.
- If the user asks to "print" or "start" a real machine, route to the relevant
  manufacturing skill and keep its live-hardware safety rules intact.
- In the final response, name the downstream skill(s) actually used, the
  generated files, and the validation or viewer handoff that actually ran.
