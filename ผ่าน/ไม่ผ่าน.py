"""ผ่าน/ไม่ผ่าน"""
def main():
    """ผ่าน/ไม่ผ่าน"""
    nam1 = int(input())
    nam2 = int(input())
    total = nam1 + nam2
    print(total)
    if total >= 50:
        print("pass")
    else:
        print("fail")
main()
