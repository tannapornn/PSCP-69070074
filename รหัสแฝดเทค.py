"""รหัสแฝดเทค"""
def main():
    """รหัสแฝดเทค"""
    length = int(input())
    first_id = input().strip()
    second_id = input().strip()
    invalid_count = 0
    for index in range(length):
        digit_sum = int(first_id[index]) + int(second_id[index])

        if digit_sum != 9:
            invalid_count += 1

    if not invalid_count:
        print("YES")
    else:
        print(f"NO {invalid_count}")
main()
