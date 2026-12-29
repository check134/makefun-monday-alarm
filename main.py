LINE = (
    "Sorry I'm late — my 7:00 alarm resigned, my keys moved into "
    "the fridge, and I'm apologizing to my cat, in one wet sock, "
    "for waking up in his apartment."
)


def main() -> None:
    assert LINE.strip(), "entry must not be empty"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"entry is {len(LINE)} characters, over 160"
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
