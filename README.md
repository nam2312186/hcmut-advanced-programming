# 📚 ADVANCED PROGRAMMING COURSE PROJECTS (CO2039)

## 🎓 Course Information
- **Course**: Advanced Programming
- **Course Code**: CO2039
- **University**: Ho Chi Minh City University of Technology - VNU-HCM
- **Faculty**: Faculty of Computer Science and Engineering
- **Semester**: HK242 (2024-2025)

---

## 📋 Overview

This repository contains 3 major projects with different topics and programming languages:

| Project | Topic | Language | Main Techniques |
|---------|-------|----------|-----------------|
| **Project 1** | Battle Simulation | Java | OOP, Inheritance, Polymorphism |
| **Project 2** | Stock Monitoring System | Java (Maven) | Design Patterns (Observer, Adapter, Singleton) |
| **Project 3** | Symbol Table Simulation | Python | Functional Programming |

---

## 🎮 Project 1: Let the Battle Commence

### Description
Build a battle simulation system between characters (Fighters) and monsters (Monsters) with different combat rules based on character type and ground conditions.

### Implemented Classes

#### 1. **Knight.java**
```java
// CombatScore based on WP and ground
- Ground is a perfect square → CombatScore = baseHP × 2
- WP = 1 → CombatScore = baseHP
- Otherwise → CombatScore = baseHP / 10
```

#### 2. **Warrior.java**
```java
// Similar to Knight but with prime numbers
- Ground is a prime number → CombatScore = baseHP × 2
- WP = 1 → CombatScore = baseHP
- Otherwise → CombatScore = baseHP / 10
```

#### 3. **Paladin.java**
```java
// Holy warrior
- baseHP is Fibonacci number Fn (n > 2) → CombatScore = 1000 + n
- Otherwise → CombatScore = baseHP × 3
```

#### 4. **DeathEater.java**
```java
// Monster with MP as complex number C = (real, imaginary)
- CombatScore = |real| + |imaginary| = magnitude
```

### Utilities
- **Complex.java**: Class representing complex numbers with `getMagnitude()` method
- **Utility.java**: Helper functions:
  - `isPrime(int num)`: Check if number is prime
  - `isSquare(int num)`: Check if number is perfect square
  - `isFibonacci(int n)`: Check if number is Fibonacci and return index

### Directory Structure
```
BTL1/Initial Code/
├── class/              # Bytecode files (provided)
│   ├── Battle.class
│   ├── Combatable.class
│   ├── Fighter.class
│   ├── Human.class
│   ├── Main.class
│   └── Monster.class
├── source/             # Implementation files
│   ├── Knight.java
│   ├── Warrior.java
│   ├── Paladin.java
│   └── DeathEater.java
└── util/               # Utility classes
    ├── Complex.java
    ├── TeamMaker.java
    └── Utility.java
```

### How to Run
```bash
cd "BTL1/Initial Code"
javac -cp class source/*.java util/*.java
java -cp "class;source;util" Main
```

---

## 📈 Project 2: Real-time Stock Monitoring System

### Description
A real-time stock price monitoring system for HOSE and HNX exchanges, displaying information in various view formats. Utilizes Design Patterns: **Observer**, **Adapter**, and **Singleton**.

### System Architecture

#### Design Patterns
1. **Observer Pattern**
   - `StockFeeder` (Subject): Manages and notifies stock prices
   - `StockViewer` (Observer Interface): Receives price updates

2. **Adapter Pattern**
   - `HoseAdapter`: Converts data from `HosePriceFetchLib`
   - `HnxAdapter`: Converts data from `HnxPriceFetchLib`

3. **Singleton Pattern**
   - `StockFeeder`: Ensures only one instance exists
   - `Logger`: Centralized logging management

### Implemented Views

#### 1. **StockRealtimePriceView**
- Displays real-time prices when changes occur
- Compares with previous price
- Logs when changes are detected

#### 2. **StockTickerView**
- Updates every 10 seconds
- Displays: highest, lowest, opening, closing, volume, average price, timestamp
- Calculates metrics from accumulated data

#### 3. **StockAlertView**
- Alerts when price exceeds threshold
- Alert when: `price >= highThreshold` or `price <= lowThreshold`
- Avoids duplicate alerts for the same price

### Business Rules
- `PriceFetchManager` fetches data every **1 minute**
- `StockTickerView` logs every **10 seconds**
- Error when register/unregister: "Error when [register/unregister] with \<stockCode\>"

### Directory Structure (Maven Standard)
```
BTL2/Initial Code/
├── pom.xml
├── src/
│   ├── main/
│   │   ├── java/com/myproject/
│   │   │   ├── Stock.java
│   │   │   ├── StockPrice.java
│   │   │   ├── StockFeeder.java
│   │   │   ├── StockViewer.java
│   │   │   ├── StockRealtimePriceView.java
│   │   │   ├── StockTickerView.java
│   │   │   ├── StockAlertView.java
│   │   │   ├── PriceFetcher.java
│   │   │   ├── PriceFetchManager.java
│   │   │   ├── HoseAdapter.java
│   │   │   ├── HnxAdapter.java
│   │   │   ├── HosePriceFetchLib.java
│   │   │   ├── HnxPriceFetchLib.java
│   │   │   ├── Logger.java
│   │   │   └── Main.java
│   │   └── resources/
│   │       └── stocks.json
│   └── test/
└── target/
```

### How to Run
```bash
cd "BTL2/Initial Code"
mvn clean compile
mvn exec:java -Dexec.mainClass="com.myproject.Main"

# Or run tests
mvn test
```

---

## 🔄 Project 3: Symbol Table Simulation

### Description
Build a Symbol Table (object registry) similar to those in compilers, using **Functional Programming** with Python. Manages scope, data types and detects semantic errors.

