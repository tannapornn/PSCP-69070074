"""รหัสเซฟ"""
def main():
    """รหัสเซฟ"""
    alpha = input()
    password = int(input())
    if alpha == "H" and password == 4567:
        print("safe unlocked")
    elif alpha == "H" and password != 4567:
        print("safe locked - change digit")
    elif alpha != "H" and password == 4567:
        print("safe locked - change char")
    else:
        print("safe locked")
main()
