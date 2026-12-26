# Lesson 5: Health, Scale & Rollback

25 minutes · free, on your own computer

> **Core idea:** Is it alive? Is it ready? Can we go back?

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** How do you see past releases? *(`helm history`.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

The restaurant lights are on, so guests walk in. The kitchen is not open yet, and everyone waits. An app can
run and still not be ready.

**Your station:** the fifth one. You **check it, scale it and undo it**.

```text
run the rooms -> own the building -> rent the building -> pack the recipe -> [CHECK, SCALE, UNDO]
```

**Three steps today:**

1. **Check it:** liveness and readiness
2. **Scale it:** more Pods when it is busy
3. **Undo it:** go back to what worked

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Alive or Ready? | 4 min |
| 2. Scale With Traffic | 4 min |
| 3. Update and Undo | 4 min |
| 4. Lab and checkpoint | 13 min |

---

## 1. Alive or Ready? (4 min)

A big model may take minutes to load. All that time the app is running, but it can't answer. So Kubernetes asks two questions:

**Guess first:** the app starts at second 0. When does it get its first visitor?

<!-- run -->
```bash
python lesson-05-health-scale-rollback/demo/alive_or_ready.py
```

**You should see:**

```text
second 0: alive yes, ready no  -> no visitors yet
second 2: alive yes, ready no  -> no visitors yet
second 4: alive yes, ready yes -> gets visitors
second 6: alive yes, ready yes -> gets visitors
```

| Check | It asks | If the answer is no |
|---|---|---|
| **Liveness probe** | Are you stuck? | The container is restarted |
| **Readiness probe** | Can you take visitors? | It gets no visitors, and it is **not** restarted |

**Don't mix them up.** If you use "is the model loaded?" as the liveness check, a slow model gets restarted before it ever
finishes. Then it starts over. Forever.

## New words

| Word | Plain words |
|---|---|
| **Liveness probe** | Asks if the app is stuck |
| **Readiness probe** | Asks if it can take visitors |
| **HPA** | Adds and removes Pods by load |

One more, for later in this lesson: **Rolling update**: swaps Pods a few at a time.

## 2. Scale With Traffic (4 min)

The **HPA** adds Pods when it's busy, and removes them when it's quiet. The math is short:

**Guess first:** 2 Pods are 90% busy. How many Pods should there be?

<!-- run -->
```bash
python lesson-05-health-scale-rollback/demo/scale_math.py
```

**You should see:**

```text
2 Pods at 40% busy -> 2 Pods
2 Pods at 90% busy -> 4 Pods
4 Pods at 95% busy -> 6 Pods
6 Pods at 20% busy -> 3 Pods
```

It needs three things from you:

- A **CPU request** on each Pod, so "50% busy" means something.
- A **smallest** and a **largest** number. The largest one protects your bill.
- The **metrics server**, a small helper that reports how busy each Pod is.

## 3. Update and Undo (4 min)

A **rolling update** swaps Pods a few at a time. With `maxUnavailable: 0`, a new Pod must be **ready** before an old one leaves.
So if the new version is broken, the old Pods keep working, and your visitors may never notice.

Then you undo it:

```bash
kubectl rollout undo deployment/ai-api
```

That goes back to the last version. It's fast, because Kubernetes kept the old blueprint.

---

## Break it, then fix it

Do this after the lab. Ship a bad model name on purpose:

```bash
kubectl set env deployment/ai-api MODEL=pet-lrage
kubectl rollout status deployment/ai-api --timeout=30s
```

It gives up waiting. Now find out why, in three steps:

| Step | Command | What you learn |
|---|---|---|
| **1. get** | `kubectl get pods` | One new Pod says `Running`, but `0/1` ready |
| **2. describe** | `kubectl describe pod THE-NEW-POD` | The readiness check fails with 503 |
| **3. logs** | `kubectl logs THE-NEW-POD` | `error: there is no model named pet-lrage` |

The app is alive, and it will never be ready. Your two old Pods are still answering. Undo it:

```bash
kubectl rollout undo deployment/ai-api
kubectl rollout status deployment/ai-api
```

## Lab (13 min)

**Your job:** Find the unhealthy Pod and roll back to a working version.

Copy the two half-done files:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-05-health-scale-rollback/practice/autoscaler.yaml lesson-05-health-scale-rollback/practice/healthy.yaml my-work/` | `Copy-Item lesson-05-health-scale-rollback/practice/autoscaler.yaml,lesson-05-health-scale-rollback/practice/healthy.yaml my-work/` |

Fill the five gaps marked `____`:

- [ ] **Gap 1:** how many working Pods may go missing?
- [ ] **Gap 2:** the "alive" page.
- [ ] **Gap 3:** the "ready" page.
- [ ] **Gap 4:** which Deployment to scale.
- [ ] **Gap 5:** the most Pods you'd pay for.

```bash
kubectl apply -f my-work/healthy.yaml -f my-work/autoscaler.yaml
kubectl get pods -w
```

**You should see:** each new Pod sits at `0/1` for about three seconds while the model loads, and then says `1/1`. Press **Ctrl+C**.

Now do the "Break it" step above, and find the unhealthy Pod.

<details><summary>See the autoscaler's numbers (optional)</summary>

`kubectl get hpa` says `<unknown>` until you add the metrics server. On kind, it also needs one extra setting:

```bash
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
kubectl patch -n kube-system deployment metrics-server --type=json -p '[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'
```

That setting is for practice clusters only. In PowerShell, run the second line in Git Bash.
</details>

**Clean up** when you're finished with the course: `kind delete cluster --name t2s`

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 5` | `make my-check LESSON=5` |

**You should see:**

```text
Lesson 5 - Health, Scale & Rollback
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

Want proof on a real cluster? `make cluster-check` runs every lab on a throwaway one. It takes about 5 minutes.

Then run the finish line for the whole course:

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make ready` | `python course.py ready` |

Every line should say `[OK]`.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| Pods restart again and again | Kubernetes thinks the app is stuck | The liveness check points at the "ready" page. Look at gap 2 |
| `0/1` for a long time | The app runs, but it isn't ready | Read `kubectl logs`. The model name may be wrong |
| `kubectl get hpa` says `<unknown>` | The autoscaler can't see how busy the Pods are | You need the metrics server. See the optional step in the lab |
| `no rollout history found` | There's only one version so far | There's nothing to undo yet. Make a change first |

## Self-check

1. What happens when a readiness probe fails?
2. What happens when a liveness probe keeps failing?

<details><summary>Answers</summary>

1. The Pod stops getting traffic, but it is not restarted.
2. Kubernetes restarts the container.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Tell the restaurant story. Lights on is alive. Kitchen open is ready.

## Your win

**You can run an AI service.** Next: MLOps, or the ARK Agent Platform.

Bring your own project to the **[capstone](../docs/CAPSTONE.md)**.

---

📚 Part of **Kubernetes for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
