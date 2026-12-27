student = {
  "name" : "Ram",
  "age" : 19,
  "course" : "Python"
}

print(student) ## {'name': 'Ram', 'age': 19, 'course': 'Python'}
print(student["name"]) ## Ram
print(student.get("email")) # None

student["email"] = "bunny@gmail.com"
print(student)
print(student.get("email"))