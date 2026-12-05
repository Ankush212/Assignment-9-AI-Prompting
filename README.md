# Assignment 9 – Practical: AI Prompting

## 📌 Project Overview

This project demonstrates the practical use of AI-assisted prompt engineering for Python development. It covers AI-based code generation, debugging, code refactoring, and static code analysis using Pylint.

The project uses Python and Pandas to read CSV files and calculate statistical values such as mean and median.

## 🎯 Objectives

- Generate Python code using an AI assistant (ChatGPT).
- Intentionally introduce errors and debug them using AI.
- Refactor code using modular programming and type hints.
- Improve code readability using docstrings and error handling.
- Perform static code analysis using Pylint.
- Document AI prompts and responses.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | CSV processing and statistical calculations |
| ChatGPT | AI code generation, debugging and refactoring |
| Pylint | Static code analysis |
| PowerShell | Command-line execution |
| Git & GitHub | Version control and project submission |

## 📂 Project Structure

```text
Assignment-9-AI-Prompting/
│
├── data/
│   └── students.csv
│
├── documentation/
│
├── screenshots/
│
├── main.py
├── prompts_and_responses.md
├── pylint_report.txt
└── README.md
```

## 📋 Assignment Tasks

### Q1. AI-Based Code Generation

Used ChatGPT to generate a Python function that:

- Reads a CSV file using Pandas.
- Accepts a CSV file path and column name.
- Calculates the mean of the selected column.
- Calculates the median of the selected column.
- Returns both statistical values.

### Q2. AI-Assisted Debugging

Intentionally introduced a data type error by converting numeric values into strings using `astype(str)`.

**Problem:** Mean and median calculations failed because the column contained string values instead of numeric values.

**Solution:** Used AI assistance to identify the error and resolve it using:

```python
pd.to_numeric(df[column_name], errors="coerce")
```

This converts valid numeric strings into numbers and invalid values into NaN.

### Q3. Code Refactoring

Refactored the original code with:

- Modular functions.
- Python type hints.
- Function docstrings.
- Exception handling.
- Numeric data validation.
- A dedicated `main()` function.

### Q4. Static Code Analysis

Used Pylint to analyze the final Python program.

**Final Pylint Score: 10.00/10**

The code achieved a perfect score, exceeding the required minimum of 8.00/10.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ankush212/Assignment-9-AI-Prompting.git
```

### 2. Navigate to the project directory

```bash
cd Assignment-9-AI-Prompting
```

### 3. Install dependencies

```bash
python -m pip install pandas pylint
```

## ▶️ Run the Project

Execute the following command:

```bash
python main.py
```

### Expected Output

```text
Mean: 85.0
Median: 85.0
```

### Test the Function

```bash
python -c "from main import calculate_statistics; print(calculate_statistics('data/students.csv', 'marks'))"
```

Expected output:

```text
(85.0, 85.0)
```

## 🔍 Pylint Code Analysis

Run the following command:

```bash
python -m pylint main.py
```

To save the report:

```bash
python -m pylint main.py > pylint_report.txt
```

**Final Result:**

```text
Your code has been rated at 10.00/10
```

## 📖 AI Prompt Documentation

The file `prompts_and_responses.md` contains the prompts and AI responses used during:

1. Initial Python code generation.
2. Debugging the intentionally introduced error.
3. Refactoring the Python code.
4. Improving code quality.

## 📸 Screenshots

The `screenshots/` directory contains evidence of the practical implementation, including:

- Initial code generation.
- Debugging process and error resolution.
- Refactored Python code.
- Successful program execution.
- Final Pylint score.

## 🎓 Learning Outcomes

After completing this practical, the following concepts were practised:

- Effective AI prompt engineering.
- AI-assisted Python development.
- Identifying and resolving data type errors.
- Modular programming.
- Python type hints and docstrings.
- Exception handling.
- Static code analysis using Pylint.
- Code quality improvement.

## 👨‍💻 Author

**Ankush Yadav**

GitHub: [Ankush212](https://github.com/Ankush212)

Repository: [Assignment 9 – AI Prompting](https://github.com/Ankush212/Assignment-9-AI-Prompting)

---

**Assignment:** 9 – Practical (AI Prompting)

**Status:** Completed

**Final Pylint Score:** 10.00/10