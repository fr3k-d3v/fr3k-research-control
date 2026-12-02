# Installed reference tool and local build toolchains — 2026-12-02

- Approved job 1ec949595a824abe801bb6476f05fd36 succeeded, exit 0, 192 ms. Pinned evidence_store.py installed into the isolated candidate workspace. Git blob ae973dc8221bc8553b83905351fffe7648ed0086; SHA-256 42dab5b3e160579cb196911761abff376d5e74b849aeb5cff32cbbf1f27ccd51. Five installed-file self-tests passed.
- Independent read-back job a4c6eefb09ba492a8fd8078ddc761019 confirmed the same SHA-256; Node 26.13.0, npm 11.20.0, Bun 1.4.3. Zero attached ADB devices.
- Job 497cafa6a16f484985edf3221b028137 retrieved npm metadata for pinned pnpm versions; no lifecycle scripts declared.
- Job 4429c6077d794735b8f8f5ed84d01f8c succeeded, exit 0, 6297 ms. Both official npm tarballs (9.15.0 and 11.28.5) SHA-512 matched the observed registry metadata; extracted regular files/directories only with size limits, and version verified in read-only network-isolated bwrap. Toolchains staged privately in candidate workspace, not system-wide.
- Missing pnpm executable blocker resolved for the candidate workspace only. Full application dependency resolution/build, Android physical acceptance, production integration and provider activation remain outstanding. Open Design excluded by operator. Local reference tool installation is not an operational monitoring service; no scheduled capture or production integration established.
