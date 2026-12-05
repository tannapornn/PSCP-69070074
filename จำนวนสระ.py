"""จำนวนสระ"""
def main():
    """จำนวนสระ"""
    num = int(input())
    word = []
    count = 0
    for _ in range(num):
        alphabet = str(input().upper())
        word.append(alphabet)
        if alphabet in ("A", "E", "I", "O", "U"):
            count += 1
    print(count)
main()
