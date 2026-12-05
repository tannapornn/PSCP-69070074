"""การนับสระ"""
def main():
    """การนับสระ"""
    word = input()
    count = 0
    for _ in word:
        if _ in ("a", "e", "i", "o", "u"):
            count += 1
    print(count)
main()
