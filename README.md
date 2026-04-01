# Python User Management System

## 📌 Project Overview

This project is a simple and structured User Management System developed using Python.

It is designed to demonstrate the implementation of core programming concepts such as:
- Object-Oriented Programming (OOP)
- Functional Programming

The system manages different types of users and performs various operations on them.

---

## 🎯 Objective

The main objective of this project is to:

- Understand and implement inheritance using Python classes
- Use `super()` to reuse parent class constructors
- Apply abstraction using Abstract Base Classes (ABC)
- Work with real-time data using lists
- Perform data transformation and filtering using functional programming techniques

---

## 🧩 System Design

The system is built using the following class hierarchy:

- **User** (Base Class)
  - Contains common attributes: ID and Name

- **Student** (Child Class)
  - Adds Department and Fees

- **Faculty** (Child Class)
  - Adds Salary

- **TempFaculty** (Derived Class from Faculty)
  - Adds Contract Duration

All classes implement a common method:
- `get_details()` → used to display user information

---

## ⚙️ Functional Features

The program performs the following operations:

### ✔ Data Management
- Stores multiple students and faculty members

### ✔ Display
- Shows all user details in a clean and readable format

### ✔ Sorting
- Sorts students based on fees
- Sorts faculty based on salary

### ✔ Data Transformation
- Extracts student names using `map()`

### ✔ Filtering
- Filters students with fees greater than 50000
- Filters faculty with salary greater than 30000

### ✔ Aggregation
- Calculates total student fees using `reduce()`
- Calculates total faculty salary using `reduce()`

### ✔ Higher Order Function
- Applies functions dynamically on user data

---

## ▶️ How to Run the Program

1. Open your project folder (example: **python tasks 6**)

2. Make sure the file `tasks.py` is inside the folder

3. Open terminal / command prompt in that folder

4. Run the following command:

5. The output will be displayed in the console

---

## 🖥️ Output Details

After running the program, you will see:

- List of all users (students and faculty)
- Sorted student and faculty data
- Filtered results based on conditions
- Total fees and total salary

---

## 🧠 Concepts Used

### Object-Oriented Programming
- Inheritance
- Abstraction
- Method Overriding
- Constructor chaining using `super()`

### Functional Programming
- `map()`
- `filter()`
- `reduce()`
- Higher Order Functions

---

## 📁 Files Included

- `tasks.py` → Contains the complete implementation
- `README.md` → Project documentation

---

## 🏁 Conclusion

This project demonstrates how Python can be used to build a simple and efficient system by combining OOP principles with functional programming techniques.

It serves as a strong foundation for building more advanced applications in the future.