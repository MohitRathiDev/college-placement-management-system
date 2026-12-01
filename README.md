# Attendance Shortage & Condonation Analyzer

**Project ID:** P20
**Language:** C++ (C++98 and newer - works with Dev-C++ default settings, Code::Blocks, g++, Visual Studio)
**Type:** Console application, standard library only

---

## 1. What this program does

The program reads attendance data from a text file. Each line of the file is **one
subject of one student**. It calculates the percentage for every subject and for the
student overall, finds everyone below **75%**, checks the **structure of flags**
(medical certificate / sports representation), decides whether the shortage can be
**condoned**, prints a report, and writes the same report to `shortage_report.txt`.

Bad lines are reported with their line number and then skipped. The program never
crashes because of bad data.

```
read file -> validate every line -> build Student objects -> calculate %
         -> apply the 75% + condonation rule -> print report -> save report
```

The whole program is **one file: `attendance.cpp` (320 lines)**.

---

## 2. Quick start

### Option A - Windows, double-click (easiest)

1. Open the folder `P20-Attendance-Analyzer`.
2. Double-click **`build.bat`**.
3. It compiles, runs, prints the report, and saves `shortage_report.txt`.

`build.bat` uses `g++` from PATH. If it is not found, it automatically uses the g++
inside **Dev-C++** (`C:\Program Files (x86)\Dev-Cpp\MinGW64\bin\g++.exe`).

### Option B - Dev-C++ (graphical)

1. `File > Open` and choose `attendance.cpp`.
2. `Execute > Compile & Run` (F11).
3. Run it from the project folder, so `data/attendance.txt` is found.

### Option C - Command line

```bash
g++ -std=c++11 -Wall -Wextra -o attendance.exe attendance.cpp
attendance.exe
```

On Linux / macOS the executable is `./attendance` (or run `./build.sh`).

### Your own files (optional)

```bash
attendance.exe mydata.txt myreport.txt
```

Without arguments the program uses `data/attendance.txt` and `shortage_report.txt`.
Always run from the project folder, otherwise the default input file is not found.

---

## 3. Folder structure

```
P20-Attendance-Analyzer/
│
├── attendance.cpp        <- the entire program (structs, classes, main)
├── attendance.exe        <- compiled program (created by build.bat)
│
├── data/
│   └── attendance.txt    <- sample input (50 good lines + 6 bad lines on purpose)
│
├── shortage_report.txt   <- sample shortage report, created by the program
│
├── build.bat             <- one-click build + run on Windows
├── build.sh              <- build script for Linux / macOS / WSL
├── README.md             <- this file
└── DEMO.md               <- one-page sheet for the 5-minute viva
```

---

## 4. Input file format

File: `data/attendance.txt`

```
roll|name|subject|classesHeld|classesAttended|medical(Y/N)|sports(Y/N)
```

| Field | Meaning | Example |
|---|---|---|
| `roll` | Roll number. Same roll = same student. | `R101` |
| `name` | Student name. | `Ananya Sharma` |
| `subject` | Subject name. | `Maths` |
| `classesHeld` | Classes conducted. Must be greater than 0. | `40` |
| `classesAttended` | Classes attended. Must be 0 ... classesHeld. | `38` |
| `medical` | `Y` if a medical certificate was submitted. | `N` |
| `sports` | `Y` if the student represented the college in sports. | `N` |

Example lines:

```
R101|Ananya Sharma|Maths|40|38|N|N
R101|Ananya Sharma|Physics|38|36|N|N
R103|Priya Menon|Maths|40|28|Y|N
```

Notes:

* **One line = one subject of one student.** Five subjects means five lines.
* Blank lines and lines starting with `#` are ignored.
* The name is taken from the first valid line of that roll number.
* Flags accept `Y/y/1` and `N/n/0`.
* If any line of a student says `Y`, the student has that proof (flags are combined
  with OR).
* Roll numbers are compared exactly, so write them the same way every time.

---

