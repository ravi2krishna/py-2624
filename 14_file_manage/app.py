# Student Management System -> Using Functional Style -> Using Persistent Storage 
# Save Students Data To Disk On File (JSON)

# Build Menu Based System -> In Future, Replace With UI Elements Like Buttons 

# System Setup -> READ ONLY (Tuple)
# system_info = ("Digital Tech","Student Management System","v1")
SYSTEM_INFO = ("Digital Tech","Student Management System","v1")

# Admin Info -> READ ONLY (Tuple)
ADMIN_INFO = ("9999999999","admin@digital.com")

# When this Application is Started, Display System Info 
print("=" * 50)
print(f"            Welcome To {SYSTEM_INFO[0]}")
print(f"        Software {SYSTEM_INFO[1]}-{SYSTEM_INFO[-1]}")
print("=" * 50)

# Core Functionalities (CRUD)
# Add Student -> ID, Name, Scores, Skills 
# Represent Student Data 
# ID - String 
# Name - String 
# Scores - Lists 
# Skills - Sets 

# students = {
#     "101": {
#         "name":"Ravi",
#         "scores":[90,90,80],
#         "skills":{"python","sql","reactjs"}
#     },
#     "102": {
#             "name":"John",
#             "scores":[80,70],
#             "skills":{"java","reactjs"}
#     }
# }

# Construct Data Structure To Store Above Students Data i.e Dictionary
# students = {}

import json,os 

# File To Store Students Data 
FILE_NAME = "14_file_manage/students.json"

# Load Students Data 
def load_students():
    if os.path.exists(FILE_NAME): 
        with open(FILE_NAME,"r") as file_data:
            return json.load(file_data)
    else: 
        return {}

# Save Students Data 
def save_students():
    # TypeError: Object of type set is not JSON serializable
    # This error occurs because Python's built-in json module cannot 
    # directly convert a set into JSON.
    # Since the JSON standard lacks a set data type, 
    # you must convert the set into a list (which maps to a JSON array) 
    # before serializing it.
    
    json_data_fix = {
        # {'101': {'name': 'Ravi', 'scores': [90, 90, 80], 'skills': {'python', 'sql', 'react'}}}
        sid: {
            "name": data['name'],
            "scores": data['scores'],
            "skills": list(data['skills'])
        }
        for sid, data in students.items()
    }
    
    with open(FILE_NAME,"w") as file_data:
        json.dump(json_data_fix,file_data,indent=2)

# Student Details
students = load_students()

# Add Student Function 
def add_student():
# Create Student 
        print("=" * 30)
        print("     Adding Student")
        print("=" * 30)
        
        student_id = input("Enter Student ID: ")
        
        if student_id in students:
            print("=" * 70)
            print(f"OOPS!!!! Student ID {student_id} Already Exists In System")
            print("=" * 70)
        else:
            name = input("Enter Student Name: ").title()
            scores = []
            while True:
                score_input = input("Enter Score or type done: ")
                if score_input == "done":
                    break
                if score_input.isdigit():
                    score_input = int(score_input)
                    if 0 <= score_input <= 100:
                        scores.append(score_input)
                    else:
                        print(f"Invalid Score {score_input} Given, Should Be (0-100) Only")
                else:
                    print(f"Invalid Score {score_input} Given, Should Be Digits Only")
                    
            skills = set()
            while True:
                skill_input = input("Enter Skill or type done: ")
                if skill_input == "done":
                    break
                else:
                    skills.add(skill_input)
                    
            print(students) # Before Adding Students 
            
            students[student_id] = {
                "name": name,
                "scores": scores,
                "skills": skills
            }
            
            save_students() # Create Student In JSON File
            print(students) # After Adding Students 
                   
# Update Student Function 
def update_student():
# Update Student 
        print("=" * 30)
        print("     Updating Student")
        print("=" * 30)
        
        student_id = input("Enter Student ID To Update: ")
        
        if student_id in students:
            new_name = input("Enter New Name: ").title()
            students[student_id]['name'] = new_name
            print("=" * 30)
            print(f"Student ID {student_id} Updated")
            print("=" * 30)
            
        else:
            print("=" * 70)
            print(f"OOPS!!!! Student ID {student_id} Doesn't Exist In System")
            print("=" * 70)
        
        save_students() # Updating Student In JSON File    
        print(students) # After Updating Students this is for confirmation


