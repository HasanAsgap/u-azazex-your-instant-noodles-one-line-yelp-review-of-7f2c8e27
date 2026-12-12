import os

LINE = (
    "★☆☆☆☆ Emergency pack, not a lifestyle: third boil this week at 2:07 a.m., "
    "eaten from the pan beside an unwashed mug — five stars for my broth, one "
    "for you and the 9 a.m. deadline you are avoiding."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
