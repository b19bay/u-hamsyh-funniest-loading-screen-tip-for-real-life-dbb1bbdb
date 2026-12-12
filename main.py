import os

TIP = (
    "Tip: change your bathroom scale's batteries today — it logged 214 "
    "midnight raids and 41 'starting Mondays,' and tomorrow it starts "
    "telling the truth."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
