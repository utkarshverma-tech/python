import os

def list_directory(path='.'):
    """
    Prints the contents of the directory given by `path`.
    If no path is provided, it defaults to the current directory.
    """
    try:
        entries = os.listdir(path)  # returns names of all entries (files + subdirs) :contentReference[oaicite:1]{index=1}
        print(f"Contents of '{path}':")
        for name in entries:
            print(name)
    except FileNotFoundError:
        print(f"Error: Directory '{path}' does not exist.")
    except NotADirectoryError:
        print(f"Error: '{path}' is not a directory.")
    except PermissionError:
        print(f"Error: Permission denied for accessing '{path}'.")
    except OSError as e:
        # catch other OS-related errors
        print(f"OS error: {e}")

if __name__ == "__main__":
    # Example usage:
    # List contents of the current directory
    list_directory()
    print("\n---\n")
    # List contents of a custom directory
    some_dir = "/path/to/some/folder"
    list_directory(some_dir)
