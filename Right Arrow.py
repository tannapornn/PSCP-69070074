"""Right Arrow"""
def main():
    """Right Arrow"""
    num_k = int(input())
    num_n = int(input())
    middle = num_n // 2
    for i in range(num_n):
        spaces = middle - abs(middle - i)
        print(" " * spaces + "*" * num_k)
main()
