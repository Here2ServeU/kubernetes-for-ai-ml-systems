# Kubernetes, explained with a building manager

*One page. About 3 minutes to read.*

**The problem.** One container runs your AI app. At 2 a.m. it crashes, and nobody is awake. It stays down until morning.

**The one picture.** Kubernetes is a building manager. You say what you want, and the manager keeps it that way.

| You say | The manager | The real name |
|---|---|---|
| "I want this app in a room" | Gives it a room | **Pod** |
| "Always keep two of them" | Counts the rooms all night, and replaces any that break | **Deployment** |
| "Give visitors one address" | Runs a front desk that knows who is in | **Service** |

**The mix-up most beginners have.** You don't tell Kubernetes what to **do**. You tell it what you **want**. That's why a deleted
Pod comes back. You deleted a room, but the blueprint still says two.

**The surprise.** An app can be running and still not be ready. A big AI model may take minutes to load. So the manager asks two
questions: "Are you alive?" and "Are you ready?"

**Where the picture stops being true.** A manager fixes the same room. Kubernetes doesn't fix a broken Pod. It throws it away, and
starts a fresh one with a new name and address.

**Try this today.** Do [START-HERE.md](../START-HERE.md), then open [Lesson 1](../lesson-01-the-building-manager/README.md).
