# Working With JSON Data / Files 

import json 

student = {
    "id":"101",
    "name": "Ravi",
    "email": "ravi2krishna@gmail.com",
    "courses": ["python","ai","cloud"],
    "gpa":9.5
}

print(type(student))

# Write Data To JSON File
with open("14_file_manage/student.json","w") as file_data:
    print("Creating JSON File - Write Data")
    json.dump(student,file_data)
    
# Write Data To JSON File With Indentation
with open("14_file_manage/student.json","w") as file_data:
    print("Creating JSON File - Write Data")
    json.dump(student,file_data,indent=2)
    
print("=" * 50)

# Read Data From JSON File
with open("14_file_manage/student.json","r") as file_data:
    print("Reading From JSON File")
    data = json.load(file_data)
    print(data)
    print(type(data))

print("=" * 50)

# Requirement: Get Student Name & Number Of Courses he joined from student.json file
with open("14_file_manage/student.json","r") as file_data:
    print("Reading From JSON File")
    data = json.load(file_data)
    print(data)

print("Student Name: ",data['name'])
print("Student Joined Courses: ",data['courses'])
print("Number Of Courses Opted By Student: ",len(data['courses']))

print("=" * 50)

# File Based - dump() & load()

# Object Based - dumps() & loads() 

student = {
    "id":"101",
    "name": "Ravi",
    "email": "ravi2krishna@gmail.com",
    "courses": ["python","ai","cloud"],
    "gpa":9.5
}

print(type(student))

# dumps(): Converts Native Python Dictionary To JSON String (Used in API's)
data = json.dumps(student)
print(type(data))
print(data)

print("=" * 50)

# loads(): Converts JSON String To Native Python Dictionary
str_data = '{"id": "101", "name": "Ravi", "email": "ravi2krishna@gmail.com", "courses": ["python", "ai", "cloud"], "gpa": 9.5}'
print(type(str_data))

python_dict = json.loads(str_data)
print(type(python_dict))

print("=" * 50)

# Assume i'm a full stack developer 
# Requirement: We have an API, when requested we are getting JSON Data 
# https://dummyjson.com/
# https://dummyjson.com/users

# Get API Data Based On status_code 
import requests
url = "https://dummyjson.com/users"
response = requests.get(url)
# r = requests.get('https://dummyjson.com/countries')
status_code = response.status_code

if status_code == 200:
    print("=" * 50)
    print("Processing API Data")
    print("=" * 50)
    
    print(response.text) # Fetch Data From API
    data_fetched = response.text
    # Requirements: Find Number Of Users in the platform 
    api_data_dict = json.loads(data_fetched)
    print(type(api_data_dict))
    all_users = api_data_dict['users']
    # print(type(all_users))
    print("=" * 50)
    print("Number Of Users In Platform: ",len(all_users))
    print("=" * 50)
    
    # Requirements: Find All The Users Full Names i.e First + Last Names
    for user in all_users:
        # print(user)
        print("Full Name Of User: ",user['firstName'] + user['lastName'])
        print("=" * 50)
        
    # Requirements: Find All The Users Who Are Young i.e Aged Below 30
    # Show ID - Username - Age - email
    print("=" * 50)
    print("Young Users In Platform")
    print("=" * 50)
    for user in all_users:
        # print(user)
        if user['age'] < 30:
            print(user['username'],user['age'],user['email'])
            print("=" * 50)

else:
    print("=" * 50)
    print("Processing API Failed")
    print("=" * 50)  

print("=" * 50)