"""BigFrame"""
def main():
    """BigFrame"""
    texts = []
    for _ in range(5):
        texts.append(input())
    longest = len(texts[0])
    for text in texts:
        if len(text) > longest:
            longest = len(text)
    print("*" * (longest + 4))
    for text in texts:
        spaces = longest - len(text)
        print("* " + text + " " * spaces + " *")
    print("*" * (longest + 4))
main()
