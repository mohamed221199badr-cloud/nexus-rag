# Nexus RAG Engine

A general, domain-agnostic RAG engine: upload any document, ask a question in
Arabic or English, and get an answer that points back to the exact place in the
source, or an explicit "I could not find it".

Retrieval here is treated as evidence, not as a prompt trick: every answer
carries citations, and a question the documents do not support is refused
instead of guessed.

This repository is being built in small reviewed units. Unit 1 is the skeleton
only: packaging, layout, and the three commands below. No RAG logic yet.

## Run

```bash
make install   # editable install plus dev tools (pytest, ruff, mypy)
make lint      # ruff check + mypy
make test      # pytest
```

Requires Python 3.10 or newer. Runtime dependencies: none.
