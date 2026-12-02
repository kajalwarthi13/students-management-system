# l=[('sid','101'),('sname','shital'),('smark','50'),('saddr','Nagpur')]

# for i in l:
#     for j in i:
#         print(j)

# d=dict(l)
# print(d)



# How to access tupple
l=((101, 'kajal', 50, 'nagpur'), (102, 'Harshal', 80, 'pune'), (103, 'Yash', 90, 'Nashik'))

for student in l:
    print("Student ID   :",student[0])
    print("Student Name   :",student[1])
    print("Student Mark   :",student[2])
    print("Student Addr   :",student[3])
    print()
    print()