## 5. The rule

The rule is in **one place**: the two constants at the top of `attendance.cpp`
(lines 12-13) and the function `evaluate()` (line 43).

| Attendance | Proof submitted? | Status | Meaning |
|---|---|---|---|
| **75% or more** | not needed | `OK` | Attendance is fine. |
| **65% to below 75%** | medical **or** sports | `CONDONED` | Shortage is officially forgiven. |
| **65% to below 75%** | none | `DETAINED` | Goes on the shortage list. |
| **below 65%** | even with proof | `DETAINED` | Proof is not enough. |

* `MIN_ATTENDANCE = 75.0` - minimum percentage.
* `WINDOW = 10.0` - how many points below the minimum can be condoned (75 - 10 = 65).
* A tiny `0.000001` is used in the comparisons, so exactly `75.00%` is `OK` and
  floating-point noise does not create a false shortage.

### Two important details

**1. Overall percentage is weighted, not a simple average.**

```
overall % = total attended in all subjects / total held in all subjects x 100
```

This is fair because subjects have different numbers of classes. 90% in a subject
with 10 classes and 60% in a subject with 100 classes gives
`(9 + 60) / (10 + 100) = 62.7%`, not 75%.

**2. A student's final status is the WORST result.**

The program checks the overall percentage **and** every subject percentage. If the
overall is 77% (`OK`) but Physics is 73.68% (`DETAINED`), the student is `DETAINED`.
That is why `R110` appears in the shortage list with 77.27% overall.

---

## 6. Sample output

This is the real report produced for `data/attendance.txt`. The same text is saved in
`shortage_report.txt` (the sample shortage report deliverable).

