import json
from pathlib import Path

HEX_FILE = "sample_hex.txt"
MAP_FILE = "register_map.json"
OUTPUT_FILE = "parsed_output.json"


def load_hex_bytes(filename: str) -> list[int]:
    raw = Path(filename).read_text(encoding="utf-8").strip()
    tokens = raw.split()

    values = []
    for token in tokens:
        token = token.strip()
        if len(token) != 2:
            raise ValueError(f"Invalid byte token: {token}")
        values.append(int(token, 16))
    return values


def load_register_map(filename: str) -> list[dict]:
    return json.loads(Path(filename).read_text(encoding="utf-8"))


def parse_field(data: list[int], field: dict):
    start = field["offset"]
    end = start + field["length"]

    if end > len(data):
        raise ValueError(f"Field '{field['name']}' exceeds available data")

    chunk = data[start:end]
    field_type = field["type"]

    if field_type == "hex":
        return "".join(f"{byte:02X}" for byte in chunk)

    if field_type == "uint8":
        if len(chunk) != 1:
            raise ValueError(f"Field '{field['name']}' expected 1 byte")
        return chunk[0]

    if field_type == "uint16":
        if len(chunk) != 2:
            raise ValueError(f"Field '{field['name']}' expected 2 bytes")
        return (chunk[0] << 8) | chunk[1]

    raise ValueError(f"Unsupported field type: {field_type}")


def parse_registers(data: list[int], register_map: list[dict]) -> list[dict]:
    parsed = []

    for field in register_map:
        value = parse_field(data, field)
        parsed.append(
            {
                "name": field["name"],
                "offset": field["offset"],
                "length": field["length"],
                "type": field["type"],
                "value": value,
            }
        )

    return parsed


def print_table(parsed: list[dict]) -> None:
    print("\nParsed Register Fields")
    print("-" * 72)
    print(f"{'Name':20} {'Offset':>6} {'Length':>6} {'Type':>10} {'Value':>20}")
    print("-" * 72)

    for item in parsed:
        print(
            f"{item['name']:20} "
            f"{item['offset']:>6} "
            f"{item['length']:>6} "
            f"{item['type']:>10} "
            f"{str(item['value']):>20}"
        )


def export_json(parsed: list[dict], filename: str) -> None:
    Path(filename).write_text(json.dumps(parsed, indent=2), encoding="utf-8")


def main() -> None:
    try:
        data = load_hex_bytes(HEX_FILE)
        register_map = load_register_map(MAP_FILE)
        parsed = parse_registers(data, register_map)

        print_table(parsed)
        export_json(parsed, OUTPUT_FILE)

        print(f"\nExported parsed output to {OUTPUT_FILE}")

    except Exception as exc:
        print(f"Error: {exc}")


if __name__ == "__main__":
    main()