# Delete Student Function 
def delete_student():
# Delete Student 
        print("=" * 30)
        print("     Deleting Student")
        print("=" * 30)
        
        student_id = input("Enter Student ID To Delete: ")
        
        if student_id in students:
            
            students.pop(student_id)
            
            print("=" * 30)
            print(f"Student ID {student_id} Deleted")
            print("=" * 30)
            
        else:
            print("=" * 70)
            print(f"OOPS!!!! Student ID {student_id} Doesn't Exist In System")
            print("=" * 70)
        
        save_students() # Deleting Student In JSON File    
        print(students) # After Delete Students this is for confirmation

# Read Student Function 
def read_student():
# Read Student 
        print("=" * 30)
        print("     Reading Student")
        print("=" * 30)
        
        student_id = input("Enter Student ID To Read: ")
                
        if student_id in students:
             
            # {'101': {'name': 'Ravi', 'scores': [90, 90, 80], 'skills': {'python', 'sql', 'react'}}}
            data = students[student_id] # assume student_id is 101
            # data = {'name': 'Ravi', 'scores': [90, 90, 80], 'skills': {'python', 'sql', 'react'}}
            name = data['name']
            
            # All Scores
            scores = data['scores'] 
            
            # Average Score - total_score / count_scores
            average_score = sum(scores) / len(scores) # sum function 
            
            # Highest Score 
            high_score = max(scores) # max function
                    
            # Lowest Score 
            low_score = min(scores) # min function
            
            # All Skills 
            skills = data['skills'] 
            
            # Skills Count
            skill_count = len(skills) # length function
            
            # Displaying Student Information
            print("=" * 30)
            print("     Student Information")
            print("=" * 30)
            
            print(f"Student ID: {student_id}")
            print(f"Student Name: {name}")
            print(f"Student Scores: {scores}")
            print(f"Student Average Score: {average_score}")
            print(f"Student Highest Score: {high_score}")
            print(f"Student Lowest Score: {low_score}")
            print(f"Student Skills: {skills}")
            print(f"Student Skills Count: {skill_count}")

        else:
            print("=" * 70)
            print(f"OOPS!!!! Student ID {student_id} Doesn't Exist In System")
            print("=" * 70)

# Search Student Function 
def search_student():
# Search Student 
        print("=" * 30)
        print("     Searching Student")
        print("=" * 30)
        
        skill_to_search = input("Enter Skill To Search: ") # python / ai / devops 
        # premium_products = list(filter((lambda product:product['price'] > 25000),products))
        # # {'101': {'name': 'Ravi', 'scores': [90, 90, 80], 'skills': {'python', 'sql', 'react'}}}
        filtered_students = list(filter((lambda student_id: skill_to_search in students[student_id]['skills']),students))
        # print(f"Students With Skill {skill_to_search} - {filtered_students}")
        
        if filtered_students:
            print("=" * 30)
            print(f"Students With Skill {skill_to_search}")
            print("=" * 30)
            
            for student_id in filtered_students:
                print(f"Student ID: {student_id} - Student Name {students[student_id]['name']}")
        else:
            print("=" * 30)
            print(f"Students With Skill {skill_to_search} Not Found")
            print("=" * 30)

# Exit Application Function 
def exit_app():
# Exit Application 
        print("=" * 30)
        print("     Exiting Application")
        print("=" * 30)
        
        # When this Application is Closed, Display Admin Info 
        print("=" * 30)
        print(f"     Admin Contact Number {ADMIN_INFO[0]}")
        print(f"     Admin Email IS {ADMIN_INFO[-1]}")
        print("=" * 30) 


# Build Menu Based System For CRUD Operations 

while True:
    print("1 - Create Student") # Assume These Are Buttons 
    print("2 - Update Student")
    print("3 - Delete Student")
    print("4 - Read Student")
    print("5 - Search Students")
    print("6 - Exit Application")

    choice = input("Enter Your Choice (1-5): ")
    
    if choice == "1":
        add_student()
    
    elif choice == "2":
        update_student()
    
    elif choice == "3":
        delete_student()
        
    elif choice == "4":
        read_student()
        
    elif choice == "5":
        search_student()
            
    elif choice == "6":
        exit_app()
        break
            
    else:
        print("=" * 60)
        print(f"     Invalid Choice Selected {choice} - Use Only (1-5)")
        print("=" * 60) 
        
