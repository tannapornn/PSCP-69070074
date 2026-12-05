"""AEIOU"""
def main():
    """AEIOU"""
    text = input().lower()
    vowels = ['a', 'e', 'i', 'o', 'u']
    for _ in vowels:
        count = text.count(_)
        if count > 0:
            print(_, ":", count)
main()
