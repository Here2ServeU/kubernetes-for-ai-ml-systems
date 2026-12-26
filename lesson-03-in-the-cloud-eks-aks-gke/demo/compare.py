"""Three clouds, one table."""
from pathlib import Path

import yaml

plans = [yaml.safe_load(file.read_text(encoding="utf-8")) for file in sorted(Path("lesson-03-in-the-cloud-eks-aks-gke/demo/plans").glob("*.yaml"))]
for plan in plans:
    print(f"{plan['cloud']:13} {plan['service']}  tool: {plan['create'].split()[0]:7} teardown steps: {len(plan['teardown'])}")
