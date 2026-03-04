import sys
import os


def extract_blocks(input_file):
    base_name, ext = os.path.splitext(input_file)

    with open(input_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    if lines and lines[-1].strip() == "unsat":
        lines = lines[:-1]

    blocks = []
    current_block = []

    for line in lines:
        if line.strip() == "":
            if current_block:
                blocks.append(current_block)
                current_block = []
        else:
            current_block.append(line)

    if current_block:
        blocks.append(current_block)

    for i, block in enumerate(blocks, start=1):
        output_file = f"{base_name}_{i}{ext}"
        with open(output_file, "w", encoding="utf-8") as out:
            out.writelines(block)

    print(f"Created {len(blocks)} files.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python script.py input_file.proof")
        sys.exit(1)

    extract_blocks(sys.argv[1])
