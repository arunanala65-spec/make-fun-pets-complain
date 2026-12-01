import os

# Pets Complain: One Line, One Laugh — final line (R21 revision, wording unchanged from R20 lock).
LINE = "You hid my pill in cheese like I wouldn't smell it. I ate the cheese and spit the pill on your rug."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
