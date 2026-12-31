"""Validate every JSON file under examples/ against aeo.schema.json. Exits 1 on any error or if no example is found."""
import json
import pathlib
import sys

from jsonschema import Draft202012Validator, FormatChecker

ROOT = pathlib.Path(__file__).resolve().parent.parent
schema = json.loads((ROOT / "aeo.schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema, format_checker=FormatChecker())
files = sorted((ROOT / "examples").rglob("*.json"))
failed = not files
for path in files:
    errors = list(validator.iter_errors(json.loads(path.read_text(encoding="utf-8"))))
    failed |= bool(errors)
    print(("FAIL " if errors else "ok   ") + path.relative_to(ROOT).as_posix())
    for e in errors:
        print("     ", e.json_path, e.message)
print(f"{len(files)} example(s) checked")
sys.exit(1 if failed else 0)
