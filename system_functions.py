# -*- coding: utf-8 -*-
"""
Created on Sat Jun 20 13:09:43 2026

@author: trist
"""
import csv
import threading
from pathlib import Path

FILE_PATH_DEFAULT = "module_assessment_grades.csv"

FIELDS = [
    "Student No", "Name", "Surname", "Module",
    "Quiz(10%)", "Project(20%)", "Final Exam(50%)",
    "Practical(20%)", "Overall Grade",
]

ASSESSMENT_FIELDS = ["Quiz(10%)", "Project(20%)", "Final Exam(50%)", "Practical(20%)"]

WEIGHTINGS = {
    "Quiz(10%)":       0.10,
    "Project(20%)":    0.20,
    "Final Exam(50%)": 0.50,
    "Practical(20%)":  0.20,
}

def storeStudentGrades(rows, file_path=FILE_PATH_DEFAULT):
    try:
        with open(file_path, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            for row in rows:
                writer.writerow(row)
        return True
    except Exception as error:
        print("Error: Could not store data to file: " + str(error))
        return False


def readStudentGrades(file_path=FILE_PATH_DEFAULT): 
    records = []
    try:
        if Path(file_path).exists():
            with open(file_path, "r", encoding="utf-8", newline="") as file:
                reader = csv.reader(file)
                for row in reader:
                    if len(row) < len(FIELDS):
                        continue
                    record = {field: row[i].strip() for i, field in enumerate(FIELDS)}
                    records.append(record)
    except Exception as error:
        print("Error: could not read file " + str(error))
    return records


def validateRecord(records):
    warnings = []
    assessment_fields = ["Quiz(10%)", "Project(20%)", "Final Exam(50%)", "Practical(20%)", "Overall Grade"]

    for record in records:
        student_no = record.get("Student No", "")

        if student_no == "":
            warnings.append("A record has a missing student number")

        for field in ["Name", "Surname", "Module"]:
            if record.get(field, "") == "":
                warnings.append(f"Warning: Student {student_no} - '{field}' is empty")

        for field in assessment_fields:
            value = record.get(field, "")
            if value == "":
                warnings.append(f"Warning: Student {student_no} - {field} is missing")
                continue
            try:
                mark = float(value)
                if mark < 0 or mark > 100:
                    warnings.append(
                        f"Warning: Student {student_no} {field} value {value} is out of range (0-100)")
            except ValueError:
                warnings.append(
                    f"Warning: Student: {student_no} {field} has an invalid value {value}")

    return warnings

def calculateOverallGrade(record):
    total_weight = 0.0
    weighted_sum = 0.0

    for field, weight in WEIGHTINGS.items():
        value = record.get(field, "")
        if value is None:
            continue
        value = str(value).strip()

        if value == "":
            continue

        try:
            mark = float(value)
            if mark < 0 or mark > 100:
                continue
            weighted_sum += mark * weight
            total_weight += weight
        except ValueError:
            continue

    if total_weight == 0:
        return None

    return round(weighted_sum / total_weight, 1)


def processStudentGrade(record, results, index):
    student_no = record["Student No"]
    calculated = calculateOverallGrade(record)
    results[index] = (student_no, calculated)


def calculateAllGrades(records):
    results = [None] * len(records)
    threads = []
    for i, record in enumerate(records):
        thread = threading.Thread(target=processStudentGrade, args=(record, results, i))
        threads.append(thread)
        thread.start()
    for thread in threads:
        thread.join()
    return results