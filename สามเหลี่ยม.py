"""สามเหลี่ยม"""
def main():
    """สามเหลี่ยม"""
    height = int(input())
    for row in range(height):
        line = ""
        for column in range(row + 1):
            if not column or column == row or row == height - 1:
                line += "0"
            else:
                line += "1"
        print(line)
main()
