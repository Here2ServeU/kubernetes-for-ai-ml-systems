# Lesson 2: On-Prem: Your Own Building

20 minutes · free, on your own computer

> **Core idea:** Own the building, own the repairs.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** Who replaces a deleted Pod? *(The Deployment, through its ReplicaSet.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

When you rent, you call someone to fix the heat. Once you own the building, that call comes to you.

**Your station:** the second one. You **own the building**.

```text
run the rooms -> [OWN THE BUILDING] -> rent the building -> pack the recipe -> check, scale, undo
```

**Three steps today:**

1. **Pick the build:** kubeadm or k3s
2. **Add storage:** keep model files close
3. **Open the door:** MetalLB

## Your 20 minutes

| Section | Time |
|---|:-:|
| 1. Two Ways to Build | 4 min |
| 2. Storage That Stays | 4 min |
| 3. A Door to the Outside | 3 min |
| 4. Lab and checkpoint | 9 min |

---

## 1. Two Ways to Build (4 min)

**On-prem** means the machines are yours. They may sit in a shop, a school or a data center. Each machine in a cluster is a
**node**. You have two common ways to build:

| | kubeadm | k3s |
|---|---|---|
| **Like** | Building a full office block | Building a small, tidy house |
| **Good for** | Teams that want full control | Small machines, shops, home labs |
| **You must** | Choose and care for more parts | Accept the parts it picked for you |

**Guess first:** which one fits a mini computer in a shop?

<!-- run -->
```bash
python lesson-02-on-prem-your-own-building/demo/pick_a_build.py
```

**You should see:**

```text
a mini computer in a shop: k3s
ten servers in a data center: kubeadm
```

Either way, **you** now do the repairs: updates, backups, broken disks and the 2 a.m. call.

## New words

| Word | Plain words |
|---|---|
| **Node** | One machine in the cluster |
| **PersistentVolume** | Storage that outlives a Pod |
| **Claim** | A request for storage |

One more, for later in this lesson: **Cordon**: stop new Pods from landing on a node.

## 2. Storage That Stays (4 min)

A Pod's own files vanish when the Pod does. That's bad news for a model file that takes ten minutes to download.

So we split it in two:

- A **PersistentVolume** is the storage room. It outlives any Pod.
- A **claim** is the request: "I need 5Gi, of this kind."

Kubernetes matches them, like a key and a lock:

**Guess first:** which of the three claims gets its storage?

<!-- run -->
```bash
python lesson-02-on-prem-your-own-building/demo/match_claim.py
```

**You should see:**

```text
good claim  -> Bound
wrong class -> Pending
too big     -> Pending
```

The class, the size and the mode must all fit. If they do, the claim says **Bound**. If not, it says **Pending**, and it waits.

## 3. A Door to the Outside (3 min)

In a cloud, asking for a public address just works. On your own network, nobody is there to hand one out. **MetalLB** does that
job. You give it a short list of free addresses, and it gives one to each Service that asks.

Open `lesson-02-on-prem-your-own-building/demo/metallb-example.yaml` and read it. Can you find the list of addresses?

Use only addresses that your network team says are free. Two machines with one address is a bad day.

---

## Break it, then fix it

Ask for a kind of storage that doesn't exist.

1. After the lab, open `my-work/claim.yaml`, and change `models` to `modles`.
2. A claim can't be edited once it's made. So remove the Pod that uses it, then the claim, and make it again:

```bash
kubectl delete pod model-reader
kubectl delete -f my-work/claim.yaml
kubectl apply -f my-work/claim.yaml
kubectl get pvc
```

3. It says `Pending`. Ask why:

```bash
kubectl describe pvc model-files
```

Near the bottom, the message says that the storage class `modles` was not found.

4. Fix the spelling. The volume still remembers its first claim, so make both again:

```bash
kubectl delete -f my-work/claim.yaml -f my-work/volume.yaml
kubectl apply -f my-work/volume.yaml -f my-work/claim.yaml
```

It says `Bound` again.

## Lab (9 min)

**Your job:** Cordon a node, see where Pods go, and connect a claim to its volume.

**First, put a room off limits.** `cordon` means no new Pods may land there:

```bash
kubectl cordon t2s-worker
kubectl scale deployment/ai-api --replicas=6
kubectl get pods -o wide
```

**You should see:** the old Pods stay where they were. Every **new** Pod lands on `t2s-worker2`. Now open the room again:

```bash
kubectl uncordon t2s-worker
kubectl scale deployment/ai-api --replicas=2
```

**Then, the storage.** Copy the two half-done files:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-02-on-prem-your-own-building/practice/claim.yaml lesson-02-on-prem-your-own-building/practice/volume.yaml my-work/` | `Copy-Item lesson-02-on-prem-your-own-building/practice/claim.yaml,lesson-02-on-prem-your-own-building/practice/volume.yaml my-work/` |

Fill the three gaps marked `____`:

- [ ] **Gap 1:** the size of the volume.
- [ ] **Gap 2:** the claim's class.
- [ ] **Gap 3:** the claim's access mode.

```bash
kubectl apply -f my-work/volume.yaml -f my-work/claim.yaml
kubectl get pvc
```

**You should see:** `model-files` says `Bound`. Now let a Pod use it:

```bash
kubectl apply -f lesson-02-on-prem-your-own-building/demo/reader-pod.yaml
kubectl logs model-reader
```

**You should see:** `files: []`. The room is empty, and it's yours.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 2` | `make my-check LESSON=2` |

**You should see:**

```text
Lesson 2 - On-Prem: Your Own Building
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| The claim stays `Pending` | No storage matches the request | Run `kubectl describe pvc model-files`, and read the last lines |
| `nodes "t2s-worker" not found` | Your machine has another name | Run `kubectl get nodes`, and use the name you see |
| `spec is immutable` | A claim can't be changed after it's made | Delete the claim, then apply it again |
| `logs` says the container is waiting | The Pod hasn't started yet | Give it a few seconds, then ask again |

## Self-check

1. Does cordon remove running Pods?
2. Why keep model files on a volume?

<details><summary>Answers</summary>

1. No. It only stops new ones.
2. So a new Pod does not download them again.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Compare renting and owning a home. Who fixes the heat? Then say which one is on-prem.

## Your win

**You know what owning takes.** Next: rent the building instead.

Go to **[Lesson 3: In the Cloud: EKS, AKS & GKE](../lesson-03-in-the-cloud-eks-aks-gke/README.md)**.

---

📚 Part of **Kubernetes for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
