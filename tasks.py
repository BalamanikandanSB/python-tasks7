# =========================================
# IMPORTS
# =========================================
from abc import ABC, abstractmethod
from functools import reduce


# =========================================
# ABSTRACT CLASS
# =========================================
class AbstractUser(ABC):
    @abstractmethod
    def get_details(self):
        pass


# =========================================
# BASE CLASS
# =========================================
class User(AbstractUser):
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name


# =========================================
# STUDENT CLASS
# =========================================
class Student(User):
    def __init__(self, user_id, name, dept, fees):
        super().__init__(user_id, name)
        self.dept = dept
        self.fees = fees

    def get_details(self):
        return f"Student -> Name: {self.name}, ID: {self.user_id}, Dept: {self.dept}, Fees: {self.fees}"


# =========================================
# FACULTY CLASS
# =========================================
class Faculty(User):
    def __init__(self, user_id, name, salary):
        super().__init__(user_id, name)
        self.salary = salary

    def get_details(self):
        return f"Faculty -> Name: {self.name}, ID: {self.user_id}, Salary: {self.salary}"


# =========================================
# TEMP FACULTY CLASS
# =========================================
class TempFaculty(Faculty):
    def __init__(self, user_id, name, salary, duration):
        super().__init__(user_id, name, salary)
        self.duration = duration

    def get_details(self):
        return f"TempFaculty -> Name: {self.name}, ID: {self.user_id}, Salary: {self.salary}, Duration: {self.duration}"


# =========================================
# HIGHER ORDER FUNCTION
# =========================================
def process_users(users, func):
    return list(map(func, users))


# =========================================
# DATA
# =========================================
students = [
    Student(101, "Arun Kumar", "Computer Science", 60000),
    Student(102, "Priya Sharma", "Electronics", 45000),
    Student(103, "Karthik R", "Mechanical", 70000),
    Student(104, "Sneha Iyer", "Civil", 52000)
]

faculty = [
    Faculty(201, "Meena Lakshmi", 28000),
    Faculty(202, "Rajesh Kumar", 40000),
    TempFaculty(203, "Suresh Babu", 35000, "6 Months")
]


# =========================================
# PRINT ALL USERS
# =========================================
print("\n--- ALL USERS ---")
for user in students + faculty:
    print(user.get_details())


# =========================================
# SORTING
# =========================================
students_sorted = sorted(students, key=lambda s: s.fees)
faculty_sorted = sorted(faculty, key=lambda f: f.salary)

print("\n--- STUDENTS SORTED BY FEES ---")
for s in students_sorted:
    print(s.get_details())

print("\n--- FACULTY SORTED BY SALARY ---")
for f in faculty_sorted:
    print(f.get_details())


# =========================================
# MAP
# =========================================
names = list(map(lambda s: s.name, students))
print("\n--- STUDENT NAMES ---")
print(names)


# =========================================
# FILTER
# =========================================
high_fee = list(filter(lambda s: s.fees > 50000, students))
high_salary = list(filter(lambda f: f.salary > 30000, faculty))

print("\n--- HIGH FEE STUDENTS ---")
for s in high_fee:
    print(s.get_details())

print("\n--- HIGH SALARY FACULTY ---")
for f in high_salary:
    print(f.get_details())


# =========================================
# REDUCE
# =========================================
total_fees = reduce(lambda acc, s: acc + s.fees, students, 0)
total_salary = reduce(lambda acc, f: acc + f.salary, faculty, 0)

print("\n--- TOTAL FEES ---")
print(total_fees)

print("\n--- TOTAL SALARY ---")
print(total_salary)


# =========================================
# HIGHER ORDER FUNCTION
# =========================================
print("\n--- USING HIGHER ORDER FUNCTION ---")
print(process_users(students, lambda s: s.name))