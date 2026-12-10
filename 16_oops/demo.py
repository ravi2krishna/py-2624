# OOP - OBject Oriented Programming 

# Class - Blue Print 
class Student:
    
    # Student Has Something - Characteristics / Properties (Variables)
    student_name = "John"
    student_email = "john@gmail.com"
    
    # Student Does Something - Behaviors / Actions (Methods)
    def student_studies():
        print("Student Is Studying Python")
        
# To Use This Class, Object Is Required
student_object = Student()

# print("Student Name: ",student_name) # NameError: name 'student_name' is not defined
# print("Student Email: ",student_email) # NameError: name 'student_email' is not defined

print("Student Name: ",student_object.student_name) 
print("Student Email: ",student_object.student_email) 
    
# student_studies() # NameError: name 'student_studies' is not defined

# student_object.student_studies() # TypeError: Student.student_studies() takes 0 positional arguments but 1 was given

print("=" * 50) 

# Class - Blue Print 
class Student:
    
    # Student Has Something - Characteristics / Properties (Variables)
    student_name = "John"
    student_email = "john@gmail.com"
    
    # Student Does Something - Behaviors / Actions (Methods)
    def student_studies(self):
        print("Student Is Studying Python")
        
# To Use This Class, Object Is Required
student_object = Student()

print("Student Name: ",student_object.student_name) 
print("Student Email: ",student_object.student_email) 
    
student_object.student_studies() 

print("=" * 50) 

# Class - Blue Print 
class Student:
    
    # Student Has Something - Characteristics / Properties (Variables)
    student_name = "John"
    student_email = "john@gmail.com"
    
    # Student Does Something - Behaviors / Actions (Methods)
    # self is nothing but object reference 
    def student_studies(self):
        print("Student Is Studying Python")
        print("Student Name: ",student_object.student_name) # Not Recommended
        print("Student Email: ",self.student_email) # Recommended
        
# To Use This Class, Object Is Required
student_object = Student()
    
student_object.student_studies() 

print("=" * 50) 

# Class - Blue Print 
class Student:
    
    # Student Has Something - Characteristics / Properties (Variables)
    student_name = "John"
    student_email = "john@gmail.com"
    
    # Student Does Something - Behaviors / Actions (Methods)
    # self is nothing but object reference 
    def student_studies(self):
        print("Student Is Studying Python")
        print("Student Name: ",self.student_name) # Recommended
        print("Student Email: ",self.student_email) # Recommended
        
# To Use This Class, Object Is Required
student_john = Student()
student_john.student_studies() 
print("=" * 50) 
student_mike = Student()
student_mike.student_studies() 
print("=" * 50) 
student_doe = Student()
student_doe.student_studies() 
print("=" * 50) 


# Class - Blue Print 
class Student:
    
    # Student Has Something - Characteristics / Properties (Variables)
    # student_name = "John"
    # student_email = "john@gmail.com"
    
    # Constructor
    def __init__(self,student_name,student_email):
        print("Constructor Called")
        self.student_name = student_name
        self.student_email = student_email
    
    # Student Does Something - Behaviors / Actions (Methods)
    # self is nothing but object reference 
    def student_studies(self):
        print("Student Is Studying Python")
        print("Student Name: ",self.student_name) # Recommended
        print("Student Email: ",self.student_email) # Recommended
        
# To Use This Class, Object Is Required
# TypeError: Student.__init__() missing 2 required positional arguments: 'student_name' and 'student_email'
# student_john = Student()
student_john = Student("John","john@gmail.com")
student_john.student_studies() 
print("=" * 50) 
student_mike = Student("Mike","mike@gmail.com")
student_mike.student_studies() 
print("=" * 50) 
student_doe = Student("Doe","doe@gmail.com")
student_doe.student_studies() 
print("=" * 50) 


# Working With Instance Members
# Class - Blue Print 
class Student:
    
    # Constructor
    def __init__(self,student_name,student_email):
        print("Constructor Called")
        # Below Are Instance Variables i.e self.student_name and self.student_email
        self.student_name = student_name
        self.student_email = student_email
    
    # Student Does Something - Behaviors / Actions (Methods)
    # self is nothing but object reference 
    # Below Is Instance Method
    def student_studies(self):
        print("Student Is Studying Python")
        print("Student Name: ",self.student_name) # Recommended
        print("Student Email: ",self.student_email) # Recommended
        
