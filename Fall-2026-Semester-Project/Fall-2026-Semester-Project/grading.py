"""Marks se percentage, grade aur GPA nikalne ke rules."""

SCALE = [(85, "A", 4.0), (70, "B", 3.0), (60, "C", 2.0), (50, "D", 1.0), (0, "F", 0.0)]


def calculate(marks):
    """marks: 0-100 ke numbers ki list. Return: (percentage, grade, gpa)."""
    if not marks:
        raise ValueError("Kam az kam ek subject zaroori hai.")
    if any(not 0 <= m <= 100 for m in marks):
        raise ValueError("Marks 0 se 100 ke darmiyan hone chahiye.")
    percentage = sum(marks) / len(marks)
    if min(marks) < 50:  # kisi ek subject mein fail = overall fail
        return round(percentage, 2), "F", 0.0
    for minimum, grade, gpa in SCALE:
        if percentage >= minimum:
            return round(percentage, 2), grade, gpa
