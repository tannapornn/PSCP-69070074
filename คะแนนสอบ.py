"""คะแนนสอบ"""
def main():
    """คะแนนสอบ"""
    rabbit = int(input())
    list = []
    for _ in range(1, rabbit + 1):
        score = int(input())
        list.append(score)
    print(max(list))
    m = max(list)
    print(list.count(m))
main()
