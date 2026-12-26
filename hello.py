"""Small example module used to show the project layout and CI in action."""

from __future__ import annotations


def greet(name: str = "world") -> str:
    """Return a friendly greeting for ``name``."""
    name = name.strip()
    if not name:
        raise ValueError("name must not be empty")
    return f"Hello, {name}!"


def main() -> None:
    print(greet())


if __name__ == "__main__":
    main()
