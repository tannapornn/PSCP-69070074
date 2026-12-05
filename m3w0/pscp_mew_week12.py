import csv

# # เขียนไฟล์
with open('create_file_with.csv', 'w' , newline='') as myscores:     # 'w' mode
# # For Windows user, put newline='' for avoiding create a new line after writerow()
    writer = csv.writer(myscores)
    writer.writerow(['Subject', 'Exam', 'Score'])
    writer.writerow(['Math', 'Midterm', 90.14])
    writer.writerow(['Math', 'Final', 88.89])
    writer.writerow(['Englist', 'Midterm', 77.5])
    writer.writerow(['English', 'Final', 83])
    writer.writerow(['Physics', 'Midterm, Final', 83])  # "," in a string

# # อ่านไฟล์
with open('create_file_with.csv', mode='r', encoding='utf-8') as myscores:
    reader = csv.reader(myscores)
    next(reader)        # read header, comment if you want to display the header
    for record in reader:
        print(record)

print()

# # ====== Output
# # ['Math', 'Midterm', '90.14']
# # ['Math', 'Final', '88.89']
# # ['Englist', 'Midterm', '77.5']
# # ['English', 'Final', '83']
# # ['Physics', 'Midterm, Final', '83']