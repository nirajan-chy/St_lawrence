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
del student["age"]
print(student)

print(student.keys()) # dict_keys(['name', 'course', 'email'])
print(student.values()) # dict_values(['Ram', 'Python', 'bunny@gmail.com'])
print(student.items()) #dict_items([('name', 'Ram'), ('course', 'Python'), ('email', 'bunny@gmail.com')])