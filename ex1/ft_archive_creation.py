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


def display_file(content: str) -> None:
    print("---\n")
    print(content, end="" if content.endswith("\n") else "\n")
    print("\n---")


def transform(content: str) -> str:
    return "\n".join(f"{line}#" for line in content.splitlines()) + "\n"


def save_file(file_name: str, content: str) -> bool:
    file: IO[str] | None = None
    try:
        file = open(file_name, "w", encoding="utf-8")
        file.write(content)
        return True
    except OSError as e:
        print(f"Error saving data '{file_name}': {e}")
        return False
    finally:
        if file is not None:
            file.close()


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return
    file_name = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{file_name}'")
    content = reader(file_name)
    if content is None:
        return
    display_file(content)
    print(f"File '{file_name}' closed.", end="\n\n")
    print("Transform data:")
    new_content = transform(content)
    display_file(new_content)
    try:
        name = input("Enter new file name (or empty): ")
    except EOFError:
        print()
        name = ""
    if name == "":
        print("Not saving data.")
        return
    print(f"Saving data to '{name}'")
    saved = save_file(name, new_content)
    if saved:
        print(f"Data saved in file '{name}'.")


if __name__ == "__main__":
    main()
