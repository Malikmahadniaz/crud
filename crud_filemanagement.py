from pathlib import Path


def read_files_and_folders():
    path = Path('')
    items = list(path.rglob('*'))

    if not items:
        print("\nNo files or folders found.\n")
        return

    print("\nCurrent Files & Folders:\n")
    for i, item in enumerate(items, start=1):
        print(f"{i}. {item}")
    print()


def create_file():
    try:
        read_files_and_folders()
        file_name = input("Enter the name of the file to create: ").strip()
        file_path = Path(file_name)

        if file_path.exists():
            print("File already exists.")
            return

        content = input("Enter the content of the file: ")

        with file_path.open('w') as f:
            f.write(content)

        print("File created successfully.\n")

    except Exception as e:
        print(f"Error occurred: {e}")


def read_file():
    try:
        read_files_and_folders()
        name = input("Enter the file name to read: ").strip()
        file_path = Path(name)

        if file_path.exists() and file_path.is_file():
            with file_path.open('r') as f:
                print("\nFile Content:\n")
                print(f.read())
            print("\nFile read successfully.\n")
        else:
            print("File does not exist.\n")

    except Exception as e:
        print(f"Error occurred: {e}")


def update_file():
    try:
        read_files_and_folders()
        name = input("Enter the file name to update: ").strip()
        file_path = Path(name)

        if not (file_path.exists() and file_path.is_file()):
            print("File does not exist.\n")
            return

        print("\n1. Rename file")
        print("2. Overwrite content")
        print("3. Append content")

        try:
            choice = int(input("Choose update option: "))
        except ValueError:
            print("Invalid input. Please enter a number.\n")
            return

        if choice == 1:
            new_name = input("Enter new file name: ").strip()
            new_path = Path(new_name)

            if new_path.exists():
                print("A file with that name already exists.\n")
                return

            file_path.rename(new_path)
            print("File renamed successfully.\n")

        elif choice == 2:
            data = input("Enter new content to overwrite: ")
            with file_path.open('w') as f:
                f.write(data)
            print("File overwritten successfully.\n")

        elif choice == 3:
            data = input("Enter content to append: ")
            with file_path.open('a') as f:
                f.write("\n" + data)
            print("Content appended successfully.\n")

        else:
            print("Invalid option.\n")

    except Exception as e:
        print(f"Error occurred: {e}")


def delete_file():
    try:
        read_files_and_folders()
        name = input("Enter the file name to delete: ").strip()
        file_path = Path(name)

        if file_path.exists() and file_path.is_file():
            confirm = input("Are you sure you want to delete this file? (y/n): ")

            if confirm.lower() == 'y':
                file_path.unlink()
                print("File deleted successfully.\n")
            else:
                print("Delete operation cancelled.\n")
        else:
            print("File does not exist.\n")

    except Exception as e:
        print(f"Error occurred: {e}")


def menu():
    while True:
        print("====== FILE MANAGER ======")
        print("1. Create a file")
        print("2. Read a file")
        print("3. Update a file")
        print("4. Delete a file")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.\n")
            continue

        if choice == 1:
            create_file()
        elif choice == 2:
            read_file()
        elif choice == 3:
            update_file()
        elif choice == 4:
            delete_file()
        elif choice == 5:
            print("Exiting program...")
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    menu()