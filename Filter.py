"""Filter"""
def main():
    """Filter"""
    text = input().strip()
    limit = float(input())

    text = text[1:-1]

    data = {}
    for pair in text.split(","):
        if ":" not in pair:
            continue
        key, value = pair.split(":")
        key = key.strip().strip("\"'")
        data[key] = float(value.strip())

    ids = sorted(data.keys())
    found = False

    for sid in ids:
        if data[sid] >= limit:
            print(sid + "\t" + "%.2f" % data[sid])
            found = True

    if not found:
        print("Nope")
main()