### Supported Commands

| Command | Syntax | Description |
|---------|--------|-------------|
| **INSERT** | `INSERT <name> <type>` | Add identifier to current scope (type: `number`/`string`) |
| **ASSIGN** | `ASSIGN <name> <value>` | Assign value to identifier |
| **LOOKUP** | `LOOKUP <name>` | Find identifier and return level of containing scope |
| **BEGIN** | `BEGIN` | Open a new scope (increase level) |
| **END** | `END` | Close current scope |
| **PRINT** | `PRINT` | Print all identifiers in declaration order (`name//level`) |
| **RPRINT** | `RPRINT` | Print in reverse from child scope → parent scope |

### Semantic Errors

| Error | Description |
|-------|-------------|
| `Undeclared` | Identifier not declared |
| `Redeclared` | Redeclaration of identifier in same scope |
| `TypeMismatch` | Assignment of wrong type |
| `UnclosedBlock` | Missing END for BEGIN (with level) |
| `UnknownBlock` | END without corresponding BEGIN |
| `InvalidInstruction` | Invalid command |

### Functional Programming Rules

✅ **Allowed:**
- Functions `def`
- List comprehension
- High-order functions (map, filter, reduce)
- Recursion
- Local variables (assigned only once)

❌ **NOT allowed:**
- Loops `for`, `while`
- Class definition
- Global variables
- Variable reassignment
- Imports other than: `StaticError`, `Symbol`, `functools`

### Examples

#### Example 1: Shadowing (redeclaration in different scope)
```python
INSERT x number    # success
BEGIN              # Level 1
INSERT x string    # success (shadowing allowed)
LOOKUP x           # 1 (found at level 1)
END
LOOKUP x           # 0 (found at level 0)
```

#### Example 2: PRINT vs RPRINT
```python
INSERT a number    # success
INSERT b string    # success
BEGIN              # Level 1
INSERT c number    # success
PRINT              # a//0 b//0 c//1
RPRINT             # c//1 b//0 a//0
END
```

#### Example 3: TypeMismatch Error
```python
INSERT x number    # success
ASSIGN x 'abc'     # TypeMismatch: ASSIGN x 'abc'
```

### Directory Structure
```
BTL3/Initial_test/
├── main.py                    # Entry point
├── SymbolTable.py            # Implementation (to submit)
├── Symbol.py                 # Symbol class (provided)
├── StaticError.py            # Error classes (provided)
├── TestSuite.py              # Test cases (to submit, ≥50 tests)
├── TestUtils.py              # Test utilities (provided)
└── testcase/
    ├── input/                # Input files
    ├── expected/             # Expected output
    └── solution/             # Solution output
```

### How to Run
```bash
cd "BTL3/Initial_test"
python TestSuite.py

# Or run individual test
python main.py testcase/input/100.txt
```

### Statistics
- **Test cases written**: 101+ tests (test_0 to test_100+)
- **Lines of code**: 207 lines in SymbolTable.py
- **Functional approach**: 100% compliant (no loops, no classes)

---

## 📝 Submission Guidelines

### Project 1 & Project 2
1. Rename folder `Initial Code` → `YourName_StudentID`
   - Example: `NguyenVanA_1952968`
2. Compress to ZIP file
3. Submit via LMS

### Project 3
- Submit only **2 files**:
  - `SymbolTable.py`
  - `TestSuite.py` (≥50 test cases)

---

## ⚠️ Important Notes

### Project 2: Final Score Calculation Formula
```
Final Assignment Score = Assignment Score × (Correct Answers in Final / Total Related Questions in Final)
```

**Example:**
- Pass 95/100 test cases
- Answer 5/10 related questions correctly in final exam
- **Final score** = 95 × (5/10) = **47.5 points**

### Academic Integrity
- Complete assignments independently
- Protect your code
- Violations → Handled according to university regulations

---

## 🛠️ Technologies Used

| Project | Language | Framework/Tools | Patterns/Paradigm |
|---------|----------|-----------------|-------------------|
| Project 1 | Java 8+ | - | OOP, Inheritance, Polymorphism |
| Project 2 | Java 8+ | Maven 3.x | Observer, Adapter, Singleton |
| Project 3 | Python 3.x | functools | Functional Programming |

---

## 📊 Completion Progress

- [x] Project 1: Let the Battle Commence ✅
  - [x] Knight, Warrior, Paladin, DeathEater
  - [x] Utility functions
  - [x] Complex number handling
- [x] Project 2: Stock Monitoring System ✅
  - [x] Observer Pattern
  - [x] Adapter Pattern
  - [x] Singleton Pattern
  - [x] All View implementations
- [x] Project 3: Symbol Table ✅
  - [x] All commands (INSERT, ASSIGN, LOOKUP, BEGIN, END, PRINT, RPRINT)
  - [x] Error handling
  - [x] 101+ test cases
  - [x] Functional programming compliance

---

## 🔗 References

### Project 1
- Java Documentation: https://docs.oracle.com/javase/8/docs/
- Object-Oriented Programming principles

### Project 2
- Design Patterns: Gang of Four
- Maven Standard Directory Layout: https://maven.apache.org/guides/introduction/introduction-to-the-standard-directory-layout.html

### Project 3
- Functional Programming in Python
- Compiler Design - Symbol Tables

---

## 📧 Contact

- **Course**: Advanced Programming (CO2039)
- **Faculty**: Faculty of Computer Science and Engineering
- **University**: Ho Chi Minh City University of Technology - VNU-HCM

---

## 📜 License

These assignments belong to the Advanced Programming course - Ho Chi Minh City University of Technology.  
For educational purposes only.

---

**Made with ❤️ by students of HCMUT**

*Last updated: January 2026*
