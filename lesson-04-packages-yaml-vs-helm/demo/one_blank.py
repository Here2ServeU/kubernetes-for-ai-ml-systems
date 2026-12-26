"""One recipe, three serving sizes."""
RECIPE = "replicas: {{ .Values.replicas }}"
for place, replicas in [("dev", 1), ("staging", 2), ("production", 3)]:
    print(f"{place:11} {RECIPE.replace('{{ .Values.replicas }}', str(replicas))}")
