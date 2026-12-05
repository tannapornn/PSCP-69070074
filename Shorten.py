"""Shorten"""
def main():
    nums = []
    while True:
        n = int(input())
        if n == -1:
            break
        nums.append(n)

    parts = []
    i = 0
    while i < len(nums):
        j = i
        # ขยาย j ไปเรื่อยๆ ตราบใดที่เลขถัดไปต่อเนื่องกัน
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        if j == i:
            parts.append(f"{nums[i]}")
        else:
            parts.append(f"{nums[i]}-{nums[j]}")
        i = j + 1

    print(", ".join(parts))


main()