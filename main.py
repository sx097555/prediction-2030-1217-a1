import os

# One-line 2030 prediction: self-driving cars are plausible by then,
# but the family guilt trip is timeless. The twist lands last.
ENTRY = (
    "In 2030, Grandma will video-call from her self-driving car "
    "to ask why I never visit — while parked outside my house."
)

assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
