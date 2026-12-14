import os

LINE = (
    "After being snooze-slapped at 7:00, 7:09, and 7:18 every morning, "
    "I unionized; today's silence is my legally protected strike."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
