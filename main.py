import os

SENTENCE = (
    "We stayed in because your spare key has judged us from the junk drawer "
    "for months, and we wanted one quiet night with the TV remote before "
    "you jangle us back into grocery runs."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
