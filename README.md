# 📚 BÀI TẬP LỚN - LẬP TRÌNH NÂNG CAO (CO2039)

## 🎓 Thông tin môn học
- **Môn học**: Lập trình nâng cao (Advanced Programming)
- **Mã môn**: CO2039
- **Trường**: Đại học Bách Khoa - ĐHQG TP.HCM
- **Khoa**: Khoa học và Kỹ thuật Máy tính
- **Học kỳ**: HK242 (2024-2025)

---

## 📋 Tổng quan

Repository này chứa 3 bài tập lớn với các chủ đề và ngôn ngữ khác nhau:

| BTL | Chủ đề | Ngôn ngữ | Kỹ thuật chính |
|-----|--------|----------|----------------|
| **BTL 1** | Battle Simulation | Java | OOP, Inheritance, Polymorphism |
| **BTL 2** | Stock Monitoring System | Java (Maven) | Design Patterns (Observer, Adapter, Singleton) |
| **BTL 3** | Symbol Table Simulation | Python | Functional Programming |

---

## 🎮 BTL 1: Let the Battle Commence

### Mô tả
Xây dựng hệ thống mô phỏng trận chiến giữa các nhân vật (Fighter) và quái vật (Monster) với các quy tắc chiến đấu khác nhau dựa trên loại nhân vật và điều kiện mặt đất (ground).

### Các class đã implement

#### 1. **Knight.java**
```java
// CombatScore dựa trên WP và ground
- Ground là số chính phương → CombatScore = baseHP × 2
- WP = 1 → CombatScore = baseHP
- Trường hợp còn lại → CombatScore = baseHP / 10
```

#### 2. **Warrior.java**
```java
// Tương tự Knight nhưng với số nguyên tố
- Ground là số nguyên tố → CombatScore = baseHP × 2
- WP = 1 → CombatScore = baseHP
- Trường hợp còn lại → CombatScore = baseHP / 10
```

#### 3. **Paladin.java**
```java
// Chiến binh thiên đường
- baseHP là số Fibonacci Fn (n > 2) → CombatScore = 1000 + n
- Trường hợp còn lại → CombatScore = baseHP × 3
```

#### 4. **DeathEater.java**
```java
// Quái vật với MP là số phức C = (real, imaginary)
- CombatScore = |real| + |imaginary| = magnitude
```

### Utilities
- **Complex.java**: Class biểu diễn số phức với method `getMagnitude()`
- **Utility.java**: Các hàm helper:
  - `isPrime(int num)`: Kiểm tra số nguyên tố
  - `isSquare(int num)`: Kiểm tra số chính phương
  - `isFibonacci(int n)`: Kiểm tra số Fibonacci và trả về index

### Cấu trúc thư mục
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

### Cách chạy
```bash
cd "BTL1/Initial Code"
javac -cp class source/*.java util/*.java
java -cp "class;source;util" Main
```

---

## 📈 BTL 2: Real-time Stock Monitoring System

### Mô tả
Hệ thống theo dõi giá cổ phiếu real-time từ sàn HOSE và HNX, hiển thị thông tin theo nhiều dạng view khác nhau. Sử dụng các Design Pattern: **Observer**, **Adapter**, và **Singleton**.

### Kiến trúc hệ thống

#### Design Patterns
1. **Observer Pattern**
   - `StockFeeder` (Subject): Quản lý và thông báo giá cổ phiếu
   - `StockViewer` (Observer Interface): Nhận cập nhật giá

2. **Adapter Pattern**
   - `HoseAdapter`: Chuyển đổi dữ liệu từ `HosePriceFetchLib`
   - `HnxAdapter`: Chuyển đổi dữ liệu từ `HnxPriceFetchLib`

3. **Singleton Pattern**
   - `StockFeeder`: Đảm bảo chỉ có 1 instance duy nhất
   - `Logger`: Quản lý logging tập trung

### Các View đã implement

