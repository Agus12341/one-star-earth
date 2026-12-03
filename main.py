import os

TEXT = "One star: the ground transport was a three-hour queue of honking metal boxes called rush hour, yet the hotel still billed it as a scenic transfer. The one moon was tasteful, but I will not be returning."


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
