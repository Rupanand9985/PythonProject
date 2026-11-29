# 🐍 Python for QA Automation – Learning Journal

My hands-on journey learning Python for **QA automation testing**, from my first `print()` to building test frameworks.

Every file in this repo is a small lab that I typed, ran, broke on purpose and fixed. Each lab is written with a **tester's mindset**: expected vs actual output, boundary values, negative tests and bug reports.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![IDE](https://img.shields.io/badge/IDE-PyCharm-green?logo=pycharm&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20progress-yellow)

---

## 🎯 Goal

Become a confident **QA Automation Engineer with Python**, able to:

- read, debug and write test code without copying
- build UI and API test frameworks with **pytest**, **Selenium / Playwright** and **requests**
- grow towards an **AI QA Architect** role

📺 Learning source: [The Testing Academy](https://www.youtube.com/@TheTestingAcademy) (YouTube), plus guided practice labs.

---

## 📂 Project structure

```
PythonProject/
├── README.md
├── .gitignore
└── src/
    ├── ex_01_python_basics/                  # print(), first programs
    ├── ex_02_keywords_identifiers_variables/ # keywords, identifiers, variables
    ├── ex_03_data_types/                     # int, float, str, bool, None, type conversion
    ├── ex_04_operators/                      # arithmetic, comparison, logical operators, assert
    ├── ex_05_practice_set_1/                 # real-life QA practice challenges (4 levels)
    ├── ex_06_input_output/                   # input() and negative testing
    ├── ex_07_conditions/                     # if / elif / else
    ├── ex_08_loops/                          # for, while, break, data-driven tests
    └── ex_09_strings/                        # one lab per string topic + challenges
```

### Naming conventions

| Item | Pattern | Example |
|---|---|---|
| Chapter folder | `ex_<number>_<topic>` | `ex_09_strings` |
| Lab file | `lab<number>_<topic>.py` | `lab014_string_slicing.py` |
| Challenge file | `ch<number>_<what_it_does>.py` | `ch04_password_strength.py` |

Each lab file starts with a header note:

```python
"""
Lab 014 - String Slicing
Topic: Cutting a piece out of a string
Key points:
  - text[start:stop], stop is not included
  - [::-1] reverses a string
"""
```

---

## 📊 Progress

| # | Chapter | Topics | Status |
|---|---|---|---|
| 01 | Python basics | `print()`, `sep`, `end`, escape characters, f-strings, comments | ✅ Done |
| 02 | Keywords, identifiers, variables | naming rules, assignment, swapping | ✅ Done |
| 03 | Data types | `int`, `float`, `str`, `bool`, `None`, `type()`, type conversion | ✅ Done |
| 04 | Operators | arithmetic, comparison, logical, `assert` | ✅ Done |
| 05 | Practice set 1 | 13 real-life QA challenges + bug hunt | ✅ Done |
| 06 | Input and output | `input()`, conversion, negative testing | ✅ Done |
| 07 | Conditions | `if` / `elif` / `else`, branch coverage | ✅ Done |
| 08 | Loops | `for`, `range()`, `while`, `break`, data-driven tests | ✅ Done |
| 09 | Strings | length, indexing, slicing, case, strip, replace, split | 🟡 In progress |
| 10 | Lists | | ⬜ Not started |
| 11 | Tuples and sets | | ⬜ Not started |
| 12 | Dictionaries | | ⬜ Not started |
| 13 | Functions | | ⬜ Not started |
| 14 | Exceptions | | ⬜ Not started |
| 15 | Modules and packages | | ⬜ Not started |
| 16 | File handling (JSON, CSV, YAML) | | ⬜ Not started |
| 17 | OOP | | ⬜ Not started |
| 18 | Logging | | ⬜ Not started |
| 19 | Regular expressions | | ⬜ Not started |

### 🧪 Coming next: testing tools

- [ ] pytest: asserts, fixtures, marks, parametrize, HTML reports
- [ ] UI automation: Selenium / Playwright, locators, waits, screenshots
- [ ] Page Object Model framework
- [ ] API testing with `requests`
- [ ] Portfolio framework with GitHub Actions CI

---

## 💼 QA skills practised in these labs

- ✅ **Expected vs actual** comparison on every output
- 🎯 **Boundary value analysis** (e.g. ages 17, 18, 60, 61)
- 🔨 **Negative testing** (letters in number fields, empty input, extra spaces)
- 🌳 **Branch coverage** for `if` / `elif` / `else`
- 📋 **Data-driven testing** with loops
- 🐞 **Bug hunts and bug reports** (title, expected, actual, cause, fix)

---

## 💡 Interview programs

| Program | Status |
|---|---|
| Leap year checker | ✅ |
| Reverse a string | 🟡 |
| Palindrome check | 🟡 |
| Count vowels | ⬜ |
| Count words in a sentence | ⬜ |
| Largest and smallest in a list | ⬜ |
| Swap two numbers without a third variable | ⬜ |
| Character frequency | ⬜ |
| Anagram check | ⬜ |
| Second largest number | ⬜ |
| Find duplicates in a list | ⬜ |
| Remove duplicates from a list | ⬜ |
| Factorial | ⬜ |
| Fibonacci series | ⬜ |
| Prime number check | ⬜ |

---

## ▶️ How to run

1. Clone the repo:
   ```bash
   git clone https://github.com/Rupanand9985/PythonProject.git
   cd PythonProject
   ```
2. (Optional) create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```
3. Run any lab:
   ```bash
   python src/ex_08_loops/lab011_loops.py
   ```
   Or open the project in **PyCharm** and press ▶ Run.

> Some labs use `input()`, so type your answer in the terminal when the program pauses.

---

## 🔁 Git workflow

One lab = one commit, with a clear message:

```bash
git add .
git commit -m "Add lab014: string slicing"
git push
```

---

## 👤 Author

**P Rupanand**, QA Automation Engineer
GitHub: [@Rupanand9985](https://github.com/Rupanand9985)

⭐ If this journal helps you learn Python for testing, feel free to star the repo!