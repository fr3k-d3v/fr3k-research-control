# FR3K UX quality contract — 2026-12-01

## Standard
Use MIT-licensed unslop-anything 3.2.0 (33 deterministic rules), verified archive SHA-512 e801448c4182d4a47fbd6664aad2a57550a2cd414db8d7627b75ecf459b24971b4e46780328cdabb787285615dfa4aea6efd3fc6c98d00721150e5a4c1198c9c. Upstream https://github.com/erkamyaman/unslop-anything. Install in shared agent skills and run explicit platform scans. No runtime dependency or model needed. Keep FR3K's intentional field-lab identity. Findings are candidates; never mistake scan success for UX or physical acceptance.

## Release protocol
OBSERVE source and actual target; VERIFY provenance, platform, supported-file coverage and raw findings; RECONCILE rule hits in context; IMPROVE genuine defects; TEST build, runtime, accessibility and physical targets; RECORD commit, evidence, exceptions and deployment status. CI hard-fails scanner errors/zero coverage; detector findings advisory until reviewed baselines. Runtime regressions require remediation. Never suppress tests or weaken authority.

## Verified integration
- Website https://github.com/fr3kchy/fr3k.dev/pull/6 and /pull/7 merged; production commit b3e4fa179ced0a18a0f97e68ed4da67704ec67fb verified READY, public CSS and seven routes HTTP 200. Chromium run https://github.com/fr3kchy/fr3k.dev/actions/runs/46570741826: 28 local route/viewport combinations, no horizontal overflow or missing image alt attributes; reduced-motion and forced-colors assertions passed. External services were excluded from browser test. This is not comprehensive WCAG certification or physical device acceptance.
- Operations https://github.com/fr3k-d3v/fr3k-operations-app/pull/1 merged f200017e55dbdbcc4e1649f850d99b084111f084, all workflows green. Pinned Ubuntu 24.04 after browser installer incompatibility.
- Waifu Studio https://github.com/fr3k-d3v/fr3k-waifu-studio/pull/5 merged d1ee0fc4df52d889d7099a27a2e0d260ab739f4a, build and audit green after Node 24/npm 11 change.
- Android Overlay https://github.com/fr3k-d3v/android-overlay-pipeline/pull/18 merged 83a1a19c7cb6603c6cbe3af3836f2532ffc41d86, CPU tests and audit green.
- FieldOps https://github.com/fr3k-d3v/fr3k-fieldops/pull/13 merged 679db960ca624e8f4d68afc662543e788f900b12 into Android development branch; static audit only. A bounded list of module titles was flagged; profile before replacing it.
- SENTIENCE https://github.com/fr3k-d3v/fr3k-sentience/pull/4 merged 4c0b285d8f2ea6b02685f360d0423cc2f8556e27 into motion-lab unification branch; static audit only.
- BLACKWAVE https://github.com/fR3kdev/fr3k-blackwave/pull/30 opened for Fleet console and embedded web source. Native C/C++/LVGL unsupported by detector; physical acceptance requires separate per-board tests.
- Agent skill installed on Omarchy with byte comparison and all 33 rules enumerated. Actual invocation in each agent not yet independently verified.

## Remaining gates
- Run the detector and runtime tests in each new/changed UI repository; no blanket claims about unaudited projects.
- Native devices: verify real back/keyboard/TalkBack, focus, touch, scaling, errors/offline, latency, display bounds, resource budgets, OTA safety and authority states.
- Verify device availability and obtain physical acceptance separately; no firmware/Android deployment is claimed by the CI integrations.
- Review website aesthetic candidates individually; financial sensitivity rows explicitly labeled hypothetical, not current revenue.
- Add reviewed regression baselines without treating brand-specific styling as inherently defective.
