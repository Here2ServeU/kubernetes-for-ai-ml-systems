# Kubernetes for AI/ML Systems

**By the end, you run an AI service in a local cluster, package it with Helm, test self-healing and rollback, and compare your own cluster with EKS, AKS, and GKE.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free, on your own computer. No cloud account needed.

## Start here

1. **Watch one setup video.** It installs Git, Python and VS Code: **[Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0)** · **[Windows](https://www.youtube.com/watch?v=f091sbQSv7I)**
2. Follow **[START-HERE.md](START-HERE.md)** to download the course and build your box.
3. Open **[Lesson 1.1](stage-1/lesson-1-1/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The one picture

**Kubernetes is a building manager. You say what you want, and the manager keeps it that way.**

| In the building | In Kubernetes | Lesson |
|---|---|:-:|
| A room | A **Pod**, where your app lives | 1.1 |
| The blueprint on the wall | A **Deployment**: how many rooms, and what's in them | 1.1 |
| The front desk | A **Service**: one steady address | 1.1 |
| The storage room | A **PersistentVolume** for big model files | 1.2 |
| Renting instead of owning | EKS, AKS and GKE | 2.1 |
| One recipe, different serving sizes | A **Helm** chart | 2.2 |
| "Is it open yet?" | Health checks, scaling and rollback | 3.1 |

## The journey: 3 stages, 5 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| | **Stage 1: Run It on Your Own Machine** | | | **45 min** |
| 1.1 | [The Building Manager](stage-1/lesson-1-1/README.md) | *Say what you want. The manager keeps it that way.* | `deployment.yaml`, `service.yaml` | 25 min |
| 1.2 | [On-Prem: Your Own Building](stage-1/lesson-1-2/README.md) | *Own the building, own the repairs.* | `volume.yaml`, `claim.yaml` | 20 min |
| | **Stage 2: Rent It, Then Package It** | | | **50 min** |
| 2.1 | [In the Cloud: EKS, AKS & GKE](stage-2/lesson-2-1/README.md) | *Rent the building. You still pay for every room.* | `cluster-plan.yaml` | 25 min |
| 2.2 | [Packages: Plain YAML vs. Helm](stage-2/lesson-2-2/README.md) | *One recipe, different serving sizes.* | `ai-api/Chart.yaml`, `ai-api/values.yaml`, `ai-api/values-prod.yaml`, `ai-api/templates/deployment.yaml`, `ai-api/templates/service.yaml` | 25 min |
| | **Stage 3: Health, Scale & Rollback** | | | **25 min** |
| 3.1 | [Health, Scale & Rollback](stage-3/lesson-3-1/README.md) | *Is it alive? Is it ready? Can we go back?* | `healthy.yaml`, `autoscaler.yaml` | 25 min |

Setup time is separate. Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## Check your work

| Command | Windows, or no `make` | What it tells you |
|---|---|---|
| `make check` | `python course.py check` | Does the course work on this computer? |
| `make my-check` | `python course.py my-check` | A score for your own work, with hints |
| `make ready` | `python course.py ready` | Have you finished every lab? |
| `make cluster-check` | `bash tools/cluster_test.sh` (Git Bash) | Do all the labs work on a real cluster? It takes about 5 minutes |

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
| 4 | Cloud for AI/ML Systems | Foundation |
| **5** | **Kubernetes for AI/ML Systems** | **You are here** |
| 6 | LLMs for AI/ML Systems | Specialty |
| 7 | RAG for AI/ML Systems | Specialty |
| 8 | ML and GPUs for AI/ML Systems | Specialty |
| 9 | MLOps for AI/ML Systems | Specialty |
| 10 | AI Agents for AI/ML Systems | Specialty |

It leads to **Zero to AI Ch 10–15** and **ARK Lessons 03, 05–08, 10**. Courses 11 and 12 are
[Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) and the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
