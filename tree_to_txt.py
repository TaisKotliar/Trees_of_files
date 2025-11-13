import os

def build_tree(dir_path, prefix=""):
    entries = sorted(os.listdir(dir_path))
    tree_lines = []
    for i, entry in enumerate(entries):
        path = os.path.join(dir_path, entry)
        connector = "└── " if i == len(entries) - 1 else "├── "
        tree_lines.append(prefix + connector + entry)
        if os.path.isdir(path):
            extension = "    " if i == len(entries) - 1 else "│   "
            tree_lines.extend(build_tree(path, prefix + extension))
    return tree_lines


def main():
    folder = input("Enter the folder path: ").strip()
    if not os.path.isdir(folder):
        print("Error: This folder does not exist.")
        return

    tree = [os.path.basename(folder) or folder]
    tree.extend(build_tree(folder))

    output_file = os.path.join(folder, "folder_structure.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(tree))

    print(f"\nThe structure is saved to a file.: {output_file}")


if __name__ == "__main__":
    main()
