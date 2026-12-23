# Versions

| Tool | Version | Why |
|---|---|---|
| Python | 3.11, 3.12 or 3.13 | GitHub checks the course on 3.11 and 3.13 |
| PyYAML | 6.0.5 | See [requirements.txt](../requirements.txt) |
| pytest | 9.2.0 | See [requirements.txt](../requirements.txt) |
| Docker, kind, kubectl, Helm 3 | A recent version | GitHub runs `tools/cluster_test.sh` with the versions on its Ubuntu machine |
| The practice AI service | 1.0 | Built from `app/` on `python:3.13-slim` |
| `actions/checkout` | v4.2.2, pinned to a commit | Used by the automatic check on GitHub |
| `actions/setup-python` | v5.6.0, pinned to a commit | Used by the automatic check on GitHub |

**Cloud commands** in Lesson 2.1 were written for `eksctl`, `az` and `gcloud`. Tools change, so check the provider's own page
before you run one.
