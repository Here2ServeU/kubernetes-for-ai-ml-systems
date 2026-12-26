# Lesson 4: Packages: Plain YAML vs. Helm

25 minutes · free, on your own computer

> **Core idea:** One recipe, different serving sizes.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What is still your job on a managed cluster? *(Your apps, access rules, node choices, and the bill.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

You copy one settings file for dev, staging, and production. Someone fixes a bug in one copy. Three weeks
later the other two break.

**Your station:** the fourth one. You **pack the recipe** once.

```text
run the rooms -> own the building -> rent the building -> [PACK THE RECIPE] -> check, scale, undo
```

**Three steps today:**

1. **Template it:** write it once, with blanks
2. **Fill it:** `values.yaml`
3. **Version it:** each release gets a number

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. How Copies Drift | 3 min |
| 2. A Chart, Piece by Piece | 5 min |
| 3. Install, Upgrade, Undo | 5 min |
| 4. Lab and checkpoint | 12 min |

---

## 1. How Copies Drift (3 min)

Three places need almost the same file, so someone copied it twice. Months later, nobody knows which differences are on purpose.

**Guess first:** three copies of one file. How many lines still match?

<!-- run -->
```bash
python lesson-04-packages-yaml-vs-helm/demo/find_drift.py
```

**You should see:**

```text
replicas      DIFFERENT  1 | 2 | 3
image         DIFFERENT  ai-api:1.0 | ai-api:1.0 | ai-api:0.9
model         DIFFERENT  pet-small | pet-small | pet-large
load_seconds  DIFFERENT  3 | 30 | 3
```

- **replicas** and **model** differ on purpose. Production is bigger.
- **load_seconds** in staging is 30. Is that a choice, or a typo?
- **image** in production is old. Someone fixed the other two, and forgot this one.

That's **drift**. Copies slowly stop matching.

## New words

| Word | Plain words |
|---|---|
| **YAML** | A simple format for settings |
| **Helm** | A package tool for Kubernetes |
| **Chart** | A Helm package |

One more, for later in this lesson: **Release**: one installed copy of a chart.

## 2. A Chart, Piece by Piece (5 min)

**Helm** is a package tool for Kubernetes. You write the recipe once, with blanks. Then you fill the blanks for each place.

**Guess first:** what changes between dev and production?

<!-- run -->
```bash
python lesson-04-packages-yaml-vs-helm/demo/one_blank.py
```

**You should see:**

```text
dev         replicas: 1
staging     replicas: 2
production  replicas: 3
```

A Helm package is a **chart**. It's a folder with three parts:

| Part | What it is |
|---|---|
| `Chart.yaml` | The label on the box: a name and a version |
| `values.yaml` | What goes in the blanks |
| `templates/` | Your YAML files, with blanks like `{{ .Values.replicas }}` |

For production, you add a small second file that changes only what's different.

## 3. Install, Upgrade, Undo (5 min)

Each time you install a chart, you get a **release**, with a name you pick. Helm remembers every version of it.

| Command | What it does |
|---|---|
| `helm install pets my-work/ai-api` | First time |
| `helm upgrade pets my-work/ai-api` | Change it |
| `helm history pets` | Show every version |
| `helm rollback pets 1` | Go back to version 1 |

A rollback doesn't erase anything. It makes a **new** version that looks like the old one, so the history stays honest.

---

## Break it, then fix it

One wrong space can break a whole chart. Do this after the lab:

1. Open `my-work/ai-api/values.yaml`. Take away one space in front of `tag:`, so it doesn't line up with `name:`. Save.
2. Ask Helm to fill in the blanks, without installing anything:

```bash
helm template pets my-work/ai-api
```

3. Read the message. It gives you a line number near the problem. Look at that line and the one above it.
4. Put the space back, and run it again.

`helm template` is your best friend. It shows the finished files before the cluster sees them.

## Lab (12 min)

**Your job:** Turn plain YAML into one chart, upgrade it, and roll it back.

Copy the half-done chart. It's a whole folder this time:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp -R lesson-04-packages-yaml-vs-helm/practice/. my-work/` | `Copy-Item -Recurse lesson-04-packages-yaml-vs-helm/practice/* my-work/` |

Fill the five gaps marked `____`:

- [ ] **Gap 1** in `Chart.yaml`: the version.
- [ ] **Gap 2** in `values-prod.yaml`: how many Pods in production.
- [ ] **Gaps 3, 4 and 5** in `templates/deployment.yaml`: the three blanks. Each looks like `{{ .Values.something }}`.

Look at the finished files before you install:

```bash
helm template pets my-work/ai-api
```

No Helm yet? `python lesson-04-packages-yaml-vs-helm/demo/show_chart.py my-work/ai-api` does the same for this small chart.

Now install it, upgrade it and undo it:

```bash
helm install pets my-work/ai-api
helm upgrade pets my-work/ai-api -f my-work/ai-api/values-prod.yaml
kubectl get pods
helm rollback pets 1
helm history pets
```

**You should see:** one Pod, then three, then one again. The history has three lines. The last one says `Rollback to 1`.

When you're done: `helm uninstall pets`

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 4` | `make my-check LESSON=4` |

**You should see:**

```text
Lesson 4 - Packages: Plain YAML vs. Helm
  Score: 3 / 3
```

If something is off, it gives you a hint. It never shows the answer.

The checker fills in your chart with values you haven't seen, to make sure nothing is typed in by hand.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `nil pointer evaluating interface {}` | The chart asks for something that isn't there | A blank asks for a value that isn't in `values.yaml`. Check the spelling, and `image.tag` |
| `cannot re-use a name that is still in use` | A release with that name exists | It's already installed. Use `helm upgrade`, or `helm uninstall pets` first |
| `chart.metadata.version is required` | The chart has no version | Fill gap 1, with three numbers and dots |
| `ImagePullBackOff` | The cluster can't find that image | The tag must match an image you loaded: `ai-api:1.0` |

## Self-check

1. Where do dev and production settings go?
2. How do you see past releases?

<details><summary>Answers</summary>

1. In a separate values file for each one.
2. `helm history`.
</details>

## Teach it back

Explain the core idea in 60 seconds. Use one real example, and one command or step from the lab.
Write a sandwich recipe with two blanks. Let your friend fill them in for one person, and then for a party.

## Your win

**You ship one package everywhere.** Next: break it on purpose.

Go to **[Lesson 5: Health, Scale & Rollback](../lesson-05-health-scale-rollback/README.md)**.

---

📚 Part of **Kubernetes for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
