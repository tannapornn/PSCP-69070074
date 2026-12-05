"""Classify"""
def main():
    """Classify"""
    count = {}

    while True:
        sid = input().strip()
        if sid == "END":
            break
        year = int(sid[0:2])
        faculty = int(sid[2:4])
        if year not in count:
            count[year] = {}
        if faculty not in count[year]:
            count[year][faculty] = 0
        count[year][faculty] += 1

    for year in sorted(count.keys()):
        first = True
        for faculty in sorted(count[year].keys()):
            if first:
                print(f"{year} {faculty} {count[year][faculty]}")
                first = False
            else:
                print(f"-- {faculty} {count[year][faculty]}")
main()
