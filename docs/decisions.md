# Decision log

Short records of design decisions: what was decided, why, and what else was considered. Newest first.

---

### 2026-12-03: Project name

**Decision.** The project is called **AUMÉRE**. The repository is `AUMERE` and the Python package is `aumere`.

**Why.** GitHub repository names only allow ASCII letters, digits, `-`, `_` and `.`, and Python package names should be lowercase ASCII, so the accented name is kept for display (README, docs) and the plain spelling is used wherever a technical identifier is needed.

---

### 2026-12-03: Project structure and tooling

**Decision.** Use a `src/` package layout with YAML configs, separate data stages (`raw` → `interim` → `processed`), `ruff` for linting and formatting, `pytest` for tests, and GitHub Actions for CI.

**Why.** The `src/` layout means tests run against the installed package rather than whatever happens to be on the path. Keeping data stages separate and raw data immutable makes every result reproducible from the original downloads. Ruff replaces flake8, isort and black with one fast tool.

**Alternatives considered.** A flat layout (simpler, but import problems show up later); Poetry or uv for dependency management (deferred; plain `requirements.txt` + `pyproject.toml` is enough at this stage and is easy for anyone to install).

---

### 2026-12-03: Start with a minimal dependency set

**Decision.** Begin with the standard scientific Python stack (NumPy, pandas, SciPy, scikit-learn, Matplotlib) and add domain-specific or deep learning libraries only once the task is defined.

**Why.** Heavy dependencies chosen before the problem is clear tend to stick around unused. They will be added with a decision entry when needed.
