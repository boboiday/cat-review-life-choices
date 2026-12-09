import os

ENTRY = "He leaves me, white and round, to earn money for a bigger house, then returns too tired to enjoy either of us."


def main():
    # One breath, one verdict: keep the review inside the gate.
    assert 1 <= len(ENTRY) <= 199 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
