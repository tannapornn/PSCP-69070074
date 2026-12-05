"""RectangleArea"""
ax, ay, aw, ah = map(int, input().split())
bx, by, bw, bh = map(int, input().split())
a_right = ax + aw
a_top = ay + ah
b_right = bx + bw
b_top = by + bh
overlap_width = min(a_right, b_right) - max(ax, bx)
overlap_height = min(a_top, b_top) - max(ay, by)
if overlap_width > 0 and overlap_height > 0:
    print(overlap_width * overlap_height)
else:
    print("no overlapping")
