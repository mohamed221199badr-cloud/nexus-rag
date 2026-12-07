# ADR 0001: Python version, `src` layout, and static checks from day one

- Status: accepted
- Date: 2026-12-07
- Unit: 1 (skeleton)

## Context

This is the first commit of Nexus RAG Engine. Nothing is built yet, so every
structural choice made now is cheap to make and expensive to reverse later:
where the package lives, which Python versions are supported, and what keeps
the code honest before there is a test suite worth the name.

Three questions had to be answered before a single line of engine code exists.

## Decisions

### 1. Python 3.10 is the floor (`requires-python = ">=3.10"`)

The engine must run on free hosting and on a reviewer's laptop without asking
anyone to install a specific interpreter. 3.10 is the oldest version that still
gives modern typing syntax, pattern matching, and current library support,
while remaining the default on the widest range of free and preinstalled
environments.

The cost of this choice is small and named: the standard-library TOML reader
(`tomllib`) only exists from 3.11, which is why the packaging test reads the one
field it needs instead of importing a parser.

### 2. `src` layout instead of a flat package at the repository root

The package lives at `src/nexus_rag/`, not `nexus_rag/`.

A flat layout lets `import nexus_rag` succeed straight from the working
directory even when the package was never installed. That hides packaging
breakage: the code imports fine on the author's machine and fails for everyone
else, because the shipped artifact was never exercised. With `src`, an import
only works after the package is installed (or after the test path is set
deliberately), so packaging errors appear at the first test run.

### 3. `ruff` and `mypy` from the first commit

There is no engine code yet, so the only guardrails available are static ones.
They are cheap to satisfy now and expensive to retrofit once thousands of lines
exist and every annotation becomes a separate argument.

- `ruff` replaces the old flake8 + isort + pyupgrade stack with one tool and one
  configuration block, which matters because every extra tool is another thing
  to keep working.
- `mypy --strict` is enabled from day one because a type error caught at the
  boundary between two modules is a bug that never becomes a runtime surprise in
  a retrieval pipeline, where the failure mode is a plausible wrong answer
  rather than a crash.

## Alternatives considered

| Alternative | Why it was rejected |
| --- | --- |
| Python 3.12 as the floor | Locks out environments that still ship 3.10 or 3.11, and buys nothing this engine needs. |
| No minimum version declared | The failure shows up as a confusing `SyntaxError` on a user's machine instead of a clear refusal at install time. |
| Flat package at the repository root | Hides packaging breakage from the author; the bug is discovered by whoever installs it, not by the test suite. |
| `flake8` + `isort` + `black` + `pyupgrade` | Four tools, four configs, four upgrade paths. `ruff` covers the same ground as one dependency. |
| `mypy` added later, "when the code is stable" | Code is never stable enough for that, and retrofitting annotations across a working pipeline is a rewrite disguised as cleanup. |
| No static checks, tests only | At this point there is almost no code to test; static checks are the only feedback available. |

## Consequences

- Installing on Python 3.9 fails fast with a clear message from the package
  metadata instead of failing later at import.
- Any new module must be typed strictly, including tests, which is why the
  packaging test declares its return types and its helpers are annotated.
- The packaging test cannot use `tomllib`. When the minimum version moves to
  3.11, that helper can be replaced with a standard-library parser in one
  place, and this ADR records why it was written that way.
- `pip install -e ".[dev]"` is the only install step; there is no separate
  requirements file to drift out of sync with `pyproject.toml`.
