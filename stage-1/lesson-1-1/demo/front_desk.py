"""A Service finds Pods by label. Misspell the label, and it finds nobody."""
WANTED = {"app": "ai-api"}
PODS = {"pod-b": {"app": "ai-api"}, "pod-c": {"app": "ai-api"}, "other-pod": {"app": "website"}}

found = [name for name, labels in PODS.items() if WANTED.items() <= labels.items()]
print("the front desk sends visitors to:", ", ".join(found) or "nobody")
