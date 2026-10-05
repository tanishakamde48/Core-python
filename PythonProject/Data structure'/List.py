students = ["tanisha","priyanka","shashvat","sidhhi"]
print(students)

# accessing list items
print(students[0])

print(students[3])

# negative indexing
print(students[-2])
print(students[-1])

# slicing
marks = [10,20,30,40,50]
print(marks[0:4])
print(marks[0:3])

# append()
movies = ["pushpa","bahubali","jawan","KJF","mirzapur"]
movies.append("pathan")
print(movies)

# insert()
# 2 is a index number
students = ["tanisha","shashvat","sidhhi"]
students.insert(2,"priyanka")
print(students)

# remove()
marks = [10,20,30,40,50]
marks.remove(20)
print(marks)

# sort()
marks = [80,60,50,90,20,55]
marks.sort()
print(marks)

# Nested list'
data = [
    ["name" ,"tanisha"],
    ["last name", "kamde"],
    ["city", "nagpur"]
]
print(data)