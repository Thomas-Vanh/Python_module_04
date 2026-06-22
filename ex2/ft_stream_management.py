#!/usr/bin/env python3
import sys
import typing


def ft_stream_management() -> None:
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
        sys.stderr.write(f"[STDERR] Error opening file '{sys.argv[1]}': {e}")
        return
    except PermissionError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{sys.argv[1]}': {e}")
        return
    except Exception as e:
        sys.stderr.write(f"[STDERR] Error opening file '{sys.argv[1]}: {e}")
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
    sys.stdout.write("Enter new file name (or empty):")
    sys.stdout.flush()
    try:
        usr_inpt: str = sys.stdin.readline()
        usr_inpt_c: str = usr_inpt.strip()
        if usr_inpt == "":
            print("\nNot saving data.")
            return
        else:
            print(f"Saving data to '{usr_inpt_c}'")
            f_name: typing.IO[str] = open(usr_inpt_c, "w")
            f_name.write(new_txt)
            print(f"Data saved in file '{usr_inpt_c}'.")
    except PermissionError as e:
        sys.stderr.write(f"[STDERR] Error opening file {usr_inpt_c}: {e}\n")
        print("Not saving data.")
    except FileNotFoundError as e:
        sys.stderr.write(f"[STDERR] Error opening file {usr_inpt_c}: {e}\n")
        print("Not saving data.")
    except TypeError as e:
        sys.stderr.write(f"[STDERR] Error opening file {usr_inpt_c}: {e}\n")
        print("Not saving data.")
    except Exception as e:
        sys.stderr.write(f"[STDERR] Error opening file {usr_inpt_c}: {e}\n")
        print("Not saving data.")


if __name__ == "__main__":
    ft_stream_management()