```
=========================================================================
        ATTENDANCE SHORTAGE & CONDONATION ANALYZER
=========================================================================
Minimum 75%, condonation up to 10 points with medical certificate or sports

1. ATTENDANCE PER SUBJECT (OVERALL row at the end of each student)
Roll     Name            Subject        Held Attended Percent  Status    
-------------------------------------------------------------------------
R101     Ananya Sharma   Maths            40       38  95.00%  OK        
R101     Ananya Sharma   Physics          38       36  94.74%  OK        
R101     Ananya Sharma   Chemistry        36       34  94.44%  OK        
R101     Ananya Sharma   Programming      30       29  96.67%  OK        
R101     Ananya Sharma   English          32       31  96.88%  OK        
R101     Ananya Sharma   OVERALL                       95.45%  OK        
R102     Rahul Verma     Maths            40       30  75.00%  OK        
R102     Rahul Verma     Physics          38       29  76.32%  OK        
R102     Rahul Verma     Chemistry        36       28  77.78%  OK        
R102     Rahul Verma     Programming      30       23  76.67%  OK        
R102     Rahul Verma     English          32       25  78.12%  OK        
R102     Rahul Verma     OVERALL                       76.70%  OK        
R103     Priya Menon     Maths            40       28  70.00%  CONDONED  
R103     Priya Menon     Physics          38       26  68.42%  CONDONED  
R103     Priya Menon     Chemistry        36       25  69.44%  CONDONED  
R103     Priya Menon     Programming      30       21  70.00%  CONDONED  
R103     Priya Menon     English          32       23  71.88%  CONDONED  
R103     Priya Menon     OVERALL                       69.89%  CONDONED  
R104     Arjun Nair      Maths            40       24  60.00%  DETAINED  
R104     Arjun Nair      Physics          38       22  57.89%  DETAINED  
R104     Arjun Nair      Chemistry        36       23  63.89%  DETAINED  
R104     Arjun Nair      Programming      30       19  63.33%  DETAINED  
R104     Arjun Nair      English          32       20  62.50%  DETAINED  
R104     Arjun Nair      OVERALL                       61.36%  DETAINED  
R105     Sneha Iyer      Maths            40       26  65.00%  CONDONED  
R105     Sneha Iyer      Physics          38       25  65.79%  CONDONED  
R105     Sneha Iyer      Chemistry        36       24  66.67%  CONDONED  
R105     Sneha Iyer      Programming      30       20  66.67%  CONDONED  
R105     Sneha Iyer      English          32       21  65.62%  CONDONED  
R105     Sneha Iyer      OVERALL                       65.91%  CONDONED  
R106     Karan Patel     Maths            40       20  50.00%  DETAINED  
R106     Karan Patel     Physics          38       19  50.00%  DETAINED  
R106     Karan Patel     Chemistry        36       18  50.00%  DETAINED  
R106     Karan Patel     Programming      30       15  50.00%  DETAINED  
R106     Karan Patel     English          32       16  50.00%  DETAINED  
R106     Karan Patel     OVERALL                       50.00%  DETAINED  
R107     Divya Rao       Maths            40       35  87.50%  OK        
R107     Divya Rao       Physics          38       33  86.84%  OK        
R107     Divya Rao       Chemistry        36       31  86.11%  OK        
R107     Divya Rao       Programming      30       26  86.67%  OK        
R107     Divya Rao       English          32       27  84.38%  OK        
R107     Divya Rao       OVERALL                       86.36%  OK        
R108     Mohammed Ali    Maths            40       30  75.00%  OK        
R108     Mohammed Ali    Physics          38       28  73.68%  DETAINED  
R108     Mohammed Ali    Chemistry        36       27  75.00%  OK        
R108     Mohammed Ali    Programming      30       22  73.33%  DETAINED  
R108     Mohammed Ali    English          32       23  71.88%  DETAINED  
R108     Mohammed Ali    OVERALL                       73.86%  DETAINED  
R109     Neha Gupta      Maths            40       40 100.00%  OK        
R109     Neha Gupta      Physics          38       37  97.37%  OK        
R109     Neha Gupta      Chemistry        36       36 100.00%  OK        
R109     Neha Gupta      Programming      30       30 100.00%  OK        
R109     Neha Gupta      English          32       31  96.88%  OK        
R109     Neha Gupta      OVERALL                       98.86%  OK        
R110     Vikram Singh    Maths            40       30  75.00%  OK        
R110     Vikram Singh    Physics          38       28  73.68%  DETAINED  
R110     Vikram Singh    Chemistry        36       28  77.78%  OK        
R110     Vikram Singh    Programming      30       24  80.00%  OK        
R110     Vikram Singh    English          32       26  81.25%  OK        
R110     Vikram Singh    OVERALL                       77.27%  DETAINED  

2. SHORTAGE LIST
Roll     Name              Overall  Short Subjects                                                        Condonation  Status    
---------------------------------------------------------------------------------------------------------------------------------
R103     Priya Menon        69.89%  Maths 70%, Physics 68%, Chemistry 69%, Programming 70%, English 72%   medical      CONDONED  
R104     Arjun Nair         61.36%  Maths 60%, Physics 58%, Chemistry 64%, Programming 63%, English 62%   none         DETAINED  
R105     Sneha Iyer         65.91%  Maths 65%, Physics 66%, Chemistry 67%, Programming 67%, English 66%   sports       CONDONED  
R106     Karan Patel        50.00%  Maths 50%, Physics 50%, Chemistry 50%, Programming 50%, English 50%   medical      DETAINED  
R108     Mohammed Ali       73.86%  Physics 74%, Programming 73%, English 72%                             none         DETAINED  
R110     Vikram Singh       77.27%  Physics 74%                                                           none         DETAINED  

3. SKIPPED LINES (6)
------------------------------------------------------------
Line 94 : expected 7 fields but found 6
Line 97 : invalid classes held 'forty'
Line 100 : classes attended must be between 0 and 30
Line 103 : flags must be Y or N
Line 106 : empty roll, name or subject
Line 109 : duplicate subject Maths

Students: 10, skipped lines: 6
=========================================================================
```

---

## 7. Code map

