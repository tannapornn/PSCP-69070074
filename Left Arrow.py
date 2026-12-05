"""Left Arrow"""
def main():
    """Left Arrow"""
    num_k = int(input())
    num_n = int(input())
    middle = num_n // 2
    for i in range(num_n):
        spaces = abs(middle - i)
        print(" " * spaces + "*" * num_k)
main()
