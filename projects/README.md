# Small projects (optional)

Each one takes 20 to 40 minutes. Save your files in `my-work/`.

## 1. YAML in seven short days

New to YAML? Do one of these each day, before or alongside the lessons.

| Day | Do this | Goes with |
|:-:|---|:-:|
| 1 | Start the cluster, and run `kubectl get nodes` | 1.1 |
| 2 | Write a YAML file about a pet: a name, an age and a list of toys. Break the spacing, then fix it | 1.1 |
| 3 | Write a Pod file, apply it, and read its logs | 1.1 |
| 4 | Turn it into a Deployment with 3 replicas | 1.1 |
| 5 | Add a Service, and reach your app through it | 1.1 |
| 6 | Move a setting into a **ConfigMap** and a password into a **Secret** | 2.2 |
| 7 | Put it all in one folder, and apply the folder | 2.2 |

**Check for day 6:** a Secret is only lightly hidden, not locked. Never commit a real one.

## 2. A busy morning (after Lesson 3.1)

- [ ] Send many requests at once, and watch `kubectl get hpa -w`.
- [ ] Write down when the new Pods start, and when they go away.

**Check:** scaling down is slow on purpose. Why might that be good?

## 3. Two releases from one chart (after Lesson 2.2)

- [ ] Install your chart twice, as `cats` and `dogs`.
- [ ] Give each one a different number of Pods.

**Check:** `helm list` shows both, and each one has its own Service.
