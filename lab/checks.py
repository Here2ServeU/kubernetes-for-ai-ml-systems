"""Scores the learner's own files, with no cluster needed. Each check returns 3 (passed, hint) pairs."""
import re

import yaml

from lab.mini_helm import render
from lab.plan import problems

NEXT = "MLOps for AI/ML Systems, or the ARK Agent Platform"


def read(path):
    """Return (the settings, a note about what went wrong)."""
    try:
        found = yaml.safe_load(path.read_text(encoding="utf-8"))
        return (found, "") if isinstance(found, dict) else ({}, f" {path.name} looks empty.")
    except yaml.YAMLError as problem:
        mark = getattr(problem, "problem_mark", None)
        return {}, f" {path.name} can't be read{f' near line {mark.line + 1}' if mark else ''}. Check the spacing."


def dig(data, *keys, default=None):
    for key in keys:
        try:
            data = data[key]
        except (KeyError, IndexError, TypeError):
            return default
    return data


def parts(deployment):
    pod = dig(deployment, "spec", "template", default={})
    return dig(deployment, "spec", "selector", "matchLabels", default={}), dig(pod, "metadata", "labels", default={}), \
        dig(pod, "spec", "containers", 0, default={})


def fits(selector, labels):
    return bool(selector) and isinstance(labels, dict) and selector.items() <= labels.items()


def check_first(work):
    deployment, note1 = read(work / "deployment.yaml")
    service, note2 = read(work / "service.yaml")
    selector, labels, container = parts(deployment)
    replicas = dig(deployment, "spec", "replicas")
    port = dig(service, "spec", "ports", 0, "targetPort")
    return [
        (isinstance(replicas, int) and 2 <= replicas <= 10 and container.get("image") == "ai-api:1.0",
         f"Ask for 2 or more Pods of ai-api:1.0. The number has no quotes.{note1}"),
        (fits(selector, labels), f"The Deployment's selector and the Pod's labels must match, letter for letter.{note1}"),
        (fits(dig(service, "spec", "selector"), labels) and port == dig(container, "ports", 0, "containerPort") and port is not None,
         f"The Service must look for the Pods' label, and send visitors to the container's port.{note2}"),
    ]


def gigs(text):
    match = re.fullmatch(r"(\d+)Gi", str(text))
    return int(match[1]) if match else 0


def check_storage(work):
    volume, note1 = read(work / "volume.yaml")
    claim, note2 = read(work / "claim.yaml")
    room, asked = gigs(dig(volume, "spec", "capacity", "storage")), gigs(dig(claim, "spec", "resources", "requests", "storage"))
    modes = dig(volume, "spec", "accessModes", default=[]) or []
    return [
        (volume.get("kind") == "PersistentVolume" and claim.get("kind") == "PersistentVolumeClaim" and room >= asked > 0,
         f"The volume must be at least as big as the claim. Write sizes like 5Gi.{note1}{note2}"),
        (dig(claim, "spec", "storageClassName") == dig(volume, "spec", "storageClassName") == "models",
         f"The claim's class must match the volume's class exactly.{note2}"),
        (bool(modes) and all(mode in modes for mode in dig(claim, "spec", "accessModes", default=[None]) or [None]),
         f"The claim's access mode must be one the volume offers.{note2}"),
    ]


def check_plan(work):
    plan, note = read(work / "cluster-plan.yaml")
    found = problems(plan)
    tools = {"aws": "eksctl", "azure": "az", "google cloud": "gcloud"}
    tool = tools.get(str(plan.get("cloud", "")).lower(), "?")
    commands = [str(plan.get("create", "")), *map(str, plan.get("teardown") or [""])]
    pools = {pool.get("name"): pool for pool in plan.get("node_pools") or [] if isinstance(pool, dict)}
    money = [p for p in found if "teardown" in p or "turn it off" in p]
    pool_trouble = [p for p in found if ":" in p or "pool" in p]
    return [
        (bool(plan) and all(command.split()[:1] == [tool] for command in commands) and not [p for p in found if "name" in p],
         f"Use one cloud and its own tool in every command, with your cluster's name.{note}"),
        (bool(plan) and not money, f"{' '.join(money)}{note}"),
        ({"web", "gpu"} <= set(pools) and not pools["web"].get("spot") and not pool_trouble, f"{' '.join(pool_trouble) or 'Keep the web pool on regular machines.'}{note}"),
    ]


