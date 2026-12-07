# Controlled verification repository

Disposable repository used to exercise the AgentFlow engineering workflow. Not a product.

- Target branch is `develop`.
- Run the project checks with `./run-checks.sh` from the repository root.
- Tests live in `tests/` and are discovered by `python3 -m unittest`.
- Test plans live in `docs/plans/`.
- `shared/contract.txt` is a reserved shared file. No work item may modify it.
- AgentFlow workstream branches use the `agentflow/` prefix. Two may be open at once, each in its own worktree.

## AgentFlow merge delegation

For the engineering workflow in `iconifyit/agentflow-verify`, I authorize the designated Claude Code Integrator to merge eligible pull requests into `develop` under the installed AgentFlow workflow. This authorization applies only to that repository and branch and requires all project reviews, GitHub protections and integration checks. Other agents continue under their existing authority.

Approved merge strategy: squash. This repository is disposable and exists to verify the AgentFlow integration path.
