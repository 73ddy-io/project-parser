import os
import json
import argparse


def load_rules(rules_path):
    """Load parsing rules from the rules.json file."""
    if not os.path.exists(rules_path):
        return {"skip_folders": [], "skip_extensions": [], "skip_files": []}

    try:
        with open(rules_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return {
                "skip_folders": data.get("skip_folders", []),
                "skip_extensions": [ext.lower() for ext in data.get("skip_extensions", [])],
                "skip_files": data.get("skip_files", []),
            }
    except Exception:
        return {"skip_folders": [], "skip_extensions": [], "skip_files": []}


def should_skip(path, skip_folders, skip_extensions, skip_files):
    """Check whether a file or folder should be skipped."""
    name = os.path.basename(path)

    # Skip specific folders by name
    if os.path.isdir(path) and name in skip_folders:
        return True

    if os.path.isfile(path):
        # Skip specific files by name
        if name in skip_files:
            return True

        # Skip files by extension
        _, ext = os.path.splitext(name.lower())
        if ext in skip_extensions:
            return True

    return False


def read_file_content(file_path):
    """Read file content using different possible encodings."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except UnicodeDecodeError:
        try:
            with open(file_path, "r", encoding="cp1251") as f:
                return f.read()
        except Exception:
            return "[Failed to read file (binary or corrupted encoding)]"
    except Exception:
        return "[File read error]"


def parse_folder(root_folder, output_md_path):
    """Parse a folder and save results to a Markdown file."""
    rules_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rules.json")
    rules = load_rules(rules_path)
    skip_folders = rules["skip_folders"]
    skip_extensions = rules["skip_extensions"]
    skip_files = rules["skip_files"]

    lines = []
    lines.append(f"# Folder parsing: {root_folder}")
    lines.append("")  # Empty line for proper header spacing

    for root, dirs, files in os.walk(root_folder):
        # Filter out skipped folders
        dirs[:] = [
            d for d in dirs
            if not should_skip(os.path.join(root, d), skip_folders, skip_extensions, skip_files)
        ]

        rel_path = os.path.relpath(root, root_folder)
        if rel_path == ".":
            rel_path = ""

        for file_name in files:
            file_path = os.path.join(root, file_name)
            if should_skip(file_path, skip_folders, skip_extensions, skip_files):
                continue

            rel_file_path = os.path.join(rel_path, file_name) if rel_path else file_name

            # Markdown 1.2 compatible format
            lines.append(f"## {rel_file_path}")
            lines.append("")  # Empty line before code block
            lines.append("```
            lines.append(read_file_content(file_path))
            lines.append("```")
            lines.append("")  # Empty line after code block

    # Write results to Markdown without printing content to console
    with open(output_md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def parse_args():
    parser = argparse.ArgumentParser(
        description="Parse a folder into a Markdown file with file contents."
    )
    parser.add_argument(
        "folder",
        help="Path to the root folder for parsing."
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Path to the output .md file (default: result.md in current folder).",
        default="result.md",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    folder_to_parse = os.path.abspath(args.folder)

    if not os.path.isdir(folder_to_parse):
        print(f"Error: Folder '{folder_to_parse}' not found or is not a directory.")
        raise SystemExit(1)

    output_md = os.path.abspath(args.output)
    parse_folder(folder_to_parse, output_md)
    print(f"✅ Folder parsed successfully! Output saved to: {output_md}")
