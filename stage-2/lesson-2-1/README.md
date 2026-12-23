# Lesson 2.1: In the Cloud: EKS, AKS & GKE

**Stage 2: Rent It, Then Package It** · 25 minutes · free, on your own computer

> **Core idea:** Rent the building. You still pay for every room.

**Remember this?** Does cordon remove running Pods? *(No. It only stops new ones.)*

## The story

A team books a GPU room for one test. The test ends in an hour. The room stays booked all month because nobody
checked out.

## The three steps

| Step | What you do |
|---|---|
| **1.** | Compare what each provider manages |
| **2.** | Choose the machines |
| **3.** | Plan the checkout first |

## New words

| Word | Plain words |
|---|---|
| **Control plane** | The manager's office |
| **Node pool** | A group of similar machines |
| **Spot machine** | Cheaper, but it can be taken back |
| **Dry run** | A practice run that changes nothing |

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. What You Stop Doing | 4 min |
| 2. Three Services Side by Side | 5 min |
| 3. GPU and Spot Machines | 4 min |
| 4. Lab and checkpoint | 12 min |

---

## 1. What You Stop Doing (4 min)

A managed service runs the **control plane** for you. That's the manager's office: the part that remembers what you want, and
decides where things go.

| The provider does | You still do |
|---|---|
| Runs and updates the office | Your apps, and their updates |
| Replaces broken office machines | Who has access |
| Connects to its own storage and network | Which machines you pick, and **the bill** |

You stopped fixing the heat. You still pay for every room.

## 2. Three Services Side by Side (5 min)

Three clouds, three names, one idea. Your Deployment from Lesson 1.1 runs on all of them.

<!-- run -->
```bash
python stage-2/lesson-2-1/demo/compare.py
```

**You should see:**

```text
AWS           EKS  tool: eksctl  teardown steps: 1
Azure         AKS  tool: az      teardown steps: 2
Google Cloud  GKE  tool: gcloud  teardown steps: 1
```

Open the three files in `stage-2/lesson-2-1/demo/plans`. Each has the same parts: the create command, the machines and the
teardown. Look for one difference: Azure keeps everything in a **resource group**, so its plan has a second thing to delete.

**Which one should you pick?** Usually the cloud your team already uses. The people and the data are already there.

*(Prices change often, so this course doesn't quote any. Use the provider's own calculator, on the day you plan.)*

## 3. GPU and Spot Machines (4 min)

A **node pool** is a group of similar machines. Keep at least two: one for the app, and one with GPUs that can shrink to **zero**.

A **spot machine** is spare room at a lower price. The catch: the provider can take it back, with very little warning.

<!-- run -->
```bash
python stage-2/lesson-2-1/demo/spot.py
```

**You should see:**

```text
no saves: loses 50 minutes of work, then needs 60 more
saves every 10 minutes: loses 0 minutes of work, then needs 10 more
```

| Job | Spot? |
|---|---|
| A website people are using | No |
| Training that saves its work often | Yes |
| A long job with no saves | No |

---

## Break it, then fix it

A plan with no checkout is the most expensive kind.

1. Run the dry run on a good plan. It never calls a cloud:

<!-- run -->
```bash
python stage-2/lesson-2-1/demo/dry_run.py stage-2/lesson-2-1/demo/plans/aws.yaml
```

**You should see:**

```text
would create:  pet-ai on AWS
would add:     web pool, 2 to 4 machines
would add:     gpu pool, 0 to 1 machines, spot
then remove:   eksctl delete cluster --name pet-ai --region us-east-1 --wait
dry run only. Nothing was created, and nothing was charged.
```

2. Open `stage-2/lesson-2-1/demo/plans/aws.yaml`. Delete the line under `teardown:`. Save, and run it again.

**You should see:**

```text
STOP. Fix the plan first:
  - There is no teardown step that deletes this cluster. You would keep paying for it.
```

3. Put the line back.

## Lab (12 min)

**Your job:** Compare cluster files for three clouds, then do a dry run and a teardown test.

You don't need a cloud account. You're writing the plan, not running it.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp stage-2/lesson-2-1/practice/cluster-plan.yaml my-work/` | `Copy-Item stage-2/lesson-2-1/practice/cluster-plan.yaml my-work/` |

Open `my-work/cluster-plan.yaml`, and fill every `____`:

- [ ] Pick one cloud, and give your cluster its own name.
- [ ] Write the create command, with that name in it.
- [ ] Set the smallest and largest number of machines in each pool. How small should the GPU pool get?
- [ ] Write the teardown command.
- [ ] Say when you'll turn it off.

Then do the dry run on your own plan:

```bash
python stage-2/lesson-2-1/demo/dry_run.py my-work/cluster-plan.yaml
```

**You should see:** what it would create, and what it would remove.

## Checkpoint

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make my-check LESSON=2.1` | `python course.py my-check 2.1` |

**You should see:**

```text
Lesson 2.1 - In the Cloud: EKS, AKS & GKE
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker looks at two things most people forget: the teardown, and a GPU pool that can shrink to zero.

## Stuck?

| You see | Do this |
|---|---|
| "min and max should be whole numbers" | Type them without quotes, like `min: 0` |
| "The create command should use the cluster's name" | Use the same name in `cluster`, `create` and `teardown` |
| "can't be read near line" | Keep the space after each colon, and the dash before the teardown command |
| "Use one cloud and its own tool" | AWS uses `eksctl`, Azure uses `az`, and Google Cloud uses `gcloud` |

## Self-check

1. What is still your job on a managed cluster?
2. Is a spot machine good for a long job with no saves?

<details><summary>Answers</summary>

1. Your apps, access rules, node choices, and the bill.
2. No. It can stop at any time.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Plan a hotel trip together. Write down the checkout time first.

## Your win

**You can compare three clouds.** Next: stop copying files.

Go to **[Lesson 2.2: Packages: Plain YAML vs. Helm](../../stage-2/lesson-2-2/README.md)**.

---

📚 Part of **Kubernetes for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
