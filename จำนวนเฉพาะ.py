"""จำนวนเฉพาะ"""
def main():
    """จำนวนเฉพาะ"""
    start, stop = map(int, input().split())
    primes = []
    for num in range(start, stop + 1):
        if num < 2:
            continue
        is_prime = True
        for divisor in range(2, num):
            if not num % divisor:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    if primes:
        print(*primes)
    print(f"Total primes: {len(primes)}")
main()