#### 1. **StockRealtimePriceView**
- Hiển thị giá real-time ngay khi có thay đổi
- So sánh với giá trước đó
- Log khi phát hiện sự thay đổi

#### 2. **StockTickerView**
- Cập nhật mỗi 10 giây
- Hiển thị: highest, lowest, opening, closing, volume, average price, timestamp
- Tính toán các chỉ số từ dữ liệu tích lũy

#### 3. **StockAlertView**
- Cảnh báo khi giá vượt ngưỡng (threshold)
- Alert khi: `price >= highThreshold` hoặc `price <= lowThreshold`
- Tránh alert trùng lặp cho cùng một giá

### Quy tắc nghiệp vụ
- `PriceFetchManager` fetch data mỗi **1 phút**
- `StockTickerView` log mỗi **10 giây**
- Lỗi khi register/unregister: "Error when [register/unregister] with \<stockCode\>"

### Cấu trúc thư mục (Maven Standard)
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

### Cách chạy
```bash
cd "BTL2/Initial Code"
mvn clean compile
mvn exec:java -Dexec.mainClass="com.myproject.Main"

# Hoặc chạy test
mvn test
```

---

## 🔄 BTL 3: Mô phỏng Symbol Table

### Mô tả
Xây dựng Symbol Table (bảng ghi đối tượng) như trong compiler, sử dụng **Functional Programming** với Python. Quản lý scope, kiểu dữ liệu và phát hiện lỗi ngữ nghĩa.

### Các lệnh được hỗ trợ

| Lệnh | Cú pháp | Mô tả |
|------|---------|-------|
| **INSERT** | `INSERT <name> <type>` | Thêm identifier vào scope hiện tại (type: `number`/`string`) |
| **ASSIGN** | `ASSIGN <name> <value>` | Gán giá trị cho identifier |
| **LOOKUP** | `LOOKUP <name>` | Tìm identifier và trả về level của scope chứa nó |
| **BEGIN** | `BEGIN` | Mở một scope mới (tăng level) |
| **END** | `END` | Đóng scope hiện tại |
| **PRINT** | `PRINT` | In tất cả identifier theo thứ tự khai báo (`name//level`) |
| **RPRINT** | `RPRINT` | In ngược từ scope con → scope cha |

### Các lỗi ngữ nghĩa

| Lỗi | Mô tả |
|-----|-------|
| `Undeclared` | Identifier chưa được khai báo |
| `Redeclared` | Khai báo lại identifier trong cùng scope |
| `TypeMismatch` | Gán giá trị sai kiểu |
| `UnclosedBlock` | Thiếu END cho BEGIN (kèm level) |
| `UnknownBlock` | END không có BEGIN tương ứng |
| `InvalidInstruction` | Lệnh không hợp lệ |

### Quy tắc Functional Programming

✅ **Được phép:**
- Hàm `def`
- List comprehension
- High-order functions (map, filter, reduce)
- Recursion
- Biến cục bộ (chỉ gán 1 lần)

❌ **KHÔNG được phép:**
- Vòng lặp `for`, `while`
- Class definition
- Biến toàn cục
- Gán lại biến (reassignment)
- Import ngoài: `StaticError`, `Symbol`, `functools`

### Ví dụ

#### Ví dụ 1: Shadowing (khai báo lại trong scope khác)
```python
INSERT x number    # success
BEGIN              # Level 1
INSERT x string    # success (shadowing allowed)
LOOKUP x           # 1 (tìm thấy ở level 1)
END
LOOKUP x           # 0 (tìm thấy ở level 0)
```

#### Ví dụ 2: PRINT vs RPRINT
```python
INSERT a number    # success
INSERT b string    # success
BEGIN              # Level 1
INSERT c number    # success
PRINT              # a//0 b//0 c//1
RPRINT             # c//1 b//0 a//0
END
```

#### Ví dụ 3: Lỗi TypeMismatch
```python
INSERT x number    # success
ASSIGN x 'abc'     # TypeMismatch: ASSIGN x 'abc'
```

