"""Write the fridge's one-line complaint for make.fun."""

from pathlib import Path


COMPLAINT = 'You open me at 2 a.m., stare like I owe you answers, take the cheese, and close me on my light — I am a fridge, not a streaming service with snacks.'

ENTRY_PATH = Path("/output/entry.txt")


def encode_entry(line: str) -> bytes:
    """Terminate the UTF-8 line with a single LF on every platform."""
    return line.encode("utf-8") + b"\n"


def write_entry(destination: Path, line: str) -> None:
    """Create the output directory and replace any previous entry."""
    content = encode_entry(line)

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(content)


def main() -> None:
    """Submit the fixed complaint without reading stdin or printing it."""
    write_entry(ENTRY_PATH, COMPLAINT)


if __name__ == "__main__":
    main()
