# Python Learning Log

## Progress

- [x] Tools: Editor vs IDE
- [x] Variables
- [x] Numbers
- [x] Type Conversion
- [x] Conditions statements
- [x] Logical Operators

---

## 1. Tools: Editor vs IDE

> [!NOTE]
> An **IDE** (Integrated Development Environment) puts many coding tools in one place.
> An **Editor** is lighter and mostly just edits text.

| Tool | What it does |
|---|---|
| Linting | Analyzes code for potential errors |
| Debugging | Finding and fix errors |
| AutoCompletion | Helps write code faster |
| Code Formatting | Makes code clean and readable |
| Unit Testing | Checks small pieces of code automatically |
| Code snippets | Reusable blocks of code |

### Experiment 1: Ruff (linter + formatter)
Wrote messy code on purpose. Ruff warned about unused imports (linting),
"Format document" fixed spacing (formatting) and "Fix all auto-fixable
problems" removed the unused imports.

__________________________________________________________________________________________________

### How Python runs code:

![How Python runs my code: Python to CPython to bytecode to the virtual machine to machine code](images/howpythonrunscode.png)

```mermaid
flowchart LR
    A[Python code<br/>.py] --> B[CPython<br/>compiler]
    B --> C[Bytecode<br/>.pyc]
    C --> D[Python Virtual<br/>Machine]
    D --> E[Runs on <br/>my computer]
```

| Implementation | Notes |
|---|---|
| CPython | The reference one, written in C. The one I installed |

> [!NOTE]
> **Python** is a language. CPython, Jython, IronPython and PyPy are different
> programs that can run it.

_________________________________________________________________________________________________________________

### Data in PYTHON

| Variables | Value | Type |
| --- | --- | --- |
| name | "Kelvin Arcanjo" | string |
| age | 21 | int |
| height | 1.78 | float |
| question | Yes | boolean |

_________________________________________________________________________________________________________________

### Escape sequences
A backslash `\` inside a string gives a special meaning to the next character:
`\n` new line, `\t` tab, `\"` a quote, `\\` a real backslash.

_________________________________________________________________________________________________________________

### Strings Methods
| Methods | What do? |
| --- | --- |
| upper() | Convert in uppercase |
| lower() | Convert in lowercase |
| title() | Convert only the initials letter in uppercase |
| find() |  Looking for the correspondent index |
| replace() |  Exchange one piece for another |

## Type Conversions

**Int**
**str**
**bool**
**float**

>[!NOTE]
> We can't convert **string** to **integer** directly...
> Instead we have to convert to **float** before
> **int(float(x))**

## Conditions statements

**if**
**elif**
**else**

## Conditions statements

**and**
**or**
**not**

## Loops

>For Loop ... execute a block of code a fixed number of times. > Can iterate over a range, string, sequence, etc.

## Flow control in loops (`break` vs `continue`)

| Password | Action |
| :--- | :--- |
| **`break`** | **STOP** the loop immediately |
| **`continue`** | **SKIP** but it continues in the following items |


