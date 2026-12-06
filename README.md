# Personal Data Collector

## 1. Project Overview
Personal Data Collector is a Python console application that collects personal information, validates the entered details, and displays the records in an organized format.

## 2. Objective
The objective is to practise Python input/output, variables, data types, conditional statements, loops, functions, string handling, and basic input validation.

## 3. Features
- Add personal information: name, age, phone number, and email address.
- Validate name, age, Indian mobile number, and email address.
- Display all collected records.
- Search records by name.
- Delete a record using its phone number.
- Simple menu-driven console interface.

## 4. Technologies Used
- Programming language: Python 3
- Built-in functions: `input()`, `print()`
- Modules: `re` (regular expressions; included with Python)

## 5. Project Structure
```text
Personal-Data-Collector/
├── main.py
├── README.md
└── output.png
```

## 6. How to Run
1. Install Python 3.
2. Open a terminal or command prompt in this folder.
3. Run:
   ```bash
   python main.py
   ```

## 7. Menu Options
1. Add Personal Information
2. Display All Records
3. Search Record by Name
4. Delete Record by Phone Number
5. Exit

## 8. Validation Rules
- Name must contain at least two letters.
- Age must be a number from 1 to 120.
- Phone number must be a valid 10-digit Indian mobile number starting with 6, 7, 8, or 9.
- Email must follow a basic email format.

## 9. Note
Records are stored in memory while the program is running. They are cleared when the program is closed. This project is intended for learning and demonstration; do not enter sensitive real-world information.
