"""Elon Musk (X-shape)"""
def main():
    """Elon Musk (X-shape)"""
    size, character = input().split()
    size = int(size)
    middle = size // 2
    for row in range(size):
        line = []
        for column in range(size):
            if column in (row, size - 1 - row):
                if character == "#":
                    line.append("#")
                else:
                    letter = chr(ord(character) + abs(row - middle))
                    line.append(letter)
            else:
                line.append("-")
        print("".join(line))
main()
