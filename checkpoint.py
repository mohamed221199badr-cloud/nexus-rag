"""A runnable checkpoint for the first Nexus RAG lesson."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Report what is available in the Nexus RAG course checkpoint."
    )
    parser.parse_args()
    print("Nexus RAG: checkpoint ready; engine not implemented.")


if __name__ == "__main__":
    main()
