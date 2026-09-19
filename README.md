# Hex Data Parser & Register Viewer

A small Python tool that decodes a raw byte stream against a register map and prints the result as named, typed fields — the kind of step you'd reach for when inspecting a memory dump or a captured register readout without wiring up a full debugger.

## What it does

Given a byte stream and a JSON register map (name, offset, length, type per field), it decodes each field and produces both a readable table and a JSON export.

```
$ python parser.py

Parsed Register Fields
------------------------------------------------------------------------
Name                 Offset Length       Type                Value
------------------------------------------------------------------------
vendor_id                 0      2        hex                    ABCD
temperature                2      2     uint16                      30
voltage                    4      2     uint16                    4000
status_flags               6      1        hex                      05
module_type                7      1      uint8                       2

Exported parsed output to parsed_output.json
```

## Design

The field layout lives entirely in `register_map.json` — the parser has no hardcoded knowledge of what fields exist. Each entry declares a `name`, `offset`, `length`, and `type`; `parse_field()` slices the byte stream by offset/length and decodes it according to type (`hex`, `uint8`, `uint16`). Adding, removing, or reordering fields means editing the map, not the code, and out-of-range or malformed fields fail with a specific error naming the field rather than a raw slicing exception.

## Files

| File | Purpose |
|---|---|
| `parser.py` | byte loading, field decoding, table printing, JSON export |
| `register_map.json` | field schema (offset/length/type per field) |
| `sample_hex.txt` | example raw byte stream |

## Run it

```
python parser.py
```

## Why I built it

I wanted something closer to low-level/hardware data handling than a typical scripting exercise — this is the shape of tool that's actually useful when you're staring at a register dump and need it translated into something you can reason about.
