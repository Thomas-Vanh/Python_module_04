#!/usr/bin/env python3
import sys
import typing


def ft_ancient_text() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    print("=== Cyber Archives Recovery ===")
    try:
        print(f"Accessing file '{sys.argv[1]}'")
        file: typing.IO[str] = open(sys.argv[1], "r")
        try:
            content: str = file.read()
            print("---\n")
            print(content)
            print("\n---")
        finally:
            file.close()
            print(f"File '{sys.argv[1]}' closed.")
    except (PermissionError, FileNotFoundError, Exception) as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
        return


if __name__ == "__main__":
    ft_ancient_text()
