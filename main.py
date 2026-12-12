import os

TIP = (
    "Tip: swap your bathroom scale's batteries — it logged 214 midnight "
    "weigh-ins and 41 'starting Mondays,' and waking it syncs both to "
    "the family app."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
