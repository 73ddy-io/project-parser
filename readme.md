# Folder-to-Markdown Parser

A simple Python tool that converts an entire folder structure into a single Markdown file with all file contents.

## Features
- Recursively scans folders and files
- Supports UTF-8 and CP1251 encodings
- Configurable skip rules via `rules.json`
- Clean Markdown output for GitHub/Obsidian

## Installation
```bash
pip install argparse  # Usually pre-installed
```

## Usage
```bash
python parser.py /path/to/folder -o result.md
```

**Arguments:**
- `folder` - Path to parse (required)
- `-o, --output` - Output file (default: `result.md`)

## Configuration
Create `rules.json` in the script directory:
```json
{
  "skip_folders": ["node_modules", ".git", "build"],
  "skip_extensions": [".png", ".jpg", ".exe", ".zip"],
  "skip_files": ["README.md", ".env"]
}
```

## Example Output
```
# Folder parsing: /my/project

## src/main.py
```
print("Hello World!")
```

## README.md
```
# My Project
...
```
```

## Output Format
- `## filename` headers
- Standard ```` ``````` code blocks
- Perfect for GitHub READMEs, Obsidian vaults, or documentation