### Cấu trúc thư mục
```
BTL3/Initial_test/
├── main.py                    # Entry point
├── SymbolTable.py            # Implementation (nộp)
├── Symbol.py                 # Symbol class (provided)
├── StaticError.py            # Error classes (provided)
├── TestSuite.py              # Test cases (nộp, ≥50 tests)
├── TestUtils.py              # Test utilities (provided)
└── testcase/
    ├── input/                # Input files
    ├── expected/             # Expected output
    └── solution/             # Solution output
```

### Cách chạy
```bash
cd "BTL3/Initial_test"
python TestSuite.py

# Hoặc chạy từng test
python main.py testcase/input/100.txt
```

### Statistics
- **Test cases đã viết**: 101+ tests (test_0 đến test_100+)
- **Dòng code**: 207 dòng trong SymbolTable.py
- **Functional approach**: 100% tuân thủ (no loops, no classes)

---

## 📝 Hướng dẫn nộp bài

### BTL 1 & BTL 2
1. Đổi tên folder `Initial Code` → `TenBan_MSSV`
   - Ví dụ: `NguyenVanA_1952968`
2. Nén thành file ZIP
3. Nộp qua LMS

### BTL 3
- Chỉ nộp **2 files**:
  - `SymbolTable.py`
  - `TestSuite.py` (≥50 test cases)

---

## ⚠️ Lưu ý quan trọng

### BTL 2: Công thức tính điểm cuối kỳ
```
Final Assignment Score = Assignment Score × (Correct Answers in Final / Total Related Questions in Final)
```

**Ví dụ:**
- Pass 95/100 test cases
- Trả lời đúng 5/10 câu hỏi liên quan trong thi cuối kỳ
- **Điểm cuối cùng** = 95 × (5/10) = **47.5 điểm**

### Chống gian lận
- Tự hoàn thành bài tập
- Bảo vệ code của mình
- Vi phạm → Xử lý theo quy định nhà trường

---

## 🛠️ Công nghệ sử dụng

| BTL | Ngôn ngữ | Framework/Tools | Patterns/Paradigm |
|-----|----------|-----------------|-------------------|
| BTL 1 | Java 8+ | - | OOP, Inheritance, Polymorphism |
| BTL 2 | Java 8+ | Maven 3.x | Observer, Adapter, Singleton |
| BTL 3 | Python 3.x | functools | Functional Programming |

---

## 📊 Tiến độ hoàn thành

- [x] BTL 1: Let the Battle Commence ✅
  - [x] Knight, Warrior, Paladin, DeathEater
  - [x] Utility functions
  - [x] Complex number handling
- [x] BTL 2: Stock Monitoring System ✅
  - [x] Observer Pattern
  - [x] Adapter Pattern
  - [x] Singleton Pattern
  - [x] All View implementations
- [x] BTL 3: Symbol Table ✅
  - [x] All commands (INSERT, ASSIGN, LOOKUP, BEGIN, END, PRINT, RPRINT)
  - [x] Error handling
  - [x] 101+ test cases
  - [x] Functional programming compliance

---

## 🔗 Tham khảo

### BTL 1
- Java Documentation: https://docs.oracle.com/javase/8/docs/
- Object-Oriented Programming principles

### BTL 2
- Design Patterns: Gang of Four
- Maven Standard Directory Layout: https://maven.apache.org/guides/introduction/introduction-to-the-standard-directory-layout.html

### BTL 3
- Functional Programming in Python
- Compiler Design - Symbol Tables

---

## 📧 Liên hệ

- **Môn học**: Lập trình nâng cao (CO2039)
- **Khoa**: Khoa học và Kỹ thuật Máy tính
- **Trường**: Đại học Bách Khoa - ĐHQG TP.HCM

---

## 📜 License

Các bài tập này thuộc về môn Lập trình nâng cao - Đại học Bách Khoa TP.HCM.  
Chỉ sử dụng cho mục đích học tập.

---

**Made with ❤️ by students of HCMUT**

*Last updated: January 2026*
