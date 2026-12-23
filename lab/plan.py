"""The rules for a cloud cluster plan. The dry run and the grader both use them."""


def problems(plan):
    """Return a list of plain sentences. An empty list means the plan is safe to talk about."""
    found = []
    if not isinstance(plan, dict):
        return ["The plan should be a list of names and values."]
    name = str(plan.get("cluster") or "")
    if not name or "____" in name:
        found.append("Give the cluster a name.")
    if name not in str(plan.get("create") or "") or not name:
        found.append("The create command should use the cluster's name.")
    steps = [str(step) for step in plan.get("teardown") or []]
    if not any("delete" in step and name in step for step in steps):
        found.append("There is no teardown step that deletes this cluster. You would keep paying for it.")
    if not plan.get("turn_off_by") or "____" in str(plan["turn_off_by"]):
        found.append("Say when you will turn it off.")
    pools = [pool for pool in plan.get("node_pools") or [] if isinstance(pool, dict)]
    if not pools:
        found.append("Add at least one node pool.")
    for pool in pools:
        low, high = pool.get("min"), pool.get("max")
        if not (isinstance(low, int) and isinstance(high, int) and 0 <= low <= high):
            found.append(f"{pool.get('name')}: min and max should be whole numbers, and min can't be bigger.")
        if pool.get("gpu") and low != 0:
            found.append(f"{pool.get('name')}: a GPU pool should be able to shrink to 0, so an idle GPU costs nothing.")
        if pool.get("spot") and not pool.get("work_is_saved"):
            found.append(f"{pool.get('name')}: a spot machine can be taken back. Only use it when the work is saved.")
    return found
