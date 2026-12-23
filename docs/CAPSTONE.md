# Capstone: your own service in the building

Bring a small app of your own that answers over HTTP, like the one from Python for AI/ML Systems.

- [ ] **A container** that runs as a regular user, not as root.
- [ ] **Two Pods**, and a Service in front.
- [ ] **The proof:** delete a Pod, and show that the app still answers.
- [ ] **Two health checks:** alive and ready, on two different pages.
- [ ] **A chart** with a dev and a production values file.
- [ ] **A rollback:** ship a bad setting on purpose, find it in the logs and undo it.
- [ ] **A cloud plan:** one page, with the teardown step and today's prices. You don't have to create it.
- [ ] **Clean up:** delete the practice cluster.
- [ ] **Teach it:** show someone "I deleted it, and it came back" in 60 seconds.
