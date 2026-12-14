# Afterimage

Afterimage helps macro authors spot a mode or override that changed between two observations. It shipped in the **v0.2.0 beta**. Capture asks Moonraker for four fields from `gcode_move`. Comparison reads local files and can run with the machine and network offline.

## Try it offline

From the root of the [v0.4.0 source checkout](Installation#install-the-same-version-from-source), with v0.4.0 on your path, run these commands in an interactive shell.

```bash
cd docs/examples/afterimage
klip --compare leaked-before.json leaked-after.json
klip --compare restored-before.json restored-after.json
klip --compare leaked-before.json mixed-after.json
klip --compare rounding-before.json rounding-after.json
```

The four exits are 10, 0, 11 and 10, respectively. The first two pairs come from a software-MCU exercise. The mixed pair adds synthetic missingness. The rounding pair uses two decimal values observed during simulator review. Each pair has a matching text transcript in the tagged checkout. [Tagged example files](https://github.com/danielbrownjr/klipipe/tree/v0.4.0/docs/examples/afterimage)

## Capture before and after

Use a controlled test instance. Set the same connection options for both commands. If using the example below, the development instance must be on loopback. Check that each capture exits successfully before consuming its file. Shell redirection creates or truncates the file before Klipipe runs.

```bash
klip --snapshot modes > before.json
# Exercise the macro through its normal interface and wait for the chosen sampling point.
klip --snapshot modes > after.json
klip --compare before.json after.json
```

Capture sends a single `printer.objects.query` for these fields and submits no G-code.

| Field | Interpretation |
| --- | --- |
| `absolute_coordinates` | Boolean coordinate mode |
| `absolute_extrude` | Boolean extrusion mode |
| `speed_factor` | Speed override ratio, so 0.85 means 85% |
| `extrude_factor` | Extrusion override ratio |

Capture emits a JSON object with schema version 1, preset `modes`, local UTC time `captured_at` and a `fields` object. Each field has an `available` boolean. Only available fields have a `value`. Omitted or invalid field data can produce a valid snapshot with missing observations. A failed query or invalid response structure is a capture error. The snapshot deadline defaults to five seconds, separate from the WebSocket open deadline. Capture can exit 0 with unavailable fields, 3 on query/session failure, or 4 on authorization rejection. Local I/O and argument errors use 1 and 2 respectively.

## Read the comparison

The operands are ordered before, then after. Comparison validates the schema and accepts regular UTF-8 JSON files up to 64 KiB each. It compares field values exactly, regardless of the capture timestamp. Small numeric differences can be annotated as consistent with floating-point rounding and still count as changes.

| Exit | Interpretation |
| ---: | --- |
| 0 | All four fields available and equal |
| 10 | All four available with at least one difference |
| 11 | At least one unavailable field. Known changes still appear. |
| 2 | Invalid arguments, malformed snapshots, or unsupported schema |
| 1 | Local file or output error |

A mixed result can read like this.

```text
gcode_move.speed_factor: 0.85 -> 0.5
gcode_move.extrude_factor: unavailable in after
1 changed, 2 equal, 1 unavailable
```

## Diagnose a suspected state leak

Record the macro revision, starting modes and non-default override values, and the actions between samples. Repeat with the same starting values after a fix. A useful issue report gives the expected behavior, the two sanitized snapshots, and the diff. Code that calls Afterimage under `set -e` should handle exits 10 and 11 explicitly as comparison results.

These observations cover four runtime fields at two instants. They omit the printer's configuration files and unrelated state. Other clients, restarts and delayed work can affect the result. A temporary change may disappear before the second sample. Establishing causation or physical safety requires independent evidence.

[Output Formats and Exit Codes](Output-Formats-and-Exit-Codes) · [Afterimage qualification](https://github.com/danielbrownjr/klipipe/blob/v0.2.0/docs/AFTERIMAGE-QUALIFICATION.md)
