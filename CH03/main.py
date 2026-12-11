"""
File System Explorer - Recursive Directory Search
COSC 2436 - Chapter 3: Recursion
"""


def trace_enter(label, depth):
    indent = "  " * depth
    print(indent + "-> entering: " + str(label))


def trace_exit(label, depth):
    indent = "  " * depth
    print(indent + "<- exiting: " + str(label))


def find_file(structure, target_name, current_path="", depth=0):
    new_path = current_path + "/" + structure["name"]
    trace_enter(new_path, depth)

    if structure["type"] == "file":
        if structure["name"] == target_name:
            trace_exit(new_path + " (FOUND!)", depth)
            return new_path

        trace_exit(new_path, depth)
        return None

    if structure["type"] == "folder":
        for item in structure["contents"]:
            result = find_file(item, target_name, new_path, depth + 1)
            if result is not None:
                trace_exit(new_path, depth)
                return result

        trace_exit(new_path, depth)
        return None

    trace_exit(new_path, depth)
    return None


def count_files(structure, depth=0):
    trace_enter(structure["name"], depth)

    if structure["type"] == "file":
        trace_exit(structure["name"], depth)
        return 1

    if structure["type"] == "folder":
        total = 0
        for item in structure["contents"]:
            total += count_files(item, depth + 1)

        trace_exit(structure["name"], depth)
        return total

    trace_exit(structure["name"], depth)
    return 0


def total_size(structure, depth=0):
    trace_enter(structure["name"], depth)

    if structure["type"] == "file":
        trace_exit(structure["name"], depth)
        return structure["size"]

    if structure["type"] == "folder":
        running_total = 0
        for item in structure["contents"]:
            running_total += total_size(item, depth + 1)

        trace_exit(structure["name"], depth)
        return running_total

    trace_exit(structure["name"], depth)
    return 0


def print_tree_with_depth(structure, depth=0):
    print("  " * depth + structure["name"])

    if structure["type"] == "file":
        return

    if structure["type"] == "folder":
        for item in structure["contents"]:
            print_tree_with_depth(item, depth + 1)


if __name__ == "__main__":
    sample_structure = {
        "name": "root",
        "type": "folder",
        "contents": [
            {"name": "readme.txt", "type": "file", "size": 120},
            {
                "name": "docs",
                "type": "folder",
                "contents": [
                    {"name": "notes.txt", "type": "file", "size": 200},
                    {
                        "name": "archive",
                        "type": "folder",
                        "contents": [
                            {"name": "old.txt", "type": "file", "size": 50},
                        ],
                    },
                ],
            },
            {"name": "empty_folder", "type": "folder", "contents": []},
        ],
    }

    print("=== Searching for notes.txt ===")
    found_path = find_file(sample_structure, "notes.txt")
    print("Result:", found_path)

    print("\n=== Searching for missing.txt ===")
    missing_path = find_file(sample_structure, "missing.txt")
    print("Result:", missing_path)

    print("\n=== Counting files ===")
    print("Total files:", count_files(sample_structure))

    print("\n=== Total size ===")
    print("Total size:", total_size(sample_structure))

    print("\n=== Tree view ===")
    print_tree_with_depth(sample_structure)