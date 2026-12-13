# Nexus RAG

Nexus RAG is a project to build a reusable, domain-agnostic retrieval-augmented generation (RAG) engine that other applications can plug into. The goal is to let an application provide its own documents and get answers grounded in relevant passages from those documents.

The engine will handle document ingestion, indexing, retrieval, and answer generation. The host application will decide who can access which documents and own the user interface, business rules, and workflows. Nexus RAG will not be a standalone chatbot or encode rules for any one domain.

The repository is being rebuilt from scratch. The book and the code will grow together, one chapter at a time. The engine described above is the goal, not an implementation available in this branch today.

## Episode 01: a runnable checkpoint

[About the Course](https://www.youtube.com/watch?v=Vv6e2Rb1Q6w) is episode 01 in
[mini-RAG's course table](https://github.com/bakrianoo/mini-rag#the-course).
It has no companion code. This checkpoint is our own exercise in making a
project runnable by someone else, not an implementation from the video.

From the repository directory, run these with Python 3 (verified on 3.10.12):

```sh
python3 -I checkpoint.py
python3 -I checkpoint.py --help
python3 -I -m unittest discover -s tests -v
```

No package installation, secrets, or services are needed. Successful execution
reports the status of this checkpoint, not of the future engine. The command is
for the reader of the book, not an integration interface for host applications.
