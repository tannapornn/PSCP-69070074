"""เหมือนกันหมด"""
def main():
    """เหมือนกันหมด"""
    num1 = input()
    num2 = input()
    num3 = input()
    if num1 == num2 == num3:
        print("all the same")
    elif num1 != num2 and num1 != num3 and num2 != num3:
        print("all different")
    else:
        print("neither")
main()
