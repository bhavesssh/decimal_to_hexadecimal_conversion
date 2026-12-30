# decimal_to_hexadecimal_conversion
# Decimal to Hexadecimal Conversion

## 📌 Overview
This Python project converts a Decimal number (Base 10) into its equivalent Hexadecimal number (Base 16).

It demonstrates number system conversion using Python programming and mathematical logic.

## 🎯 Objective
- Understand the Decimal and Hexadecimal number systems.
- Learn how to convert Base 10 into Base 16.
- Implement number conversion using Python.
- Improve logical thinking and problem-solving skills.

## ⚙️ Conversion Logic

To convert a Decimal number into Hexadecimal, repeatedly divide the number by 16 and collect the remainders.

For remainders from 10 to 15, use the letters A to F.

The Hexadecimal number is obtained by reading the remainders in reverse order.

**Example:**

```text
Decimal Number:  47

Step 1: 47 ÷ 16 = 2 remainder 15 (F)
Step 2:  2 ÷ 16 = 0 remainder 2

Reading remainders in reverse order:
2F
```

**Output:**

```text
47 (Base 10) = 2F (Base 16)
```

## 🛠️ Technologies Used
- Python 3
- VS Code

## ▶️ How to Run

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd decimal_to_hexadecimal_conversion
```

3. Run the Python file:

```bash
python decimal_to_hexadecimal.py
```

## 📂 Project Structure

```text
decimal_to_hexadecimal_conversion/
│
├── README.md
└── decimal_to_hexadecimal.py
```

## 📚 Concepts Practiced
- Number System Conversion
- Decimal Number System (Base 10)
- Hexadecimal Number System (Base 16)
- Division and Remainder Operations
- Python Functions
- Loops and Conditional Statements
- String Manipulation

## 👨‍💻 Author
Bhavesh Mahalle

**Learning Python | DSA | Problem Solving**
