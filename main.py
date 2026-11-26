 
# Multi-Stage Examination Eligibility System

# Eligibility requirements
MIN_ATTENDANCE = 75
MIN_INTERNAL_MARKS = 40
TOTAL_INTERNAL_MARKS = 100


def check_eligibility():
    print("=" * 50)
    print("   MULTI-STAGE EXAMINATION ELIGIBILITY SYSTEM")
    print("=" * 50)

    # Student details
    student_name = input("Enter student name: ")
    student_id = input("Enter student ID: ")

    # Attendance details
    total_classes = int(input("Enter total classes conducted: "))
    attended_classes = int(input("Enter classes attended: "))

    # Laboratory completion
    total_labs = int(input("Enter total laboratory experiments: "))
    completed_labs = int(input("Enter completed laboratory experiments: "))

    # Internal assessment
    internal_marks = float(input("Enter internal assessment marks: "))

    # Fee clearance
    fee_cleared = input("Are all fees cleared? (yes/no): ").strip().lower()

    # Calculate attendance
    if total_classes > 0:
        attendance_percentage = (
            attended_classes / total_classes
        ) * 100
    else:
        attendance_percentage = 0

    # Calculate laboratory completion
    if total_labs > 0:
        lab_completion_percentage = (
            completed_labs / total_labs
        ) * 100
    else:
        lab_completion_percentage = 0

    # Store unmet requirements
    unmet_requirements = []

    # Check attendance
    if attendance_percentage < MIN_ATTENDANCE:
        unmet_requirements.append(
            f"Attendance is below {MIN_ATTENDANCE}%."
        )

    # Check laboratory completion
    if completed_labs < total_labs:
        unmet_requirements.append(
            "All laboratory experiments must be completed."
        )

    # Check internal assessment marks
    if internal_marks < MIN_INTERNAL_MARKS:
        unmet_requirements.append(
            f"Internal marks must be at least "
            f"{MIN_INTERNAL_MARKS}."
        )

    # Check fee clearance
    if fee_cleared != "yes":
        unmet_requirements.append(
            "All outstanding fees must be cleared."
        )

    # Display student report
    print("\n" + "=" * 50)
    print("             STUDENT ELIGIBILITY REPORT")
    print("=" * 50)

    print("Student Name:", student_name)
    print("Student ID:", student_id)

    print(f"Attendance: {attendance_percentage:.2f}%")
    print(
        f"Laboratory Completion: "
        f"{completed_labs}/{total_labs}"
    )
    print(
        f"Lab Completion Percentage: "
        f"{lab_completion_percentage:.2f}%"
    )
    print(
        f"Internal Marks: "
        f"{internal_marks}/{TOTAL_INTERNAL_MARKS}"
    )
    print(
        "Fee Clearance:",
        "Cleared" if fee_cleared == "yes" else "Not Cleared"
    )

    print("-" * 50)

    # Final eligibility decision
    if len(unmet_requirements) == 0:
        print("RESULT: ELIGIBLE FOR FINAL EXAMINATION")
        print("All eligibility requirements are satisfied.")
    else:
        print("RESULT: NOT ELIGIBLE FOR FINAL EXAMINATION")
        print("\nUnmet Requirements:")

        for number, requirement in enumerate(
            unmet_requirements, start=1
        ):
            print(f"{number}. {requirement}")

    print("=" * 50)


# Main program
check_eligibility()
