import os

LINE = (
    "You left me with a sticky note saying 'back Sunday' and a neighbor who "
    "watered my plastic cousin twice, so I died of embarrassment before "
    "thirst got the chance."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
