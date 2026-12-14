import json
file=open("students.json","r")
if file.mode=="r":
    data=json.load(file)
    print(data)
    print("Name of students",data["name"]) 
    print("Age of employee",data["age"]) 