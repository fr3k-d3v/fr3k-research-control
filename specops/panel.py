"""Blind-review finding reconciliation; no voting-based promotion."""
from specops.contract import canonical_hash, digest, identifier, require

def reconcile_panel(artifact_sha256, worker_id, expected_reviewers, reviews):
    require(digest(artifact_sha256) and identifier(worker_id), "invalid artifact or worker")
    require(isinstance(expected_reviewers, list) and 2 <= len(expected_reviewers) <= 8
            and all(identifier(x) for x in expected_reviewers), "invalid panel")
    require(len(set(expected_reviewers)) == len(expected_reviewers)
            and worker_id not in expected_reviewers, "reviewer separation")
    require(isinstance(reviews, list) and len(reviews) <= len(expected_reviewers), "invalid reviews")
    seen, findings = set(), {}
    for review in reviews:
        require(isinstance(review, dict) and set(review) ==
                {"reviewer_id", "artifact_sha256", "findings"}, "invalid review")
        who = review["reviewer_id"]
        require(identifier(who) and who in expected_reviewers and who not in seen, "unexpected reviewer")
        require(review["artifact_sha256"] == artifact_sha256, "artifact drift")
        seen.add(who)
        require(isinstance(review["findings"], list) and len(review["findings"]) <= 100, "invalid findings")
        local = set()
        for finding in review["findings"]:
            require(isinstance(finding, dict) and set(finding) ==
                    {"finding_id", "evidence_sha256"}, "invalid finding")
            fid, evidence = finding["finding_id"], finding["evidence_sha256"]
            require(identifier(fid) and fid not in local and digest(evidence), "invalid finding identity")
            local.add(fid)
            findings.setdefault(fid, []).append({"reviewer_id": who, "evidence_sha256": evidence})
    result = {"artifact_sha256": artifact_sha256,
              "state": "INCOMPLETE" if seen != set(expected_reviewers) else "REVIEW_REQUIRED",
              "missing_reviewers": sorted(set(expected_reviewers) - seen),
              "findings": [{"finding_id": fid, "assertions": sorted(values, key=lambda x: x["reviewer_id"])}
                           for fid, values in sorted(findings.items())],
              "evidence_authenticated": False, "promotion_authorized": False}
    return dict(result, panel_sha256=canonical_hash(result))
