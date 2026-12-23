# Course map

**Course 5 of 12** · 120 minutes · 3 stages, 5 lessons, in sections of 3 to 5 minutes, plus a lab

## The one picture

Kubernetes is a building manager. You say what you want, and the manager keeps it that way.

## Stage 1: Run It on Your Own Machine (45 min)

**Goal:** Meet the building manager, then see what it takes to own the building.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[1.1 The Building Manager](stage-1/lesson-1-1/README.md)** | Why Docker Is Not Enough | 3 min | Busy traffic, crashes, and broken machines. |
|  | Pods and Deployments | 5 min | Write one short file and apply it. |
|  | Services | 4 min | Find Pods by label and share the work. |
|  | It Came Back | 3 min | Delete a Pod and watch a new one appear. |
|  | Lab and checkpoint | 10 min | Start a kind cluster, deploy the AI container, and delete a Pod on purpose. |
| **[1.2 On-Prem: Your Own Building](stage-1/lesson-1-2/README.md)** | Two Ways to Build | 4 min | kubeadm for a full setup, k3s for small machines. |
|  | Storage That Stays | 4 min | Volumes and claims for large model files. |
|  | A Door to the Outside | 3 min | What MetalLB does on your own network. |
|  | Lab and checkpoint | 9 min | Cordon a node, see where Pods go, and connect a claim to its volume. |

## Stage 2: Rent It, Then Package It (50 min)

**Goal:** Compare three managed services, then ship one package everywhere.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[2.1 In the Cloud: EKS, AKS & GKE](stage-2/lesson-2-1/README.md)** | What You Stop Doing | 4 min | The provider runs the control plane. |
|  | Three Services Side by Side | 5 min | EKS, AKS, and GKE. |
|  | GPU and Spot Machines | 4 min | When cheap is fine, and when it is risky. |
|  | Lab and checkpoint | 12 min | Compare cluster files for three clouds, then do a dry run and a teardown test. |
| **[2.2 Packages: Plain YAML vs. Helm](stage-2/lesson-2-2/README.md)** | How Copies Drift | 3 min | Find the difference between three files. |
|  | A Chart, Piece by Piece | 5 min | Templates, values, and the chart file. |
|  | Install, Upgrade, Undo | 5 min | helm install, helm upgrade, and helm rollback. |
|  | Lab and checkpoint | 12 min | Turn plain YAML into one chart, upgrade it, and roll it back. |

## Stage 3: Health, Scale & Rollback (25 min)

**Goal:** Break it, spot it, fix it, and prove you can run an AI service.

| Lesson | Section | Time | What happens |
|---|---|:-:|---|
| **[3.1 Health, Scale & Rollback](stage-3/lesson-3-1/README.md)** | Alive or Ready? | 4 min | A large model may take minutes to load. |
|  | Scale With Traffic | 4 min | The metrics server and the autoscaler. |
|  | Update and Undo | 4 min | Rolling update, then kubectl rollout undo. |
|  | Lab and checkpoint | 13 min | Find the unhealthy Pod and roll back to a working version. |

## The promise, and what proves it

> By the end, you run an AI service in a local cluster, package it with Helm, test self-healing and rollback, and compare your own cluster with EKS, AKS, and GKE.

`make ready` runs one check for each lesson.

| Lesson | You can | What proves it |
|:-:|---|---|
| 1.1 | Run an AI service that heals itself | A new Pod appears by itself, and make check passes. |
| 1.2 | Give an app storage that stays | The claim says Bound, and make check passes. |
| 2.1 | Plan a cloud cluster and its teardown | Both tests pass, with no cloud account needed. |
| 2.2 | Pack an app once, for every place it runs | The rollback brings back the old version, and make check passes. |
| 3.1 | Check health, scale and roll back | The service is healthy, make check passes, and make ready is green. |

In this repo, `make my-check` scores your own work, and `make check` tests the course itself.

## Where it leads

Zero to AI Ch 10–15 · ARK Lessons 03, 05–08, 10
