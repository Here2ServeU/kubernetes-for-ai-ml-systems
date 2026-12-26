"""Read a cluster plan and say what would happen. It never calls a cloud.

  python lesson-03-in-the-cloud-eks-aks-gke/demo/dry_run.py lesson-03-in-the-cloud-eks-aks-gke/demo/plans/aws.yaml
"""
import sys; sys.path.insert(0, ".")  # find the lab folder

import yaml

from lab.plan import problems

plan = yaml.safe_load(open(sys.argv[1], encoding="utf-8"))
found = problems(plan)
if found:
    print("STOP. Fix the plan first:")
    print("\n".join(f"  - {problem}" for problem in found))
    sys.exit(1)
print(f"would create:  {plan['cluster']} on {plan['cloud']}")
for pool in plan["node_pools"]:
    print(f"would add:     {pool['name']} pool, {pool['min']} to {pool['max']} machines{', spot' if pool['spot'] else ''}")
for step in plan["teardown"]:
    print(f"then remove:   {step}")
print("dry run only. Nothing was created, and nothing was charged.")
