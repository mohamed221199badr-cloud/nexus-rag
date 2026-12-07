"""Smoke tests for the packaging skeleton.

The first test guards packaging drift: the version in ``pyproject.toml`` and
``nexus_rag.__version__`` must never disagree. If they do, the built wheel and
the reported version lie about each other, and the mistake surfaces far from
here.
"""

from __future__ import annotations

import re
from pathlib import Path

import nexus_rag

PYPROJECT = Path(__file__).resolve().parents[1] / "pyproject.toml"
SEMVER = re.compile(r"\d+\.\d+\.\d+")


def read_project_version(pyproject_text: str) -> str:
    """Return the ``version`` value of the ``[project]`` table.

    The project supports Python 3.10 and has zero runtime dependencies, so the
    standard-library ``tomllib`` (3.11+) is not available and ``tomli`` is not
    a dependency. Only one scalar from one table is needed, so exactly that is
    read, and anything unexpected fails loudly instead of silently passing.
    """
    section = ""
    for raw_line in pyproject_text.splitlines():
        line = raw_line.strip()
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1].strip()
            continue
        if section != "project":
            continue
        match = re.fullmatch(r'version\s*=\s*"([^"]+)"', line)
        if match:
            return match.group(1)
    raise AssertionError("no version field in the [project] table of pyproject.toml")


def test_version_matches_pyproject() -> None:
    declared = read_project_version(PYPROJECT.read_text(encoding="utf-8"))
    assert declared == nexus_rag.__version__, (
        f"pyproject.toml declares {declared!r} but nexus_rag.__version__ is "
        f"{nexus_rag.__version__!r}: bump both in the same commit"
    )


def test_version_is_semver() -> None:
    assert SEMVER.fullmatch(nexus_rag.__version__), nexus_rag.__version__


def test_no_runtime_dependencies() -> None:
    """The skeleton must stay dependency-free: a runtime dependency appearing
    here means features were started before the structure was verified."""
    text = PYPROJECT.read_text(encoding="utf-8")
    assert re.search(r"(?m)^dependencies\s*=\s*\[\s*\]\s*$", text), (
        "the [project] table must keep dependencies = [] in this unit"
    )
