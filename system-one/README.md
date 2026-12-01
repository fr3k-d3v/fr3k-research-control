# FR3K System One — advisory candidate

Status: implementation candidate, not deployed. Choice routing only. Model confidence is not authority, evidence, or proof. The adapter cannot execute commands and always returns OBSERVE and executionAuthorized=false. Caller must independently validate authority, freshness, leases, and action policy. Do not send credentials, private data, or raw logs to any external backend.

## Reproduce
- Node 20+. Run `node --test test.mjs` (no model dependency required).
- Review package provenance and dependencies; install the pinned Laya package and retain the generated lockfile.
- Resolve and review the immutable revision of https://huggingface.co/receptron/laya-onnx and its license, then set LAYA_REVISION to its 40-character commit SHA.
- Run `npm run benchmark` in an isolated environment with sufficient disk and RAM. Record raw output, model hashes, hardware and runtime versions. No model binary is committed.
- Upstream: https://github.com/receptron/laya (MIT); upstream model reported Apache-2.0. Verify the specific revision before redistribution.

## Evidence
15/15 synthetic Node unit tests passed in an isolated execution environment on Node v22.16.0; decision module Git blob 0038b5d5a46f0b2ea749d44e7b4c55b867ac01a4. These test validation and advisory authority, NOT inference, calibration, GPU, mobile, or production behavior. Actual model smoke benchmark not yet run. The 0.90 confidence and 0.10 margin gates are provisional, not calibrated on FR3K data. The timeout stops awaiting a response but does not cancel native inference; serialize calls and isolate model workers before use. Character limits are not tokenizer limits; measure and reject truncation before production. Synthetic prompt injection fixture checks authority isolation only, not robustness.

## Integration gates
- [x] Provider interface and fail-closed choice validation.
- [x] Synthetic boundary tests.
- [ ] Dependency lock and model revision/hash verification.
- [ ] Real inference benchmark and representative held-out routing evaluation.
- [ ] Score/noul adapters, AgentJev and opt-in cloud Jev comparison.
- [ ] Fleet shadow-mode routing with evidence journal and bounded worker process.
- [ ] Hermes and Goetia adapters; Sentience mobile intent and avatar routing.
- [ ] Embedded companion routing; website server-side integration.
- [ ] Physical device acceptance, rollback, deployment verification.
 
No automatic promotion; production authority stays outside the model.
