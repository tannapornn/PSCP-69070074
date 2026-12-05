"""B - Fully pair?"""
def main():
    """B - Fully pair?"""
    letters = input().strip()
    counts = {}

    for letter in letters:
        counts[letter] = counts.get(letter, 0) + 1

    unpaired = ""

    for letter in letters:
        if counts[letter] % 2 == 1:
            unpaired += letter
            counts[letter] = 0  # ป้องกันพิมพ์ตัวเดิมซ้ำ

    if unpaired:
        print(unpaired)
    else:
        print("fully paired")
main()
