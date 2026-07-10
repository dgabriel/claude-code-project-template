# docs/qa/

Manual and end-to-end quality artifacts. Automated tests live next to the code;
this directory holds what automation can't express:

- `e2e-test-plan.md` — the scripted walkthrough of every user-facing flow, run
  before promoting `develop → main`. Write it as numbered steps with expected
  outcomes so anyone (or any agent) can execute it.
- `manual-test-findings.md` — a running log of what manual testing found, dated,
  with links to the issues filed. Findings that recur belong in the e2e plan.