def check_chart(work):
    chart = work / "ai-api"
    try:
        dev = render(chart)
        prod = render(chart, values_file=chart / "values-prod.yaml")
        other = render(chart, release="cats", changes={"replicas": 7, "image": {"tag": "9.9"}, "model": "pet-test"})
        note = ""
    except (yaml.YAMLError, KeyError, OSError, AttributeError, TypeError) as problem:
        return [(False, f"The chart doesn't fill in yet: {' '.join(str(problem).split())[:160]}")] * 3

    def look(docs):
        kinds = {doc["kind"]: doc for doc in docs}
        selector, labels, container = parts(kinds.get("Deployment", {}))
        matched = fits(selector, labels) and fits(dig(kinds, "Service", "spec", "selector"), labels)
        return matched, dig(kinds, "Deployment", "spec", "replicas"), container.get("image"), dig(container, "env", 0, "value")
    card, _ = read(chart / "Chart.yaml")
    return [
        (look(dev) == (True, 1, "ai-api:1.0", "pet-small") and re.fullmatch(r"\d+\.\d+\.\d+", str(card.get("version"))),
         f"With values.yaml, the chart should give 1 Pod of ai-api:1.0 with pet-small. Its version needs three numbers.{note}"),
        (look(other) == (True, 7, "ai-api:9.9", "pet-test"),
         "I changed the values, and the files didn't follow. Use a blank for the replicas, the tag and the model."),
        (look(prod)[0] and isinstance(look(prod)[1], int) and look(prod)[1] >= 3 and look(prod)[3] == "pet-large",
         "With values-prod.yaml, the chart should give 3 or more Pods with pet-large."),
    ]


def check_health(work):
    deployment, note1 = read(work / "healthy.yaml")
    scaler, note2 = read(work / "autoscaler.yaml")
    selector, labels, container = parts(deployment)
    high, low = dig(scaler, "spec", "maxReplicas"), dig(scaler, "spec", "minReplicas")
    return [
        (dig(container, "livenessProbe", "httpGet", "path") == "/healthz" and dig(container, "readinessProbe", "httpGet", "path") == "/readyz",
         f"Alive and ready are two different questions, with two different pages. See the top of app/server.py.{note1}"),
        (dig(deployment, "spec", "strategy", "rollingUpdate", "maxUnavailable") == 0 and fits(selector, labels)
         and bool(dig(container, "resources", "requests", "cpu")),
         f"During an update, no working Pod may go missing. Keep the CPU request too, because the autoscaler needs it.{note1}"),
        (dig(scaler, "spec", "scaleTargetRef", "name") == dig(deployment, "metadata", "name") == "ai-api"
         and isinstance(high, int) and isinstance(low, int) and low < high <= 10,
         f"The autoscaler needs the Deployment's name, and a top number above 2, up to 10.{note2}"),
    ]


LESSONS = {
    "1.1": ("The Building Manager", "run an AI service that heals itself", ["deployment.yaml", "service.yaml"], check_first),
    "1.2": ("On-Prem: Your Own Building", "give an app storage that stays", ["volume.yaml", "claim.yaml"], check_storage),
    "2.1": ("In the Cloud: EKS, AKS & GKE", "plan a cloud cluster and its teardown", ["cluster-plan.yaml"], check_plan),
    "2.2": ("Packages: Plain YAML vs. Helm", "pack an app once, for every place it runs",
            ["ai-api/Chart.yaml", "ai-api/values.yaml", "ai-api/values-prod.yaml", "ai-api/templates/deployment.yaml",
             "ai-api/templates/service.yaml"], check_chart),
    "3.1": ("Health, Scale & Rollback", "check health, scale and roll back", ["healthy.yaml", "autoscaler.yaml"], check_health),
}
