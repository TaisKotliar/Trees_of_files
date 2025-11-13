import os

def build_tree(dir_path, prefix=""):
    entries = sorted(os.listdir(dir_path))
    for i, entry in enumerate(entries):
        path = os.path.join(dir_path, entry)
        connector = "└── " if i == len(entries) - 1 else "├── "
        print(prefix + connector + entry)
        if os.path.isdir(path):
            extension = "    " if i == len(entries) - 1 else "│   "
            build_tree(path, prefix + extension)


def main():
    folder = input("Enter the folder path: ").strip()
    if not os.path.isdir(folder):
        print("Error: This folder does not exist.")
        return

    print(os.path.basename(folder) or folder)
    build_tree(folder)


if __name__ == "__main__":
    main()
