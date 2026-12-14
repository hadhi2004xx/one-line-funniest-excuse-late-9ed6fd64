import os

LINE = "Sorry, my GPS started crying about her divorce, so I missed three turns consoling her."

def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
