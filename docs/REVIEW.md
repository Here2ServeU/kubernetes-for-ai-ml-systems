# Come back on day 1, day 7 and day 30

Answer from memory. Then open the answers.

## Day 1

1. Who replaces a deleted Pod?
2. Does cordon remove running Pods?
3. What is still your job on a managed cluster?
4. Where do dev and production settings go?
5. What happens when a readiness probe fails?

<details><summary>Answers</summary>

1. The Deployment, through its ReplicaSet.
2. No. It only stops new ones.
3. Your apps, access rules, node choices, and the bill.
4. In a separate values file for each one.
5. The Pod stops getting traffic, but it is not restarted.
</details>

## Day 7

1. Why not use a Pod's own address?
2. Why keep model files on a volume?
3. Is a spot machine good for a long job with no saves?
4. How do you see past releases?
5. What happens when a liveness probe keeps failing?

<details><summary>Answers</summary>

1. It changes when the Pod is replaced.
2. So a new Pod does not download them again.
3. No. It can stop at any time.
4. `helm history`.
5. Kubernetes restarts the container.
</details>

## Day 30

1. Draw the room, the blueprint and the front desk without looking.
2. Write a Deployment and a Service from two blank files.
3. Say what you'd check before you create a cloud cluster.
4. Change your chart, raise its version, upgrade it and roll it back.
5. Run `make ready`. Is it still green?
