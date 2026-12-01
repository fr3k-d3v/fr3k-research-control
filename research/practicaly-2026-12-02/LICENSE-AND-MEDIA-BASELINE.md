# Licence and media baseline — 2026-12-02

## Observed pinned source licence headers
See PREFLIGHT.md for exact revisions. The approved Fleet job retrieved the following licence headers over HTTPS: PRAC-01 MIT; PRAC-02 Apache-2.0; PRAC-03 Apache-2.0 (Agent Keyboard substitute, not Acti); PRAC-05 MIT; PRAC-06 MIT (Stageshow subdirectory); PRAC-07 MIT; PRAC-08 Apache-2.0; PRAC-09 MIT.
This is header identification, not exhaustive legal or transitive-dependency review. PRAC-04 and PRAC-10 commercial services remain non-vendored reference/provider candidates.

## Baseline runtime evidence
- Approved job: failed overall (exit 134); all eight licence headers retrieved before FFmpeg failed writing a temporary MP4 with EDQUOT. Do not label the job successful.
- Read-only/in-memory follow-up: exit 0; H.264, 640 x 360, 25/1 fps, 25 decoded frames, 1.000 s. No file output.
- Separate home-filesystem temporary fixture: exit 0; 2451-byte MP4, H.264, 640 x 360, 25/1 fps, 25 decoded frames, 1.000 s. File read-back verified. Fixture cleaned up by its own temporary-directory context.
- Filesystem quota root cause remains UNKNOWN; capacity is not quota. Avoid /tmp for media until its quota is diagnosed. Use a dedicated bounded workspace on a verified writable filesystem. No user files deleted, quotas changed or production services modified.

## Status
Media baseline is verified on the worker, NOT html-video integration, Open Design integration or physical Android acceptance. No dependencies installed, no upstream code executed. Full PracticalyAI subscriber sheet remains unavailable.
