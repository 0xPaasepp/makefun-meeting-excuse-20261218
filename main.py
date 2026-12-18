import os

LINE = (
    "Sorry, I delivered my update to the showerhead, "
    "and my brain marked the meeting done."
)


def main():
    assert 1 <= len(LINE) <= 150
    assert len(LINE.split()) <= 20
    assert LINE.endswith(".") and LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
