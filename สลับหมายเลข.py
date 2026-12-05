"""สลับหมายเลข"""
def main():
    """สลับหมายเลข"""
    num = int(input())
    mark = input()
    rev = int(str(num)[::-1])
    total = 0
    if mark == "+":
        total = num + rev
    elif mark == "*":
        total = num * rev
    print(f"{num} {mark} {rev} = {total}")
main()
