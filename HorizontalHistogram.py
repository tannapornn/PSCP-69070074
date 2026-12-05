"""HorizontalHistogram"""
def main():
    """HorizontalHistogram"""
    text = input()

    count = {}
    for ch in text:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1

    letters = sorted(count.keys(), key=lambda c: (c.isupper(), c))

    for ch in letters:
        bar = ""
        for i in range(count[ch]):

            if i > 0 and i % 5 == 0:
                bar += "|"
            bar += "-"
        print(ch + " : " + bar)
main()
