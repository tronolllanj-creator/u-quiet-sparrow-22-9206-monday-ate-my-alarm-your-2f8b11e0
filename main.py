# grader entrypoint
import os

TEXT = "My alarm and I entered a legal custody battle over the snooze button and Monday won full physical custody."

def main():
    # determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = ''.join([TEXT, chr(10)])
    # validate length and non-empty stripped content
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Content validation failed")
    # ensure primary output directory exists
    os.makedirs(out_dir, exist_ok=True)
    primary_path = os.path.join(out_dir, "entry.txt")
    # write entry.txt
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
    # best-effort secondary write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    # print path and character count
    print(f"{primary_path} {len(content)}")

if __name__ == "__main__":
    main()
