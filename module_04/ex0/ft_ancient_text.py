import sys


if __name__ == "__main__":
    argv = sys.argv[1:]
    argc = len(argv)
    try:
        file_name = argv[0]
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{file_name}'\n---\n")
        file = open(file_name)
        print(file.read())
        file.close()
        print(f"\n---\nFile '{file_name}' closed.")
    except IndexError:
        print("Usage ft_ancient_text.py <file>")
    except FileNotFoundError as e:
        print(f"Error opening file: {e}")
    except PermissionError as e:
        print(f"Error opening file: {e}")
