import os

ENTRY = (
    "I ate the navy sock because you ran it on heavy-duty with three wet "
    "towels and loose coins, slammed my door, and called that a load; "
    "I call it overtime pay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
