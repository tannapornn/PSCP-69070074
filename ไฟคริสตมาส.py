"""ไฟคริสตมาส"""
def main():
    """ไฟคริสตมาส"""
    first_color, count = input().split()
    count = int(count)
    colors = ["Red", "Green", "Blue"]
    start_index = colors.index({
        "R": "Red",
        "G": "Green",
        "B": "Blue",
    }[first_color])
    result = []
    for index in range(count):
        color_index = (start_index + index) % 3
        result.append(colors[color_index])
    print(*result)
main()
