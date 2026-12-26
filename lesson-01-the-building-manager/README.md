# Lesson 1: The Building Manager

25 minutes · free, on your own computer

> **Core idea:** Say what you want. The manager keeps it that way.

**Before you start:** finish [START-HERE.md](../START-HERE.md). Open the course in VS Code, then open its terminal.
In the terminal, look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What does a container hold? *(Your app, and everything it needs to run.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

One container runs your AI app. At 2 a.m. it crashes, and nobody is awake. A building manager on night duty
would have fixed it before anyone noticed.

**Your station:** the first one. You **run the rooms**.

```text
[RUN THE ROOMS] -> own the building -> rent the building -> pack the recipe -> check, scale, undo
```

**Three steps today:**

1. **Pod:** the room where your app lives
2. **Deployment:** how many rooms, and what is in them
3. **Service:** the front desk with one steady address

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Why Docker Is Not Enough | 3 min |
| 2. Pods and Deployments | 5 min |
| 3. Services | 4 min |
| 4. It Came Back | 3 min |
| 5. Lab and checkpoint | 10 min |

---

## 1. Why Docker Is Not Enough (3 min)

Docker runs your container. But Docker alone won't help you when:

- **It crashes** at 2 a.m., and nobody restarts it.
- **It gets busy**, and one copy isn't enough.
- **The machine breaks**, and everything on it goes too.

You need someone on night duty. Here's what that person does, over and over:

**Guess first:** one room disappears. Who notices, and what happens next?

<!-- run -->
```bash
python lesson-01-the-building-manager/demo/manager.py
```

**You should see:**

```text
check 1: want 2, have 2. All good
check 2: pod-a is gone! want 2, have 1
         started pod-c
check 3: want 2, have 2. All good
rooms now: pod-b, pod-c
```

**Say what you want. The manager keeps it that way.** That loop is the heart of Kubernetes.

## New words

| Word | Plain words |
|---|---|
| **Cluster** | Machines that work as one |
| **Pod** | The smallest thing Kubernetes runs |
| **Deployment** | Keeps the right number of Pods |

Two more, for later in this lesson: **Service**: one address for many Pods. **kind**: runs a practice cluster in Docker.

## 2. Pods and Deployments (5 min)

First, start your practice cluster. It takes a minute or two:

```bash
kind create cluster --name t2s --config cluster/kind.yaml
docker build -t ai-api:1.0 app
kind load docker-image ai-api:1.0 --name t2s
kubectl get nodes
```

**You should see:** three machines that say `Ready`. They're pretend machines, inside Docker.

The third command matters. The cluster can't see the images on your computer until you load them in.

A **Pod** is a room where your app lives. You rarely make one by hand. You write a **Deployment**, which is the blueprint:

```yaml
kind: Deployment
spec:
  replicas: 2              # how many rooms
  template:                # what's in each room
    spec:
      containers:
        - name: ai-api
          image: ai-api:1.0
```

Spaces matter in YAML. Things that belong together line up, two spaces deeper than their parent.

## 3. Services (4 min)

Pods come and go, and each one gets a new address. So visitors never talk to a Pod directly. They go to the front desk, the
**Service**. It finds the right Pods by their **label**:

**Guess first:** three Pods are running. How many get visitors?

<!-- run -->
```bash
python lesson-01-the-building-manager/demo/front_desk.py
```

**You should see:**

```text
the front desk sends visitors to: pod-b, pod-c
```

Two Pods wear the label `app: ai-api`, so both get visitors. The third one is someone else's.

A Service has one name that never changes, and it shares the visitors between the Pods.

## 4. It Came Back (3 min)

Do this after you fill in the lab files below. Open **two** terminals.

In the first one, watch the rooms:

```bash
kubectl get pods -w
```

In the second one, copy the name of a Pod from `kubectl get pods`, and delete it:

```bash
kubectl delete pod PUT-THE-NAME-HERE
```

**You should see** something like this. Your names will differ:

```text
ai-api-6d5f9c7b8-x2k4p   1/1   Terminating         0   2m
ai-api-6d5f9c7b8-q9w7t   0/1   ContainerCreating   0   0s
ai-api-6d5f9c7b8-q9w7t   1/1   Running             0   2s
```

You deleted it. It came back by itself. You removed a room, but the blueprint still says two.

---

## Break it, then fix it

Misspell the label, and the front desk finds nobody.

1. Open `lesson-01-the-building-manager/demo/front_desk.py`. Change `"ai-api"` in the `WANTED` line to `"ai-apo"`. Save, and run it.

**You should see:**

```text
the front desk sends visitors to: nobody
```

2. Put it back. After the lab, try it on the real thing: misspell the label in `my-work/service.yaml`, apply it, and run
   `kubectl get endpointslices`. The list of addresses is empty. Fix the label, and apply it again.

Nothing crashes, and no error appears. When a Service is silent, check the labels first.

## Lab (10 min)

**Your job:** Start a kind cluster, deploy the AI container, and delete a Pod on purpose.

Copy the two half-done files:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-01-the-building-manager/practice/deployment.yaml lesson-01-the-building-manager/practice/service.yaml my-work/` | `Copy-Item lesson-01-the-building-manager/practice/deployment.yaml,lesson-01-the-building-manager/practice/service.yaml my-work/` |

Fill the four gaps marked `____`. Two are in each file:

- [ ] **Gap 1:** how many Pods?
- [ ] **Gap 2:** the Pods' label.
- [ ] **Gap 3:** the label the Service looks for.
- [ ] **Gap 4:** the container's port.

Hand both files to the manager:

```bash
kubectl apply -f my-work/deployment.yaml -f my-work/service.yaml
kubectl get pods
```

**You should see:** two Pods that say `Running`. Now visit them:

```bash
kubectl port-forward service/ai-api 8080:80
```

Open <http://localhost:8080> in your browser. You get an answer, and the name of the Pod that gave it. Press **Ctrl+C** to stop.

Now go back to section 4, and delete a Pod.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 1` | `make my-check LESSON=1` |

**You should see:**

```text
Lesson 1 - The Building Manager
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

This reads your two files, so it works even when the cluster is off.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `ImagePullBackOff` or `ErrImagePull` | The cluster doesn't have your image | Run `kind load docker-image ai-api:1.0 --name t2s` again |
| `The connection to the server was refused` | kubectl can't reach a cluster | Docker isn't running, or there's no cluster. Run `kind get clusters` |
| `error converting YAML to JSON` | The file isn't valid YAML | The spacing is off, or a `____` is still there. The message names the line |
| `node(s) already exist for a cluster` | A cluster with this name is already running | You already have it. Skip that step |

## Self-check

1. Who replaces a deleted Pod?
2. Why not use a Pod's own address?

<details><summary>Answers</summary>

1. The Deployment, through its ReplicaSet.
2. It changes when the Pod is replaced.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Be the building manager. Hold up two fingers for "two rooms", and let your friend take one away.

## Your win

**You saw self-healing.** Next: own the whole building.

Go to **[Lesson 2: On-Prem: Your Own Building](../lesson-02-on-prem-your-own-building/README.md)**.

---

📚 Part of **Kubernetes for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