> The `.cpp` file has **no comments on purpose** - this README is the explanation.
> `attendance.cpp` is 320 lines including blank lines.

### 7.1 Top of the file (lines 1-13)

| Lines | What |
|---|---|
| 1-8 | `#include` lines: `<iostream>`, `<fstream>`, `<sstream>`, `<iomanip>`, `<string>`, `<vector>`, `<stdexcept>`, `<cctype>` |
| 10 | `using namespace std;` - so the code can write `cout` instead of `std::cout` |
| 12 | `MIN_ATTENDANCE = 75.0` |
| 13 | `WINDOW = 10.0` |

### 7.2 Data structures (lines 15-35)

| Lines | Item | What it does |
|---|---|---|
| 15-23 | `struct AttendanceRecord` | One subject of one student: `subject`, `held`, `attended`. `percentage()` returns `attended / held x 100`, or `0.0` if `held` is 0. |
| 25-35 | `struct CondonationFlags` | The **structure of flags** from the project sheet: `medical` and `sports`. `any()` says whether any proof exists; `text()` returns `none`, `medical`, `sports`, or `medical + sports`. |

### 7.3 Rule helpers (lines 37-57)

| Lines | Item | What it does |
|---|---|---|
| 37 | `enum Status` | `OK`, `CONDONED`, `DETAINED`. Bigger value = worse result, which makes "take the worst" easy. |
| 39-41 | `belowMinimum()` | `true` if a percentage is below 75%. |
| 43-47 | `evaluate()` | The decision: `OK`, `CONDONED`, or `DETAINED` for one percentage and one flag set. |
| 49-51 | `statusText()` | Turns the enum into the text printed in the report. |
| 53-57 | `pct()` | Formats a percentage: `pct(76.6666)` -> `76.67%`, `pct(70, 0)` -> `70%`. |

### 7.4 `class Student` (lines 59-112)

One `Student` object = one student in real life.

| Lines | Function | Simple explanation |
|---|---|---|
| 61 | `Student(roll, name)` | Creates a student. |
| 63 | `addRecord(record)` | Adds one subject record to the student's vector. |
| 65-68 | `mergeFlags(flags)` | Combines flags with OR: `Y` on any line stays `Y`. |
| 70-74 | `hasSubject(subject)` | `true` if the subject is already stored - used to catch duplicate lines. |
| 76-84 | `overall()` | Adds all `attended` and all `held`, then `attended / held x 100`. |
| 86-93 | `finalStatus()` | Takes the **worst** status among the overall and every subject. |
| 95-100 | `hasShortage()` | `true` if the overall **or** any subject is below 75% - this decides who is on the shortage list. |
| 102-105 | `roll()`, `name()`, `records()`, `flags()` | Getters that return `const` references (no copying, no changing). |
| 108-111 | Private members | `roll_`, `name_`, `vector<AttendanceRecord> records_`, `CondonationFlags flags_`. |

`vector<AttendanceRecord>` is the **array of objects**: it behaves like
`records_[i]`, but grows automatically and knows its own size.

### 7.5 `class AttendanceAnalyzer` (lines 114-300)

This class does the file work and the report work.

| Lines | Function | Simple explanation |
|---|---|---|
| 116-152 | `load(path)` | Opens the file, reads it line by line, skips blank/comment lines, validates each line, and builds the `Student` objects. **Throws** `runtime_error` if the file cannot be opened. |
| 154-211 | `report(out)` | Prints the three sections and the summary to any stream (`cout` or a file). |
| 213-218 | `save(path)` | Opens the output file and calls `report()`. **Throws** `runtime_error` if the file cannot be created. |
| 221-226 | `struct RawRow` | One parsed line, before it is merged into a `Student`. |
| 228-229 | Members | `vector<Student> students_` and `vector<string> errors_`. |
| 231-237 | `trim(text)` | Removes spaces/tabs from both ends of a string. |
| 239-249 | `parseInt(text, value)` | Converts `"40"` to `40`. Returns `false` for `"forty"`, `"40.5"`, `""`. Uses `try/catch` around `stoi`. |
| 251-255 | `parseFlag(text, value)` | Converts `Y/y/1` to `true` and `N/n/0` to `false`. |
| 257-293 | `parseRow(line, row, reason)` | Checks **all 7 fields**. Returns `false` plus a reason when the line is bad. |
| 295-299 | `findStudent(roll)` | Returns the position of a student in `students_`, or `students_.size()` if not found. |

