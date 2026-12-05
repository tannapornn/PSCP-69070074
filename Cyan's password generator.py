"""Cyan's password generator"""
def main():
    """Cyan's password generator"""
    firstname = input()
    lastname = input()
    age = input()
    if len(firstname) >= 5 and len(lastname) >= 5:
        password = firstname[:2] + lastname[-1] + age[-1]
    else:
        password = firstname[0] + age + lastname[-1]
    print(password)
main()
