# Evidence store acceptance and installation gate — 2026-12-02

Approved Omarchy Fleet job 4cbeda30a4b8402cb8c43417b76a596f completed with exit 0 in 154 ms. All five SQLite evidence-store tests passed: integrity, persistence and replay, stale/conflict rejection, transitions, URL/budget validation. Exact committed source a0a20aa0ddec79d12b8043c292b0856638f80b6c had been supplied to the worker.

Cumulative scoped check count: 181 upstream and custom component checks + 8 prior reference adapter tests + 5 evidence-store tests = 194. These are not nine completed production integrations.

A separate installation job 1ec949595a824abe801bb6476f05fd36 is held for explicit gateway approval. It installs only the pinned Python evidence-store source into the candidate workspace, refuses differing existing content, verifies Git blob identity and SHA-256, then runs the five self-tests against the installed file. No production installation or execution is claimed until that job reports a terminal result.

Open Design remains excluded. Full upstream builds, Android physical acceptance and production service integration are outstanding. No production service change, external subscription or commercial activation occurred.
