# google-ple-agent

Plan and verify agent harness for Physical-Engineering's Last Exam.

## Design
Built from the official plan-verify sample in google-research/ple, with a verification ledger contract in harness.py. The agent must list deliverables first, trace each claim to a source file or calculation, check units and sign conventions, run independent numeric checks, verify output files, and state assumptions instead of inventing missing drawing values.

## Files
- submission.yaml: google-cloud/gemini-3.8-flash
- serve.py: WebSocket harness entry point
- taskbridge.py: task and model bridge from the official sample
- harness.py: verification ledger contract
- figures/: architecture, verification loop and budget diagrams
- LICENSE: MIT

## Validation status
Kit check was run in GitHub Codespaces. The submission.yaml check passed for name, model and egress. Full kit check needs a model proxy key or a local model server, and dev artifacts need gated Hugging Face dataset access plus a model route. No artifacts are included yet, and none are fabricated.

## Next steps
1. Accept gated dataset terms and create a Hugging Face read token.
2. Configure a free local model server or official proxy.
3. Run eval/run.py on the 29 dev tasks.
4. Run kit check and kit artifacts, commit artifacts, then submit the Kaggle writeup with repo URL and commit SHA.
