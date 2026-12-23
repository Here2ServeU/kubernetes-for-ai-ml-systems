"""Fills in a chart's blanks without a cluster. It handles the simple blanks this course uses. Real Helm does much more."""
import re
from pathlib import Path

import yaml

BLANK = re.compile(r"\{\{-?\s*\.(Values|Release|Chart)\.([\w.]+)\s*(\|\s*quote\s*)?-?\}\}")


def merge(base, extra):
    out = dict(base or {})
    for key, value in (extra or {}).items():
        out[key] = merge(out[key], value) if isinstance(value, dict) and isinstance(out.get(key), dict) else value
    return out


def render(chart, release="pets", values_file=None, changes=None):
    """Return the finished settings files as a list of dictionaries."""
    chart = Path(chart)
    values = yaml.safe_load((chart / "values.yaml").read_text(encoding="utf-8"))
    if values_file:
        values = merge(values, yaml.safe_load(Path(values_file).read_text(encoding="utf-8")))
    card = yaml.safe_load((chart / "Chart.yaml").read_text(encoding="utf-8"))
    boxes = {"Values": merge(values, changes), "Release": {"Name": release},
             "Chart": {"Name": card.get("name"), "Version": card.get("version"), "AppVersion": card.get("appVersion")}}

    def fill(match):
        found = boxes[match[1]]
        for key in match[2].split("."):
            if not isinstance(found, dict) or key not in found:
                raise KeyError(f"there is no .{match[1]}.{match[2]}")
            found = found[key]
        return f'"{found}"' if match[3] else str(found)

    docs = []
    for file in sorted((chart / "templates").glob("*.yaml")):
        docs += [doc for doc in yaml.safe_load_all(BLANK.sub(fill, file.read_text(encoding="utf-8"))) if doc]
    return docs
