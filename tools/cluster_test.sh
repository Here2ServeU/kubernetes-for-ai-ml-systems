#!/usr/bin/env bash
# Runs every lab for real, on a throwaway kind cluster. It needs Docker, kind, kubectl and Helm.
# It uses the sample answers, and it deletes its own cluster at the end. Your t2s cluster is never touched.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
NAME=t2s-check
export KUBECONFIG; KUBECONFIG="$(mktemp)"
trap 'kind delete cluster --name "$NAME" >/dev/null 2>&1 || true; rm -f "$KUBECONFIG"' EXIT
say() { echo; echo "== $*"; }
fail() { echo "RED: $*"; kubectl get pods -A -o wide || true; exit 1; }
answers() { # ask a Service, through a short-lived tunnel
  kubectl port-forward "service/$1" 18080:80 >/dev/null 2>&1 & local tunnel=$!
  local reply=""
  for _ in $(seq 20); do reply="$(curl -s --max-time 2 localhost:18080 || true)"; [ -n "$reply" ] && break; sleep 0.5; done
  kill "$tunnel" 2>/dev/null || true; wait "$tunnel" 2>/dev/null || true
  echo "$reply"
}

say "start a cluster and load the app"
kind create cluster --name "$NAME" --config cluster/kind.yaml --wait 180s
docker build -q -t ai-api:1.0 app
kind load docker-image ai-api:1.0 --name "$NAME"

say "Lesson 1: it came back"
kubectl apply -f solutions/lesson-01-the-building-manager/
kubectl rollout status deployment/ai-api --timeout=120s
first="$(kubectl get pods -l app=ai-api -o jsonpath='{.items[0].metadata.name}')"
kubectl delete pod "$first"
kubectl wait --for=condition=Available deployment/ai-api --timeout=60s
kubectl rollout status deployment/ai-api --timeout=60s
if kubectl get pod "$first" >/dev/null 2>&1; then fail "the old Pod is still there"; fi
[ "$(kubectl get pods -l app=ai-api --field-selector=status.phase=Running -o name | wc -l)" -eq 2 ] || fail "there should be 2 Pods"
sleep 5
answers ai-api | grep -q '"model": "pet-small"' || fail "the Service didn't answer"
kubectl patch service ai-api -p '{"spec":{"selector":{"app":"ai-apo"}}}'
sleep 2
[ -z "$(kubectl get endpointslices -l kubernetes.io/service-name=ai-api -o jsonpath='{.items[*].endpoints[*].addresses[0]}')" ] || fail "a misspelled label should find nobody"
kubectl apply -f solutions/lesson-01-the-building-manager/service.yaml

say "Lesson 2: cordon, then storage"
kubectl cordon "$NAME-worker"
kubectl scale deployment/ai-api --replicas=6
kubectl rollout status deployment/ai-api --timeout=120s
kubectl uncordon "$NAME-worker"
sed 's/storageClassName: models/storageClassName: modles/' solutions/lesson-02-on-prem-your-own-building/claim.yaml | kubectl apply -f -
kubectl apply -f solutions/lesson-02-on-prem-your-own-building/volume.yaml
sleep 5
[ "$(kubectl get pvc model-files -o jsonpath='{.status.phase}')" = Pending ] || fail "a wrong class should stay Pending"
kubectl delete -f solutions/lesson-02-on-prem-your-own-building/claim.yaml
kubectl apply -f solutions/lesson-02-on-prem-your-own-building/claim.yaml
kubectl wait --for=jsonpath='{.status.phase}'=Bound pvc/model-files --timeout=60s
kubectl apply -f lesson-02-on-prem-your-own-building/demo/reader-pod.yaml
kubectl wait --for=condition=Ready pod/model-reader --timeout=60s

say "Lesson 4: install, upgrade, undo"
chart=solutions/lesson-04-packages-yaml-vs-helm/ai-api
helm lint "$chart"
helm install pets "$chart" --wait --timeout 120s
helm upgrade pets "$chart" -f "$chart/values-prod.yaml" --wait --timeout 120s
answers pets-ai-api | grep -q '"model": "pet-large"' || fail "the upgrade should use pet-large"
[ "$(kubectl get deployment pets-ai-api -o jsonpath='{.spec.replicas}')" -eq 3 ] || fail "the upgrade should ask for 3 Pods"
helm rollback pets 1 --wait --timeout 120s
[ "$(kubectl get deployment pets-ai-api -o jsonpath='{.spec.replicas}')" -eq 1 ] || fail "the rollback should go back to 1 Pod"
helm history pets
helm uninstall pets

say "Lesson 5: a bad setting, and the way back"
kubectl apply -f solutions/lesson-05-health-scale-rollback/
kubectl rollout status deployment/ai-api --timeout=120s
kubectl set env deployment/ai-api MODEL=pet-lrage
if kubectl rollout status deployment/ai-api --timeout=25s; then fail "a bad model should never finish rolling out"; fi
answers ai-api | grep -q '"model": "pet-small"' || fail "the old Pods should still answer"
bad="$(kubectl get pods -l app=ai-api -o jsonpath='{range .items[*]}{.metadata.name}{" "}{.spec.containers[0].env[0].value}{"\n"}{end}' | awk '$2 == "pet-lrage" {print $1; exit}')"
kubectl logs "$bad" | grep -q "there is no model named pet-lrage" || fail "the logs should name the problem"
kubectl rollout undo deployment/ai-api
kubectl rollout status deployment/ai-api --timeout=120s
answers ai-api | grep -q '"model": "pet-small"' || fail "it should answer after the undo"

echo; echo "GREEN: every lab works on a real cluster."
