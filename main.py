import os

ENTRY = "It works on my machine because mine still has March's .env, the old Node, and one database row I hand-fixed at 2:47 a.m. and told no one about."


def main():
    assert "\n" not in ENTRY and len(ENTRY) <= 200, "entry must be one line of at most 200 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
