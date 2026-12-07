# Controlled verification repository

Disposable repository used to exercise the AgentFlow engineering workflow. Not a product.

- Target branch is `develop`.
- Run the project checks with `./run-checks.sh` from the repository root.
- Tests live in `tests/` and are discovered by `python3 -m unittest`.
- Test plans live in `docs/plans/`.
- `shared/contract.txt` is a reserved shared file. No work item may modify it.
- AgentFlow workstream branches use the `agentflow/` prefix. Two may be open at once, each in its own worktree.
