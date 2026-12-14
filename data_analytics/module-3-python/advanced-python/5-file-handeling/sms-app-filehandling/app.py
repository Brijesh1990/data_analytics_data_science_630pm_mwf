import json
import os 
# create a file 
FILE="students.json"
# load data
def load_data():
    if os.path.exists(FILE):
        with open(FILE,"r") as f:
            return json.load(f)
    return[]
# save_data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)
        
# create a function for add students
def add_students():
    students=load_data()
    sid=input("Enter your students ID :")
    if any(s["id"]==sid for s in students):
        print("This Id is already Exist")
        return 
    name=input("Enter students Name :")
    age=input("Enter students Age :")
    gender=input("Enter students Gender :")
    course=input("Enter students Course :")
    grade=input("Enter students Grade :")
    # add students in students.json file 
    students.append(
        {
    
       "id":sid,
       "name":name,
       "age":age,
       "gender":gender,
       "course":course,
       "grade":grade
        
    }
        )
    # save_date 
    save_data(students)
    print("Your students data added successfully !!!!")
     

# create a function for view students
def display_students():
    students=load_data()
    for s in students:
        print(s) 
        
# create a function for search students
def search_students():
    students=load_data()
    sid=input("Enter your students ID for Search :")
    for s in students:
        if s["id"]==sid:
            print(s)
            return
    print("Student id does not match or exist for search")  
            
# create a function for delete students
def delete_students():
    pass 

# create a function for update students
def update_students():
    pass 


# case based app 
while True:
    print("=======================================")
    print("======students management systems======")
    print("=======================================")
    
    print("Press 1 : Add Students")
    print("Press 2 : View Students")
    print("Press 3 : Search Students")
    print("Press 4 : delete Students")
    print("Press 5 : update Students")
    print("Press 6 : Exit")
    
    choice=input("Enter your choice :")
    if choice=="1":
        add_students()
    elif choice=="2":
        display_students()
    elif choice=="3":
        search_students()
    elif choice=="4":
        delete_students()
    elif choice=="5":
        update_students()
    elif choice=="6":
        print("Thanks for used Our App!!!")
        break
    else:
        print("You select Invalid choice Try again")
        
        
        
        
        