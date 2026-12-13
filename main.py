# Being-human product review: dead battery, rain knees, fridge mission forgotten.
import os

ENTRY = 'Battery dead by 3 p.m., knees forecast rain, and I opened fridge with no memory of the mission — would not buy again: ★★☆☆☆'


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
