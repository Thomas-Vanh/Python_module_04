#!/usr/bin/env python3
import sys
import typing


def ft_archive_creation() -> None:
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
            print("---")
        finally:
            file.close()
            print(f"File '{sys.argv[1]}' closed.")
    except FileNotFoundError as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
        return
    except PermissionError as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
        return
    except Exception as e:
        print(f"Error opening file '{sys.argv[1]}: {e}")
        return
    print("Transform data:\n---\n")
    lines: list[str] = content.splitlines()
    new_txt: str = ""
    for line in lines:
        if line == lines[-1] and not line == "":
            new_txt += line + "#"
        elif line == "":
            new_txt += line
        else:
            new_txt += line + "#" + "\n"
    print(new_txt, "\n---")
    try:
        usr_inpt: str = input("Enter new file name (or empty):")
        if usr_inpt == "" or usr_inpt == " ":
            print("\nNot saving data.")
            return
        else:
            print(f"Saving data to '{usr_inpt}'")
            f_name: typing.IO[str] = open(usr_inpt, "w")
            f_name.write(new_txt)
            print(f"Data saved in file '{usr_inpt}'.")
    except EOFError:
        print("\nUser raised EOFError : Not saving data")


if __name__ == "__main__":
    ft_archive_creation()
