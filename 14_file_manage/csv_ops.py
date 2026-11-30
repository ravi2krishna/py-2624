# Work With CSV Files / Data 

# Read Data From CSV File 
with open("14_file_manage/students.csv","r") as file_data:
    print("Reading File")
    print(file_data.read())
    
print("=" * 50)

# Customer Requirement: Fetch Me All Students From Hyderabad 
with open("14_file_manage/students.csv","r") as file_data:
    print("Reading File")
    print(file_data.read().find("Hyderabad"))
    
print("=" * 50)

# From Real World Context, Assume We Have 100k Student Records In CSV File
# Customer Requirement: Fetch Me All Students From Hyderabad 

# Use csv Module 
import csv 

with open("14_file_manage/students.csv","r") as file_data:
    print("Students From Hyderabad")
    csv_reader = csv.reader(file_data)
    for row in csv_reader:
        print(row)
        # print(row[3])
        if row[3] == "Hyderabad":
            print(row)

print("=" * 50)

# From Real World Context, Assume We Have 100k Student Records In CSV File
# Customer Requirement: Fetch Me All Students From Hyderabad, Who are working for TCS 

with open("14_file_manage/students.csv","r") as file_data:
    print("Students From Hyderabad & Working In TCS")
    csv_reader = csv.reader(file_data)
    for row in csv_reader:
        # print(row[3])
        if row[3] == "Hyderabad" and row[1].endswith("@tcs.com"):
            print(row)

print("=" * 50)

# Data Set Was Changed From Student --> Sample
# From Real World Context, Assume We Have 100k Student Records In CSV File
# Customer Requirement: Fetch Me All Students From Hyderabad 

# Use csv Module 
import csv 

with open("14_file_manage/sample.csv","r") as file_data:
    print("Students From Hyderabad")
    csv_reader = csv.reader(file_data)
    for row in csv_reader:
        # print(row[3])
        if row[2] == "Hyderabad":
            print(row)

print("=" * 50)

# Data Set Was Changed From Student --> Sample
# Using DictReader For Changing Data Sets 
# From Real World Context, Assume We Have 100k Student Records In CSV File
# Customer Requirement: Fetch Me All Students From Hyderabad 

# Use csv Module 
import csv 

with open("14_file_manage/students.csv","r") as file_data:
    print("Reading Data Using DictReader")
    csv_reader = csv.DictReader(file_data)
    for row in csv_reader:
        print(row) # Data Is In Dictionary Format 
        # {'name': 'Suresh', 'email': 'suresh51@yahoo.com', 'mobile': '9257225405', 'address': 'Kolkata'}
        
        # Earlier Data Was In List Format, when we used reader() 
        # ['Mahesh', 'mahesh381@outlook.com', '9969450859', 'Hyderabad']

print("=" * 50)

# From Real World Context, Assume We Have 100k Student Records In CSV File
# Customer Requirement: Fetch Me All Students From Hyderabad 

with open("14_file_manage/students.csv","r") as file_data:
    print("Students From Hyderabad")
    csv_reader = csv.DictReader(file_data)
    for row in csv_reader:
        # print(row[3]) # KeyError: 3
        if row['address'] == "Hyderabad":
            print(row)

print("=" * 50)

with open("14_file_manage/sample.csv","r") as file_data:
    print("Students From Hyderabad")
    csv_reader = csv.DictReader(file_data)
    for row in csv_reader:
        # print(row[3]) # KeyError: 3
        if row['address'] == "Hyderabad":
            print(row)

print("=" * 50)

# Create and Write Data To CSV File
with open("14_file_manage/emp.csv","w") as file_data:
    print("Create Employees File & Add Employees")
    csv_writer = csv.writer(file_data)
    csv_writer.writerow(['name', 'email', 'mobile', 'address'])
    csv_writer.writerow(['Kishore', 'kishore349@tcs.com', '9900803042', 'Hyderabad'])
    csv_writer.writerows([
        ['Ravi', 'ravi186@tcs.com', '9876055200', 'Bangalore'],
        ['Vijay', 'vijay947@gmail.com', '9596374936', 'Coimbatore'],
        ['Kiran', 'kiran645@infosys.com', '9511816384', 'Kolkata'],
        ['Ramu', 'ramu661@tcs.com', '9833214959', 'Bangalore'],
        ['Santosh', 'santosh701@infosys.com', '9952222522', 'Delhi'],
        ['Deepak', 'deepak641@tcs.com', '9369382025', 'Chennai']
    ])

print("=" * 50)

# Create and Write Data To CSV File
fieldnames = ['name', 'email', 'mobile', 'address']
with open("14_file_manage/person.csv","w") as file_data:
    print("Create Persons File & Add Persons")
    csv_writer = csv.DictWriter(file_data,fieldnames=fieldnames)
    csv_writer.writeheader()
    csv_writer.writerow({'name': 'Mahesh', 'mobile': '9969450859', 'address': 'Hyderabad', 'email': 'mahesh381@tcs.com'})
    csv_writer.writerows([
        {'name': 'Vijay', 'email': 'vijay234@yahoo.com', 'mobile': '9540482452', 'address': 'Hyderabad'},
        {'name': 'Vijay', 'email': 'vijay586@gmail.com', 'mobile': '9626631025', 'address': 'Hyderabad'},
        {'name': 'Suresh', 'email': 'suresh602@gmail.com', 'mobile': '9578381099', 'address': 'Hyderabad'},
        {'name': 'Lokesh', 'email': 'lokesh489@gmail.com', 'mobile': '9879744557', 'address': 'Hyderabad'},
        {'name': 'Santosh', 'email': 'santosh579@outlook.com', 'mobile': '9718726887', 'address': 'Hyderabad'},
        {'name': 'Naveen', 'email': 'naveen409@tcs.com', 'mobile': '9806720153', 'address': 'Hyderabad'}
    ])