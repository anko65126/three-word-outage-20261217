"""Write the three-word outage alert to /output/entry.txt."""

import os

ALERT = (
    "PRODUCTION IS DOWN "
    "(the deploy worked perfectly on the first try, which is how "
    "we knew something was very wrong)"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ALERT + "\n")


if __name__ == "__main__":
    main()
