# json stands for javascript object notation 
# json is in documents formate
# json data is used for api calling 
# json data is raw data formate 

import json
students={
    "id":101,
    "name":"brijesh",
    "age":35,
    "salary":115000,
    "departments":"IT",
    "skills":["SQL","PYTHON","MernStack","Fullstack","Data science","Data analytics","Power BI"]
}


with open("students.json","w") as file:
    json.dump(students, file, indent=4)
    print("json students api data generated successfully")