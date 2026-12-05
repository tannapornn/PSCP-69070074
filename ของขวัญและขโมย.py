"""ของขวัญและขโมย"""
def main():
    """ของขวัญและขโมย"""
    N, K, T = map(int, input().split())
    person = 1
    count = 0
    while True:
        count += 1
        if person == T:
            break
        person = (person + K - 1) % N + 1
        if person == 1:
            break
    print(count)
main()