# To Use This Class, Object Is Required
# TypeError: Student.__init__() missing 2 required positional arguments: 'student_name' and 'student_email'
# student_john = Student()
student_john = Student("John","john@gmail.com")
student_john.student_studies() 
print("=" * 50) 
student_mike = Student("Mike","mike@gmail.com")
student_mike.student_studies() 
print("=" * 50) 
student_doe = Student("Doe","doe@gmail.com")
student_doe.student_studies() 
print("=" * 50) 



# Working With Class Members
# Class - Blue Print 
class Student:
    
    # Class Variable - Shared By All Objects
    institute_name = "Digital Institute"
    
    # Constructor
    def __init__(self,student_name,student_email):
        print("Constructor Called")
        # Below Are Instance Variables i.e self.student_name and self.student_email
        self.student_name = student_name
        self.student_email = student_email
    
    # Student Does Something - Behaviors / Actions (Methods)
    # self is nothing but object reference 
    # Below Is Instance Method
    def student_studies(self):
        print("Institute Is: ",Student.institute_name) # Recommended Using Class Name
        # print("Institute Is: ",self.institute_name) # Not Recommended Using Object
        print("Student Is Studying Python")
        print("Student Name: ",self.student_name) # Recommended
        print("Student Email: ",self.student_email) # Recommended
        
    # Class Method
    @classmethod
    def change_institute_name(cls,new_name):
        cls.institute_name = new_name
    
        
# To Use This Class, Object Is Required
# TypeError: Student.__init__() missing 2 required positional arguments: 'student_name' and 'student_email'
# student_john = Student()
student_john = Student("John","john@gmail.com")
student_john.student_studies() 
print("=" * 50) 
student_mike = Student("Mike","mike@gmail.com")
student_mike.student_studies() 
print("=" * 50) 
student_doe = Student("Doe","doe@gmail.com")
student_doe.student_studies() 
print("=" * 50) 

# Call Class Method
Student.change_institute_name("New Digital Institute")

student_john = Student("John","john@gmail.com")
student_john.student_studies() 
print("=" * 50) 
student_mike = Student("Mike","mike@gmail.com")
student_mike.student_studies() 
print("=" * 50) 
student_doe = Student("Doe","doe@gmail.com")
student_doe.student_studies() 
print("=" * 50) 


# Working With Static Members
# Class - Blue Print 
class Student:
    
    # Class Variable - Shared By All Objects
    institute_name = "Digital Institute"
    
    # Constructor
    def __init__(self,student_name,student_email):
        print("Constructor Called")
        # Below Are Instance Variables i.e self.student_name and self.student_email
        self.student_name = student_name
        self.student_email = student_email
    
    # Student Does Something - Behaviors / Actions (Methods)
    # self is nothing but object reference 
    # Below Is Instance Method
    def student_studies(self):
        print("Institute Is: ",Student.institute_name) # Recommended Using Class Name
        # print("Institute Is: ",self.institute_name) # Not Recommended Using Object
        print("Student Is Studying Python")
        print("Student Name: ",self.student_name) # Recommended
        print("Student Email: ",self.student_email) # Recommended
        
    # Class Method
    @classmethod
    def change_institute_name(cls,new_name):
        cls.institute_name = new_name
    
    # Static Methods
    @staticmethod
    def something_not_related_to_student():
        print("This Methods Does Something Which Is Not Associated With Classes & Objects")
        
    # Static Methods To Give Some Utility Like Calculator 
    @staticmethod
    def calculator(num1,num2,operator):
        if operator == "+":
            return num1 + num2 
        

        
# To Use This Class, Object Is Required
# TypeError: Student.__init__() missing 2 required positional arguments: 'student_name' and 'student_email'
# student_john = Student()
student_john = Student("John","john@gmail.com")
student_john.student_studies() 
print("=" * 50) 
student_mike = Student("Mike","mike@gmail.com")
student_mike.student_studies() 
print("=" * 50) 
student_doe = Student("Doe","doe@gmail.com")
student_doe.student_studies() 
print("=" * 50) 

# Call Class Method
Student.change_institute_name("New Digital Institute")

student_john = Student("John","john@gmail.com")
student_john.student_studies() 
print("=" * 50) 
student_mike = Student("Mike","mike@gmail.com")
student_mike.student_studies() 
print("=" * 50) 
student_doe = Student("Doe","doe@gmail.com")
student_doe.student_studies() 
print("=" * 50) 

# Call Static Method 
Student.something_not_related_to_student()

print("=" * 50) 