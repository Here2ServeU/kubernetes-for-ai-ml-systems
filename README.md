# Kubernetes for AI/ML Systems

**By the end, you run an AI service in a local cluster, package it with Helm, test self-healing and rollback, and compare your own cluster with EKS, AKS, and GKE.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free, on your own computer. No cloud account needed.

## Start here

You need no IT experience. Never opened a terminal? START-HERE shows you how.

1. **Watch the setup video for your computer.** Only that one. Pause when you need to, and type along.
   - Mac: [Install Git, Python and VS Code on a Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) <!-- TODO: swap in Emmanuel's own T2S Mac video -->
   - Windows: [Install Git, Python and VS Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) <!-- TODO: swap in Emmanuel's own T2S Windows video -->
2. Follow **[START-HERE.md](START-HERE.md)**. You'll meet the terminal, and download the course.
3. Open **[Lesson 1](lesson-01-the-building-manager/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The promise

> By the end, you run an AI service in a local cluster, package it with Helm, test self-healing and rollback, and compare your own cluster with EKS, AKS, and GKE.

## The one picture

**Kubernetes is a building manager. You say what you want, and the manager keeps it that way.**

| In the building | In Kubernetes | Lesson |
|---|---|:-:|
| A room | A **Pod**, where your app lives | 1 |
| The blueprint on the wall | A **Deployment**: how many rooms, and what's in them | 1 |
| The front desk | A **Service**: one steady address | 1 |
| The storage room | A **PersistentVolume** for big model files | 2 |
| Renting instead of owning | EKS, AKS and GKE | 3 |
| One recipe, different serving sizes | A **Helm** chart | 4 |
| "Is it open yet?" | Health checks, scaling and rollback | 5 |

## The journey: 5 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| 1 | [The Building Manager](lesson-01-the-building-manager/README.md) | *Say what you want. The manager keeps it that way.* | `deployment.yaml`, `service.yaml` | 25 min |
| 2 | [On-Prem: Your Own Building](lesson-02-on-prem-your-own-building/README.md) | *Own the building, own the repairs.* | `volume.yaml`, `claim.yaml` | 20 min |
| 3 | [In the Cloud: EKS, AKS & GKE](lesson-03-in-the-cloud-eks-aks-gke/README.md) | *Rent the building. You still pay for every room.* | `cluster-plan.yaml` | 25 min |
| 4 | [Packages: Plain YAML vs. Helm](lesson-04-packages-yaml-vs-helm/README.md) | *One recipe, different serving sizes.* | `ai-api/Chart.yaml`, `ai-api/values.yaml`, `ai-api/values-prod.yaml`, `ai-api/templates/deployment.yaml`, `ai-api/templates/service.yaml` | 25 min |
| 5 | [Health, Scale & Rollback](lesson-05-health-scale-rollback/README.md) | *Is it alive? Is it ready? Can we go back?* | `healthy.yaml`, `autoscaler.yaml` | 25 min |

**25 + 20 + 25 + 25 + 25 = 120 minutes.** Setup and the Terminal Bridge are outside the clock.
Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## What this course is, and isn't

This course teaches the Kubernetes you need to run one AI service well.

**Not yet:** writing your own operators, service meshes, network policies, multi-cluster setups and GitOps.

## What you'll be able to do

- Run an AI service that heals itself
- Give an app storage that stays
- Plan a cloud cluster and its teardown
- Pack an app once, for every place it runs
- Check health, scale and roll back

## Check your work

| Command | Shortcut, if you have `make` | What it tells you |
|---|---|---|
| `python course.py check` | `make check` | Does the course work on this computer? |
| `python course.py my-check` | `make my-check` | A score for your own work, with hints |
| `python course.py ready` | `make ready` | Have you finished every lab? |
| `bash tools/cluster_test.sh` (Git Bash) | `make cluster-check` | Do all the labs work on a real cluster? It takes about 5 minutes |

You save your files in [my-work/](my-work/README.md). Try each lab before you open [solutions/](solutions/README.md).

**Real, not pretend.** You run a real Kubernetes cluster on your computer with kind. The AI service is tiny, so it starts in
seconds. `make my-check` reads your files, so it works even when the cluster is off. Nothing in this course creates anything in a
cloud.

## Learn together

It's more fun with someone beside you. See [LEARN-TOGETHER.md](LEARN-TOGETHER.md).

## Where this course fits

This is **course 5 of 12**. It's the first specialty. Take DevOps for AI/ML Systems first, so you know what a container is.

| # | Course | |
|:-:|---|---|
| 1 | [Linux for AI/ML Systems](https://github.com/Here2ServeU/linux-for-ai-ml-systems) | Foundation |
| 2 | [Python for AI/ML Systems](https://github.com/Here2ServeU/python-for-ai-ml-systems) | Foundation |
| 3 | [DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems) | Foundation |
| 4 | [Cloud for AI/ML Systems](https://github.com/Here2ServeU/cloud-for-ai-ml-systems) | Foundation |
| **5** | **Kubernetes for AI/ML Systems** | **You are here** |
| 6 | [LLMs for AI/ML Systems](https://github.com/Here2ServeU/llms-for-ai-ml-systems) | Specialty |
| 7 | [RAG for AI/ML Systems](https://github.com/Here2ServeU/rag-for-ai-ml-systems) | Specialty |
| 8 | [ML and GPUs for AI/ML Systems](https://github.com/Here2ServeU/ml-and-gpus-for-ai-ml-systems) | Specialty |
| 9 | [MLOps for AI/ML Systems](https://github.com/Here2ServeU/mlops-for-ai-ml-systems) | Specialty |
| 10 | [AI Agents for AI/ML Systems](https://github.com/Here2ServeU/ai-agents-for-ai-ml-systems) | Specialty |

It leads to **Zero to AI Ch 10–15** and **ARK Lessons 03, 05–08, 10**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
