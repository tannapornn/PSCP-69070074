"""List Prime"""
def main():
    """List Prime"""
    n = int(input())

    is_prime = [True] * (n + 1)
    is_prime[0] = False
    if n >= 1:
        is_prime[1] = False

    i = 2
    while i * i <= n:
        if is_prime[i]:

            for j in range(i * i, n + 1, i):
                is_prime[j] = False
        i += 1

    if is_prime[n]:
        print("Yes")
        primes = []
        for k in range(2, n + 1):
            if is_prime[k]:
                primes.append(k)
        print(*primes)
    else:
        print("No")
main()