Inside `report()`, the three sections are:

| Lines | Section |
|---|---|
| 159-178 | **1. Attendance per subject**, with an `OVERALL` row after each student's subjects |
| 180-204 | **2. Shortage list**, only students below 75% somewhere |
| 206-210 | **3. Skipped lines**, plus the one-line summary |

The columns are made with `setw`, `left`, and `right` - this is the **I/O formatting**
part of the project:

```cpp
out << left << setw(9) << student.roll() << setw(16) << student.name()
    << setw(14) << record.subject
    << right << setw(5) << record.held << setw(9) << record.attended
    << setw(8) << pct(record.percentage()) << "  "
    << left << setw(10) << statusText(evaluate(record.percentage(), student.flags()))
    << "\n";
```

`setw(n)` means "use n characters for this value", `left` pads on the right, and
`right` pads on the left (numbers look better this way).

### 7.6 `main()` (lines 302-320)

| Lines | Part | Simple explanation |
|---|---|---|
| 303-307 | Default paths | Input `data/attendance.txt`, output `shortage_report.txt`; the two optional command-line arguments override them. |
| 309-314 | `try` block | `load()` -> `report(cout)` -> `save()`, then prints the output file name. |
| 315-318 | `catch` block | Prints `[ERROR]` and returns `1` instead of crashing. |

---

## 8. How the project sheet is covered

| Requirement | Where it is done |
|---|---|
| Read attendance from a text file | `load()` (line 116) with `ifstream` + `getline` |
| Populate records | `parseRow()` (line 257) -> `Student::addRecord()` (line 63) |
| Report malformed lines | `errors_.push_back()` (lines 133, 144) -> printed in section 3 (line 206) |
| Subject-wise percentage | `AttendanceRecord::percentage()` (line 20) |
| Overall percentage | `Student::overall()` (line 76), weighted |
| Flag students below 75% | `belowMinimum()` (line 39), `Student::hasShortage()` (line 95) |
| Condonation with a structure of flags | `CondonationFlags` (line 25) + `evaluate()` (line 43) |
| Write shortage list to a new file | `save()` (line 213) -> `shortage_report.txt` |
| Console application | `main()` (line 302), `cout` |
| Input and output text files | `data/attendance.txt`, `shortage_report.txt` |
| Sample shortage report | Already generated in `shortage_report.txt` |
| Invalid lines skipped without crashing | `continue` after every bad line, `try/catch` in `parseInt` and `main` |

### OOP concepts used

| Concept | Where |
|---|---|
| **Structures** | `AttendanceRecord` (15), `CondonationFlags` (25), `RawRow` (221) |
| **Classes and objects** | `Student` (59), `AttendanceAnalyzer` (114) |
| **Array of objects** | `vector<AttendanceRecord> records_` (110), `vector<Student> students_` (228) |
| **Encapsulation** | Data members are `private`; access through public functions |
| **Abstraction** | `main()` only calls `load()`, `report()`, `save()` |
| **Constructor** | `Student(roll, name)` (61) |
| **Const-correctness** | Getters return `const` references; report functions are `const` |
| **Libraries** | `<iostream>`, `<fstream>`, `<sstream>`, `<iomanip>`, `<string>`, `<vector>`, `<stdexcept>`, `<cctype>` |
| **I/O formatting** | `setw`, `left`, `right`, `fixed`, `setprecision` |
| **File handling** | `ifstream` (read), `ofstream` (write), `getline` |
| **Exception handling** | `throw runtime_error` (lines 119, 216), `try/catch` (lines 240, 309) |

