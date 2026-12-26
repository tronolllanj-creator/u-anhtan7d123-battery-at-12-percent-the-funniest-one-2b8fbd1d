import os

TEXT = "I'm ghosting you because I saw the frayed 2019 cable; my 12% loyalty finally expired."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    content = (TEXT + chr(10))
    assert 1 <= len(content) <= 140 and content.strip(), "bad content"

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    try:
        alt = "/output/entry.txt"
        if os.path.abspath(path) != alt:
            os.makedirs("/output", exist_ok=True)
            with open(alt, "w", encoding="utf-8") as f2:
                f2.write(content)
    except Exception:
        pass

    print(path)
    print(len(content))


main()