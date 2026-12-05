"""โรงแรมกลางกรุง ไม่มีชั้น 13"""
def main():
    """โรงแรมกลางกรุง ไม่มีชั้น 13"""
    code = input().strip().zfill(5)
    result = ""
    first_digit = ["9", "10", "11", "12", "14", "13"]
    second_digit = False
    for index in range(5):
        if int(code[index]) > 5:
            result += first_digit[index]
            break
        if index == 4:
            result += first_digit[-1]
    if code == code[::-1]:
        if int(code[0]) + int(code[4]) > 5:
            result += "1"
            second_digit = True
        elif int(code[1]) * int(code[3]) > 5:
            result += "2"
            second_digit = True
    else:
        if int(code[4]) and int(code[0]) // int(code[4]) > 5:
            result += "1"
            second_digit = True
        elif int(code[1]) - int(code[4]) > 5:
            result += "2"
            second_digit = True
    if not second_digit:
        result += "0"
    if sum(map(int, code)) > 25:
        result += "1"
    elif (
        int(code[0]) * int(code[1]) * int(code[2])
        * int(code[3]) * int(code[4])
    ) > 55:
        result += "2"
    else:
        result += "0"
    print(result)
main()
