# Artifacts status (honest)

- Official dev eval: .github/workflows/eval.yml, one of 29 dev tasks per GitHub-hosted runner with disk cleanup, dev model override gemini/gemini-3-flash-preview via free-tier GEMINI_API_KEY secret. Competition submission.yaml remains google-cloud/gemini-3.8-flash via official model proxy.
- Each job uploads real artifacts/, kit-check.log and /tmp/ple/runs/ as ple-artifacts-<task>. Nothing fabricated; failures show in logs.
- Kit check locally 2026-12-30: 1 pass entrypoint, 1 fail MODEL_PROXY_URL/API_KEY not set (expected outside official proxy), 1 warning no runs/artifacts yet.
- Local verification: python3 verify_local.py (syntax/import only, not a score).
