# Robust Unit Converter

## 1. Introduction

The Robust Unit Converter is a beginner-friendly Python project that converts different units of measurement.

It supports length, weight and temperature conversion.

The program uses predefined conversion formulas, functions, dictionaries and input validation to perform accurate conversions.

## 2. Objectives

- To convert different length units.
- To convert different weight units.
- To convert temperature units.
- To understand functions and dictionaries in Python.
- To validate numeric input and handle errors.
- To develop a simple menu-driven application.

## 3. Features

1. Length conversion.
2. Weight conversion.
3. Temperature conversion.
4. Multiple unit selections.
5. Numeric input validation.
6. Error handling for invalid inputs.
7. Repeated conversions using a menu.
8. Exit option to terminate the program.

## 4. Technologies Used

- Programming Language: Python 3
- Code Editor: Visual Studio Code
- Python Modules: No external modules required.

## 5. Python Concepts Used

- Variables
- Data Types
- Input and Output
- Dictionary
- Functions
- While Loop
- If-Elif-Else Statements
- Exception Handling (try-except)
- Mathematical Operations

## 6. Project Folder Structure

```text
Robust_Unit_Converter/
│
├── unit_converter.py
│
├── README.md
│
└── screenshots/
    └── unit_converter_output.png
```

## 7. How to Run the Project

1. Install Python on your computer.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Execute the following command:

```bash
python unit_converter.py
```

5. Select a conversion category.
6. Enter the source unit, destination unit and value.
7. View the converted result.
8. Select Exit to terminate the program.

## 8. Sample Output

```text
1. Length
2. Weight
3. Temperature
4. Exit

Choose (1-4): 1

Length units:
['mm', 'cm', 'm', 'km',
 'inch', 'foot', 'mile']

Convert from: km
Convert to: m
Enter value: 1

1.0 km = 1000.0 m
```

**Weight Conversion:**

```text
Choose (1-4): 2

Convert from: kg
Convert to: g
Enter value: 2

2.0 kg = 2000.0 g
```

**Temperature Conversion:**

```text
Choose (1-4): 3

Convert from: c
Convert to: f
Enter value: 50

50.0 c = 122.0 f
```

## 9. Testing

The project was tested using different conversion inputs.

| Test | Input | Expected Output |
|---|---|---|
| Length | 1 km to m | 1000 m |
| Weight | 2 kg to g | 2000 g |
| Temperature | 50°C to °F | 122°F |
| Invalid input | abc | Error and re-prompt |

The three sample conversions produced the expected results. Invalid input handling should also be tested before final submission.

## 10. Conclusion

This project demonstrates the development of a Robust Unit Converter using Python.

It successfully performs length, weight and temperature conversions.

Through this project, I learned practical applications of functions, dictionaries, loops, conditional statements and exception handling.

## 11. Author

**Name:** Shubhajit Majumdar

**Department:** Computer Science and Engineering

**College:** D.R. B.C. Roy Engineering College

**Project:** Robust Unit Converter