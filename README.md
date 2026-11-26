# -Multi-Stage-Examination-Eligibility-System
 Name:V.Siva Sambhavi 
 Roll number:N26V01A0389
 section:05 
## Project Description

The Multi-Stage Examination Eligibility System is a Python-based application that determines whether a student is eligible to appear for a final examination.

The system evaluates multiple academic and administrative requirements, including attendance, laboratory completion, internal assessment marks, and fee clearance.

It generates a student-wise eligibility report and lists all requirements that have not been satisfied.

## Objectives

- Calculate student attendance percentage.
- Check laboratory experiment completion.
- Verify minimum internal assessment marks.
- Confirm fee clearance status.
- Determine final examination eligibility.
- Report all unmet requirements.

## Eligibility Criteria

| Requirement | Minimum Condition |
|---|---|
| Attendance | At least 75% |
| Laboratory | All experiments completed |
| Internal Assessment | At least 40 out of 100 |
| Fee Clearance | All fees must be cleared |

## Technologies Used

- Python 3
- Variables and data types
- Arithmetic operators
- Conditional statements
- Lists
- Loops
- Functions
- String operations

## Algorithm

1. Start the program.
2. Read student name and student ID.
3. Input total classes and attended classes.
4. Calculate attendance percentage.
5. Input total laboratory experiments and completed experiments.
6. Calculate laboratory completion percentage.
7. Input internal assessment marks.
8. Input fee clearance status.
9. Check each eligibility condition independently.
10. Store every unmet requirement in a list.
11. Display the student details and academic information.
12. If no requirements are unmet, display eligible.
13. Otherwise, display not eligible and list all unmet requirements.
14. Stop the program.

## How to Run

### Step 1: Install Python

Install Python 3 from:

https://www.python.org/

### Step 2: Save the program

Save the Python code as:

`examination_eligibility.py`

### Step 3: Run the program

Open a terminal or command prompt and execute:

```bash
python examination_eligibility.py
```

## Sample Output

```text
==================================================
   MULTI-STAGE EXAMINATION ELIGIBILITY SYSTEM
==================================================
Enter student name: Rahul
Enter student ID: ST101
Enter total classes conducted: 100
Enter classes attended: 60
Enter total laboratory experiments: 10
Enter completed laboratory experiments: 7
Enter internal assessment marks: 35
Are all fees cleared? (yes/no): no

==================================================
             STUDENT ELIGIBILITY REPORT
==================================================
Student Name: Rahul
Student ID: ST101
Attendance: 60.00%
Laboratory Completion: 7/10
Lab Completion Percentage: 70.00%
Internal Marks: 35.0/100
Fee Clearance: Not Cleared
--------------------------------------------------
RESULT: NOT ELIGIBLE FOR FINAL EXAMINATION

Unmet Requirements:
1. Attendance is below 75%.
2. All laboratory experiments must be completed.
3. Internal marks must be at least 40.
4. All outstanding fees must be cleared.
==================================================
```

## Expected Result

The program successfully evaluates all examination eligibility conditions and displays the final result.

If the student satisfies every condition, the program displays:

`ELIGIBLE FOR FINAL EXAMINATION`

If one or more conditions are not satisfied, the program displays:

`NOT ELIGIBLE FOR FINAL EXAMINATION`

The system also reports every unmet requirement.

## Conclusion

This project demonstrates the use of Python programming concepts to solve a real-world academic problem. It provides a simple and effective method for checking examination eligibility and identifying the requirements students must fulfill before appearing for their final examination.
