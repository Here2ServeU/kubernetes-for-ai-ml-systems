"""Fill in a chart's blanks and print the result, without a cluster. It's like a small `helm template`.

  python lesson-04-packages-yaml-vs-helm/demo/show_chart.py my-work/ai-api
  python lesson-04-packages-yaml-vs-helm/demo/show_chart.py my-work/ai-api my-work/ai-api/values-prod.yaml
"""
import sys; sys.path.insert(0, ".")  # find the lab folder

import yaml

from lab.mini_helm import render

try:
    for doc in render(sys.argv[1], values_file=sys.argv[2] if len(sys.argv) > 2 else None):
        print("---")
        print(yaml.safe_dump(doc, sort_keys=False).strip())
except (yaml.YAMLError, KeyError) as problem:
    sys.exit(f"the chart has a problem:\n{problem}")
