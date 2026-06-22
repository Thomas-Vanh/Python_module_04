#!/usr/bin/env python3

def secure_archive(f_name: str, op: str, msg: str = "") -> tuple[bool, str]:
    if op == "r":
        try:
            with open(f_name, "r") as f:
                content: str = f.read()
                return True, content
        except FileNotFoundError as e:
            return False, str(e)
        except PermissionError as e:
            return False, str(e)
        except Exception as e:
            return False, str(e)
    elif op == "w":
        try:
            with open(f_name, "w") as f:
                f.write(msg)
                return True, f"Content successfully written to {f_name}"
        except PermissionError as e:
            return False, str(e)
        except FileNotFoundError as e:
            return False, str(e)
        except TypeError as e:
            return False, str(e)
        except Exception as e:
            return False, str(e)
    return False, f"Error no such operations {op}"


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file", "r"), "\n")
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("txt.txt", "r"), "\n")
    print("Using 'secure_archive' to read from a regular file:")
    content: tuple[bool, str] = secure_archive("ancient_fragment.txt", "r")
    print(content, "\n")
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("test", "w", content[1]))
