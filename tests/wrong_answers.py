"""Common mistakes, and the score each one should get: (lesson, file, old text, new text, points)."""
WRONG = [
    ("1", "deployment.yaml", "replicas: 2", "replicas: 1", [False, True, True]),
    ("1", "service.yaml", "app: ai-api", "app: ai-apo", [True, True, False]),
    ("1", "service.yaml", "targetPort: 5000", "targetPort: 80", [True, True, False]),
    ("1", "deployment.yaml", "        app: ai-api", "        app: other", [True, False, False]),
    ("2", "claim.yaml", "storageClassName: models", "storageClassName: modles", [True, False, True]),
    ("2", "volume.yaml", "storage: 5Gi", "storage: 1Gi", [False, True, True]),
    ("3", "cluster-plan.yaml", "  - eksctl delete cluster --name shelter-ai --region us-east-1 --wait", "  - close the laptop", [False, False, True]),
    ("3", "cluster-plan.yaml", "min: 0, max: 1", "min: 1, max: 1", [True, True, False]),
    ("3", "cluster-plan.yaml", "work_is_saved: true", "work_is_saved: false", [True, True, False]),
    ("4", "ai-api/templates/deployment.yaml", "replicas: {{ .Values.replicas }}", "replicas: 1", [True, False, False]),
    ("4", "ai-api/values.yaml", "  tag:", " tag:", [False, False, False]),
    ("5", "healthy.yaml", "path: /readyz", "path: /healthz", [False, True, True]),
    ("5", "healthy.yaml", "maxUnavailable: 0", "maxUnavailable: 1", [True, False, True]),
    ("5", "autoscaler.yaml", "maxReplicas: 6", "maxReplicas: 600", [True, True, False]),
]
