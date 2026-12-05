""" Saitama"""
pushup = int(input())
situp = int(input())
squat = int(input())
run = int(input())
pushup_day = int(input())
situp_day = int(input())
run_day = int(input())
squat_day = int(input())
day1 = (pushup + pushup_day - 1) // pushup_day
day2 = (situp + situp_day - 1) // situp_day
day3 = (squat + squat_day - 1) // squat_day
day4 = (run + run_day - 1) // run_day
total = day1
if day2 > total:
    total = day2
if day3 > total:
    total = day3
if day4 > total:
    total = day4
print(total)
