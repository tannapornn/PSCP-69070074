"""นวัตกรรมงบประมาณโรงเรียน"""
def main():
    """นวัตกรรมงบประมาณโรงเรียน"""
    school = input()
    first = ord(school[0].upper())
    last = ord(school[-1].upper())
    length = len(school)
    for i in range(1, 11):
        place = i - 1
        if i % 2:
            value = first + place
        else:
            value = last - place
        value = value % length
        if value > 9:
            value = value % 10
        if 3 <= i <= 8:
            if i != 3:
                print(" ", end="")
            print(value, end="")
main()
