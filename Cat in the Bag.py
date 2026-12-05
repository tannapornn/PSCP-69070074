"""Cat in the Bag"""
def main():
    """Cat in the Bag"""
    cats = []

    while True:
        line = input().strip()
        if line == "-1":
            break
        name = line.lower()
        if "cat" in name:
            cats.append(name)

    print(f"The number of cat in bag {len(cats)}")
    print(f"List of cat {cats}")
main()
