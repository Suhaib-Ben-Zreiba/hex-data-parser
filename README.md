# Hex Data Parser and Register Viewer

## Overview
This project reads raw hexadecimal byte data from a text file, maps byte ranges to named register fields, and converts the data into human-readable values.

## Features
- Parses raw hexadecimal byte streams
- Uses a JSON register map with offsets, lengths, and field types
- Supports hex, uint8, and uint16 field decoding
- Prints a readable register table
- Exports parsed output to JSON

## Why I built it
I wanted a project that is closer to low-level systems and hardware data handling. This tool takes raw byte-oriented input and translates it into structured information, which is useful for inspection, troubleshooting, and validation.

## Files
- `parser.py` - parsing and output logic
- `register_map.json` - field definitions
- `sample_hex.txt` - sample raw input
- `parsed_output.json` - generated output after running the parser

## How to run
Use:

python parser.py

## Example
Input:
AB CD 00 1E 0F A0 05 02

Output fields:
- vendor_id = ABCD
- temperature = 30
- voltage = 4000
- status_flags = 05
- module_type = 2
