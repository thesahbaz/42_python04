#!/usr/bin/env python3
import sys
from typing import IO


def reader(file_name: str) -> str | None:
    file: IO[str] | None = None
    try:
        file = open(file_name, "r", encoding="utf-8")
        return file.read()
    except OSError as e:
        print(f"Error opening file '{file_name}': {e}")
        return None
    except UnicodeError as e:
        print(f"Error decoding file content '{file_name}': {e}")
        return None
    finally:
        if file is not None:
            file.close()


def display_file(file_name: str, content: str) -> None:
    print("---\n")
    print(content, end="" if content.endswith("\n") else "\n")
    print("\n---")
    print(f"File '{file_name}' closed.")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    
    file_name = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{file_name}'")
    content = reader(file_name)
    if content is None:
        return
    display_file(file_name, content)


if __name__ == "__main__":
    main()
