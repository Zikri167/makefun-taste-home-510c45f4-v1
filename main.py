import os

LINE = (
    "Dad's roast potatoes parboil eight minutes, get shaken rough in the "
    "colander, then roast in spitting goose fat till they crunch audibly; "
    "he guards the tray like a bouncer."
)


def main():
    path = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