---

## 9. Error handling

A line is reported and skipped when:

| Check | Example bad line | Message in section 3 |
|---|---|---|
| Wrong number of fields | `R111\|Test Student\|Maths\|40\|30\|N` | `expected 7 fields but found 6` |
| Empty roll, name or subject | `\|No Roll\|Maths\|40\|30\|N\|N` | `empty roll, name or subject` |
| Classes held not a number or <= 0 | `R112\|Bad Number\|Maths\|forty\|30\|N\|N` | `invalid classes held 'forty'` |
| Classes attended not a number | `R1\|A\|Maths\|40\|x\|N\|N` | `invalid classes attended 'x'` |
| Attended outside 0 ... held | `R113\|Too Many\|Maths\|30\|35\|N\|N` | `classes attended must be between 0 and 30` |
| Flag not Y/N | `R114\|Bad Flag\|Maths\|40\|30\|X\|N` | `flags must be Y or N` |
| Same roll + same subject twice | `R101\|Ananya Sharma\|Maths\|40\|38\|N\|N` | `duplicate subject Maths` |

And for the files themselves:

* Input file missing -> `[ERROR] Could not open the input file "..."` and exit code `1`.
* Output file cannot be created -> `[ERROR] Could not create the report file "..."`.
* Windows `\r\n` line endings are handled.
* A file where every line is bad still produces a report with 0 students and the list
  of errors - it does not crash.

---

## 10. Data flow

```
main()
 |
 +- AttendanceAnalyzer analyzer;
 |
 +- analyzer.load("data/attendance.txt")
 |     for every line:
 |       trim -> skip blank/# -> parseRow
 |         valid   -> find/create Student -> addRecord + mergeFlags
 |         invalid -> errors_.push_back("Line N : reason") -> continue
 |
 +- analyzer.report(cout)
 |     1. attendance per subject (with OVERALL row)
 |     2. shortage list
 |     3. skipped lines + summary
 |
 +- analyzer.save("shortage_report.txt")
        same report, written with ofstream
```

---

## 11. Easy changes

| What you want to change | Where |
|---|---|
| Minimum attendance (75% -> 70%) | line 12, `MIN_ATTENDANCE` |
| Condonation window (10 -> 5 points) | line 13, `WINDOW` |
| Add a third proof (for example on-duty) | add a `bool` to `CondonationFlags` (line 25), read an 8th field in `parseRow` (line 257), print it in `text()` (line 31) |
| Add a subject | add 5 lines to `data/attendance.txt` |
| Change input/output file names | command line: `attendance.exe mydata.txt myreport.txt` |
| Add a report column | add one `<< setw(n) << "Header"` and one `<< setw(n) << value` in `report()` (line 154) |

---

## 12. Known limits

* Subject names are compared case-sensitively, so `Maths` and `maths` are different.
* Column widths are fixed (9 for roll, 16 for name, 14 for subject). A longer value
  pushes the rest of that row to the right.
* The shortage table is wide by design, so use a monospaced font and a wide window.
* All data is held in memory. That is fine for a college-sized file, not for millions
  of lines.

---

## 13. Troubleshooting

| Problem | Fix |
|---|---|
| `g++ is not recognized` | Use `build.bat` (it finds Dev-C++ automatically) or add MinGW to PATH. |
| `Could not open the input file "data/attendance.txt"` | Run from the project folder, or pass the full path as the first argument. |
| The report file is not created | Make sure the folder is writable; the program writes `shortage_report.txt` next to the executable. |
| Numbers look shifted in the console | Use a monospaced font (Consolas, Courier New) and a wide window. The file is always aligned. |
| `'stoi' is not a member of 'std'` | The compiler is in old C++ mode: compile with `-std=c++11` (already in `build.bat`). |

---

## 14. For the viva

See **`DEMO.md`** - a one-page script with the line map, six sentences to say, and the
five questions teachers usually ask.
