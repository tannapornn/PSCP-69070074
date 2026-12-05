"""กระต่ายน้อยรัก BUU"""
def main():
    """กระต่ายน้อยรัก BUU"""
    s = input().strip()
    su = s.upper()
    n = len(s)


    max_u = 0
    for i in range(n):
        if su[i] == 'B':
            cnt = 0
            j = i + 1
            while j < n and su[j] == 'U':
                cnt += 1
                j += 1
            max_u = max(max_u, cnt)

    if max_u >= 2:
        print(f"Yes {max_u}")
    else:
        b_idx = su.find('B')
        if b_idx != -1:

            print(s[:b_idx + 1] + 'U' * (n - b_idx - 1))
        else:
            print(('BUU' * (n // 3 + 1))[:n])
main()
