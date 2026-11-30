# Awesome LLM Apps adoption register

2026-11-30 — source presence verified, runtime adoption pending.

Upstream: https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678
Root Apache-2.0 license verified; inspect nested licenses, notices and dependencies before copying. No third-party executable code installed or run.

Fleet remains the sole orchestrator. SpecOps already supplies contract validation, independent receipt identity checks, bounded convergence and a hash-chained evidence index; extend those instead of replacing them. Existing dynamic UI work remains canonical. Advisor proposes, worker executes only granted Fleet capability, verifier independently checks evidence. No worker or generated UI grants authority.

## Ordered work register

| ID | Priority | Target | Source | Adoption decision | Acceptance gate |
|---|---|---|---|---|---|
| A01 | P0 | GOETIA / SpecOps | [advisor-orchestrator-worker](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/agent_skills/advisor-orchestrator-worker) | Reuse brief and review patterns; reject permission bypass and temp-directory-only isolation. | Worker identity, task hash, independent verifier, bounded retries, no direct shell dispatch. |
| A02 | P0 | Fleet / SpecOps journal | [trust_gated_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/advanced_ai_agents/multi_agent_apps/trust_gated_agent_team) | Reuse audit presentation, not trust scores or a second journal. | Existing journal plus externally signed checkpoint; tamper and replacement tests. |
| A03 | P0 | Fleet router | [multi_mcp_agent_router](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/mcp_ai_agents/multi_mcp_agent_router) | Reuse specialist tool catalogs; authorize server side. | Deny cross-role tools, stale manifests, unauthorized requests; no second queue. |
| A04 | P0 | SENTIENCE / dynamic UI | [ai-mcp-app-builder](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/generative_ui_agents/ai-mcp-app-builder) | Review MCP app templates and bridge; self-host isolated sandbox, deny arbitrary remote servers. | No host secrets, default-deny network, CSP, signed approved tool catalog, mobile rendering. |
| A05 | P1 | SpecOps | [self-improving-agent-skills](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/agent_skills/self-improving-agent-skills) | Reuse eval feedback loops; candidate skills are untrusted. | Held-out regressions, bounded iterations, human release gate, rollback. |
| A06 | P1 | Fleet / SENTIENCE | [openai_remote_mcp_bridge](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/mcp_ai_agents/openai_remote_mcp_bridge) | Reuse transport patterns only; use scoped credentials. | Reject scope escalation, redirects, unapproved endpoints and replay. |
| A07 | P1 | SENTIENCE memory | [multi_llm_memory](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/advanced_llm_apps/llm_apps_with_memory_tutorials/multi_llm_memory) | Reuse model-independent schema; no cross-user leakage. | Consent, deletion, provenance and partition tests. |
| A08 | P1 | REDMAGIC knowledge | [local_hybrid_search_rag](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/rag_tutorials/local_hybrid_search_rag) | Assess lexical plus vector retrieval without cloud requirement. | Offline recall, latency, RAM and battery on actual phone. |
| A09 | P1 | SpecOps review | [llm_panel_agent_team](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/advanced_ai_agents/multi_agent_apps/agent_teams/llm_panel_agent_team) | Reuse independent review roles; disagreement does not imply correctness. | Blind reviewer, held-out faults, evidence-backed verdicts. |
| A10 | P1 | Research discovery | [release_radar_agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/always_on_agents/release_radar_agent) | Reuse ranking and deduplication; no second scheduler. | Zero-star inclusion, pinned commit, license checks, repeat-run idempotence. |
| A11 | P1 | SENTIENCE / architecture UI | [excaliflow](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/advanced_llm_apps/excaliflow) | Reuse graph representation and renderer; diagram is not actual state. | Render sanitized verified topology and label simulated nodes. |
| A12 | P1 | REDMAGIC / Hermes | [headroom_context_optimization](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/advanced_llm_apps/llm_optimization_tools/headroom_context_optimization) | Compare with current context controls; preserve essential instructions. | Measure token reduction, recall, latency and quality on held-out tasks. |
| A13 | P1 | Watch / SENTIENCE | [voice_rag_openaisdk](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/voice_ai_agents/voice_rag_openaisdk) | Reuse conversational retrieval patterns; evaluate separately from local voice engine. | Real device audio, latency, interruptions, privacy and offline fallback. |
| A14 | P1 | Research / GOETIA | [project-graveyard](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/416f8569c805fcde6125a2531760637be690f678/agent_skills/project-graveyard) | Read-only project discovery; no automatic deletion or resurrection. | Deduplicate repositories, classify with evidence, approve restart explicitly. |

