"""Offline specialist selection and worker brief proposal; never grants authority.

Inspired by the upstream advisor/orchestrator/worker and multi-MCP router
patterns recorded in research/awesome-llm-apps. No upstream code copied.
Caller must obtain authenticated capability snapshots and submit through Fleet.
"""
from specops.contract import canonical_hash, digest, identifier, require, validate_task

def propose_brief(task, candidates, *, orchestrator_id, advisor_id, verifier_id, catalog_sha256):
    """Choose a compatible worker deterministically from supplied assertions.

    No tool invocation, credential, network, lease or dispatch. An asserted
    catalog digest does not authenticate that catalog; Fleet must revalidate.
    """
    task_hash = validate_task(task)
    roles = (orchestrator_id, advisor_id, verifier_id)
    require(all(identifier(x) for x in roles), "invalid role identity")
    require(len(set(roles)) == 3, "role separation required")
    require(digest(catalog_sha256), "invalid catalog digest")
    require(isinstance(candidates, list) and len(candidates) <= 256, "invalid candidate list")
    seen, eligible = set(), []
    for item in candidates:
        require(isinstance(item, dict) and set(item) ==
                {"worker_id", "capabilities", "authority_modes", "available"}, "candidate fields")
        worker = item["worker_id"]
        require(identifier(worker) and worker not in seen, "duplicate or invalid worker")
        seen.add(worker)
        caps, modes = item["capabilities"], item["authority_modes"]
        require(isinstance(caps, list) and all(identifier(c) for c in caps)
                and len(set(caps)) == len(caps), "invalid capabilities")
        require(isinstance(modes, list) and all(isinstance(m, str) and m in
                {"OBSERVE", "AUTO", "APPROVAL", "PHYSICAL"} for m in modes)
                and len(set(modes)) == len(modes), "invalid authority modes")
        require(type(item["available"]) is bool, "invalid availability")
        if worker not in roles and item["available"] and task["capability"] in caps and task["authority"] in modes:
            eligible.append(worker)
    result = {"task_hash": task_hash, "catalog_sha256": catalog_sha256,
              "dispatch_authorized": False, "promotion_authorized": False,
              "catalog_authenticated": False}
    if not eligible:
        return dict(result, state="BLOCKED", reason="no asserted compatible independent worker")
    brief = {"version": 1, "task_id": task["task_id"], "task_hash": task_hash,
             "catalog_sha256": catalog_sha256, "orchestrator_id": orchestrator_id,
             "advisor_id": advisor_id, "worker_id": sorted(eligible)[0],
             "verifier_id": verifier_id, "capability": task["capability"],
             "requested_authority": task["authority"], "requirements": dict(task["requirements"]),
             "dependencies": sorted(task["dependencies"]), "timeout_s": task["timeout_s"],
             "attempt_limit": task["attempt_limit"], "idempotency_key": task["idempotency_key"]}
    return dict(result, state="REVIEW_REQUIRED", brief=brief, brief_sha256=canonical_hash(brief))
