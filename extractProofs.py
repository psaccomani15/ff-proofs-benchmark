import sys
import os


def extract_blocks(input_file, output_base=None):
    if output_base is None:
        base_name, ext = os.path.splitext(input_file)
    else:
        base_name = output_base
        ext = ".proof"

    block_idx = 0
    current_block = []
    in_proof = False

    with open(input_file, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()

            if stripped == "":
                if current_block and in_proof:
                    block_idx += 1
                    output_file = f"{base_name}_{block_idx}{ext}"
                    with open(output_file, "w", encoding="utf-8") as out:
                        out.writelines(current_block)
                current_block = []
                in_proof = False
            elif stripped == "unsat":
                if current_block and in_proof:
                    block_idx += 1
                    output_file = f"{base_name}_{block_idx}{ext}"
                    with open(output_file, "w", encoding="utf-8") as out:
                        out.writelines(current_block)
                break
            else:
                if not current_block and stripped.startswith("m "):
                    in_proof = True
                current_block.append(line)

    # Flush last block if file doesn't end with blank line or unsat
    if current_block and in_proof:
        block_idx += 1
        output_file = f"{base_name}_{block_idx}{ext}"
        with open(output_file, "w", encoding="utf-8") as out:
            out.writelines(current_block)

    if block_idx == 0:
        print(f"Skipping {input_file}: no proof blocks found.")
    else:
        print(f"Created {block_idx} files from {input_file}.")


if __name__ == "__main__":
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("Usage: python script.py input_file [output_base]")
        sys.exit(1)

    output_base = sys.argv[2] if len(sys.argv) == 3 else None
    extract_blocks(sys.argv[1], output_base)
