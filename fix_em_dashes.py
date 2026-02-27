#!/usr/bin/env python3
"""
Replace em dashes ( -- ) with en dashes ( - ) in coursework markdown files.
Only replaces in prose text, NOT inside code blocks (``` ... ```).
"""

import os
import re

COURSEWORK_DIR = "/Users/king/nea-project/coursework"
DIRS_TO_PROCESS = ["analysis", "design", "development"]

def fix_em_dashes_in_file(filepath):
    """Replace ' -- ' with ' - ' in prose text, skipping code blocks."""
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    in_code_block = False
    changes = 0
    new_lines = []

    for line in lines:
        if line.strip().startswith('```'):
            in_code_block = not in_code_block
            new_lines.append(line)
            continue

        if in_code_block:
            new_lines.append(line)
            continue

        # Replace em dashes in prose
        new_line = line.replace(' -- ', ' - ')
        if new_line != line:
            changes += line.count(' -- ')
        new_lines.append(new_line)

    if changes > 0:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)

    return changes


def main():
    total_changes = 0
    total_files = 0

    for subdir in DIRS_TO_PROCESS:
        dir_path = os.path.join(COURSEWORK_DIR, subdir)
        if not os.path.exists(dir_path):
            continue

        for filename in sorted(os.listdir(dir_path)):
            if not filename.endswith('.md'):
                continue

            filepath = os.path.join(dir_path, filename)
            changes = fix_em_dashes_in_file(filepath)
            if changes > 0:
                total_files += 1
                total_changes += changes
                print(f"  {subdir}/{filename}: {changes} replacements")

    print(f"\nTotal: {total_changes} em dashes replaced across {total_files} files")


if __name__ == '__main__':
    main()
