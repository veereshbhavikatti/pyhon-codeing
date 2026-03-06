student={
    'name':"veeresh",
    'lname':'bhavikatti',
    'age':25,
    'cource':'python'
}

print(student)   #printing the values

print(student["name"]) #printing the values

print(student.get("age")) #printing the values by using the get

student["city"]="gadag"  # adding the new values
print(student)

student["age"]= 22 #updateing the values
print(student)

del student["cource"]
print(student)


#printing the all key, and values

for key, values in student.items():
    print(key,values)