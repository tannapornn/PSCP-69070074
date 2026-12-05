"""Triangle"""
def main():
    """Triangle"""
    num_a = int(input())
    num_b = int(input())
    num_c = int(input())
    if 1 <= num_a and num_b and num_c <= 10000:
        ab = num_a + num_b
        ac = num_a + num_c
        bc = num_b + num_c
        if ab <= num_c or ac <= num_b or bc <= num_a:
            print("NOT A TRIANGLE")
        elif num_a == num_b == num_c:
            print("EQUILATERAL")
        elif (num_a**2) == (num_b**2)+(num_c**2):
            print("RIGHT TRIANGLE")
        elif (num_b**2) == (num_a**2)+(num_c**2):
            print("RIGHT TRIANGLE")
        elif (num_c**2) == (num_a**2)+(num_b**2):
            print("RIGHT TRIANGLE")
        elif num_a == num_b != num_c or num_b == num_c != num_a:
            print("ISOSCELES")
        elif num_a == num_c != num_b:
            print("ISOSCELES")
        elif num_a != num_b != num_c:
            print("SCALENE")
main()
