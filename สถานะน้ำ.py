"""สถานะน้ำ"""
def main():
    """สถานะน้ำ"""
    temp = int(input())
    temp_text = str(input().upper())
    if temp_text == "C":
        if 0 < temp < 100:
            print("liquid")
        elif temp <= 0:
            print("solid")
        else:
            print("gas")
    if temp_text == "F":
        if 32 < temp < 212:
            print("liquid")
        elif temp <= 32:
            print("solid")
        else:
            print("gas")
main()