## Execution sequence

- [x] Pin upstream commit, root license and all 14 README blobs.
- [x] Reconcile with existing SpecOps and dynamic UI architecture.
- [ ] A01–A03: reconcile actual Fleet delegation/authority APIs; implement missing adapters only.
- [ ] A04: compare with existing dynamic UI renderer; prototype in disposable sandbox with no credentials.
- [ ] A05–A14: implement isolated candidates after P0 contracts; record independent test receipts.
- [ ] Physical and production acceptance through existing Fleet authority.

A01–A03 may be reviewed in parallel; A04 depends on the approved tool authority contract. No automatic release or deployment. Source presence is not code review or test evidence. Full README inspection was limited to the four P0 examples; the remaining ten are candidate proposals.

## Evidence

See manifest.json for content hashes. The local tests validate the inventory only, not the upstream code or hardware.

## First implementation slice

`specops/delegation.py` adapts A01/A03 patterns as a pure proposal function,
reusing the existing task contract. It selects a specialist using exact
capability and authority-mode matching, separates the four roles, and emits a
deterministic brief digest. It does not authenticate the capability catalog,
acquire leases, dispatch jobs, or authorize anything. Fleet-side integration
and authenticated negative tests remain pending. This is original adaptation,
not copied upstream executable code.

Run: `python3 -B -m unittest -v specops.test_delegation`.

## Second implementation slice (2026-11-30)

- A09: `specops/panel.py` reconciles independently submitted findings without majority voting, retaining minority evidence and rejecting artifact drift, duplicate reviews and worker self-review. It does not establish genuine reviewer independence or verify evidence authenticity.
- A01/A03/A09: cross-version CI now includes both new offline test modules. CI execution itself must be observed separately.
- A07/A08: SENTIENCE [PR #3](https://github.com/fr3k-d3v/fr3k-sentience/pull/3), commit `05beca634cb9c4c6945b37fd03b3928a5f090a1a`, adds literal scoped lexical retrieval, bounded results and optional mode filtering to its existing memory API. Host suite: 29 tests and 14 subtests passed. Vector/semantic retrieval, live deployment and physical acceptance remain pending.
- All 14 README sources now inspected at least in part. No upstream executables installed; full implementation audits and nested licence checks remain outstanding.

Fleet capability tool observation confirms agent-reported capability metadata is not an authorization grant. No direct dispatch adapter added. SENTIENCE main is documentation-only; the memory PR deliberately targets an existing source-bearing feature branch. GOETIA runtime authoritative source remains unidentified.

## Local runtime acceptance — 2026-11-30

- Pantheon source PR #2: https://github.com/fr3k-d3v/fr3k-digital-pantheon/pull/2; pinned release 58a12070340d0f101a9f754014288c6edb90f739 activated using the existing rollback-capable release executor. 69 host tests passed, health readback matched SHA, registry 156 identities/72 pairs, Paimon entity lookup passed. Previous release 85c48c8 retained. Fleet deployment job 2fcc0ca510a044e9b255f63cdb0c6add, exit 0. This is local OBSERVE runtime activation, not unrestricted worker authority.
- Live panel smoke test: Fleet job f77bae8371084e1db0f2d5abd4fed927, terminal exit 2, durable advisory receipt awesome-llm-live-panel-20261130-01. Two local models returned valid indexed reviews. The judge accepted the honesty criterion; the second reviewer requested revision of an explicit statement that no tests had run. Panel preserved dissent and blocked advancement. This is a real negative acceptance result, not a successful model-quality gate. The worker and second reviewer share a model; third-model independence is unverified. No external action ran.
- SENTIENCE source PR #3: 132 Python tests and 18 subtests passed on Omarchy. REDMAGIC connected via ADB; two installed SENTIENCE package variants observed. No app installation or hardware acceptance performed.
- SpecOps cross-version CI run 46368613232 concluded success for 305112bc54fe22c000300f0219ee81e6869bf67a. All 80 local tests passed.

Remaining: calibrate an independent reviewer, connect authenticated Fleet dispatch only via its actual server-side authority contracts, evaluate local embedding model availability, integrate generative UI, and verify device deployment. No claim of full adoption of all fourteen candidates.
