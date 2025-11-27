import fileinput
import os
import sys


def rename_project(new_name):
    old_name = "core"

    if not os.path.exists(old_name):
        print(f"Error: Directory '{old_name}' not found. Have you already renamed it?")
        sys.exit(1)

    if os.path.exists(new_name):
        print(f"Error: Directory '{new_name}' already exists.")
        sys.exit(1)

    print(f"Renaming '{old_name}' to '{new_name}'...")

    # Files to update
    files_to_update = [
        "manage.py",
        os.path.join(old_name, "settings.py"),
        os.path.join(old_name, "wsgi.py"),
        os.path.join(old_name, "asgi.py"),  # In case it exists
    ]

    for file_path in files_to_update:
        if os.path.exists(file_path):
            print(f"Updating {file_path}...")
            with fileinput.FileInput(file_path, inplace=True) as file:
                for line in file:
                    print(line.replace(f"{old_name}.", f"{new_name}."), end="")
        else:
            print(f"Skipping {file_path} (not found)")

    # Rename directory
    print(f"Renaming directory '{old_name}' to '{new_name}'...")
    os.rename(old_name, new_name)

    print("Done! Project renamed successfully.")
    print("You can now run: docker-compose up --build")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python rename_project.py <new_project_name>")
        sys.exit(1)

    new_name = sys.argv[1]
    rename_project(new_name)
