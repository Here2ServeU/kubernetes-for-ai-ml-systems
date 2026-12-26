"""Three copies of one file. Where do they differ?"""
from pathlib import Path

import yaml

folder = Path("lesson-04-packages-yaml-vs-helm/demo/copies")
copies = {name: yaml.safe_load((folder / f"{name}.yaml").read_text(encoding="utf-8")) for name in ("dev", "staging", "production")}
for setting in copies["dev"]:
    values = [str(copy[setting]) for copy in copies.values()]
    print(f"{setting:13} {'same' if len(set(values)) == 1 else 'DIFFERENT':10} {' | '.join(values)}")
