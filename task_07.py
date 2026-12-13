# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 07: NumPy & pandas (Session 07)
# ============================================================
#
#  Name            :anum mehar
#  GitHub username :anummehar11320-coder
#  Date            :11 december
#
#  ⚠ BEFORE YOU START
#  Practise the Session 07 examples and the Week 4 Reference Guide
#  first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_07.py   (no spaces)
#                    e.g. ali_raza_task_07.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 11 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 FILES YOU NEED
#  Download students.csv from the CodeStart GitHub repo and
#  save it in the SAME folder as this file.
#  Install the libraries once, in the VS Code terminal:
#      pip install numpy pandas openpyxl   (Mac: pip3 install ...)
#  Using Google Colab? They are already installed: just upload
#  students.csv in the Files panel on the left.
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

import numpy as np
import pandas as pd

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  print(np.array([1, 2, 3]) * 2)
#     My prediction: [2 4 6]
#
# 2)  print([1, 2, 3] * 2)
#     My prediction: [1, 2, 3, 1, 2, 3] (a list is repeated, not multiplied element-by-element)
#
# 3)  a = np.array([4, 8, 6])
#     print(a.mean())
#     My prediction: 6.0
#
# 4)  a = np.array([5, 12, 8])
#     print(a[a > 6])
#     My prediction: [12  8]
#
# 5)  df = pd.read_csv("students.csv")
#     print(df.shape)
#     My prediction: (6, 5), if students.csv has the supplied six rows and five columns.
#
# 6)  print(df["python"].max())
#     My prediction: 95, using the supplied students.csv data.

# Run the examples (students.csv must be in this folder).
try:
    demo_df = pd.read_csv("students.csv")
    print("Exercise 1 checks:")
    print(np.array([1, 2, 3]) * 2)
    print([1, 2, 3] * 2)
    print(np.array([4, 8, 6]).mean())
    print(np.array([5, 12, 8])[np.array([5, 12, 8]) > 6])
    print(demo_df.shape)
    print(demo_df["python"].max())
except FileNotFoundError:
    print("students.csv not found. Download it and put it beside this Python file.")

# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should show the first rows, print the Python
# average, keep group B students with 80+, and sort by marks.
# It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.head())  # Fix 1: head is a method; parentheses call it.
#
#     print(df["python"].mean())  # Fix 2: use the actual lowercase column name.
#
#     top = df[(df["python"] >= 80) & (df["group"] == "B")]  # Fix 3: use & with each condition in parentheses.
#     ranked = df.sort_values("python", ascending=False)  # Fix 4: Python Boolean is False, capitalized.
#
# Hint: one bug gives no error at all. It just prints
# something strange.
#
# Write and run the corrected program. The four corrections are explained above.
try:
    df = pd.read_csv("students.csv")
    print(df.head())  # Fix 1: call head() with parentheses.
    print("Python average:", df["python"].mean())  # Fix 2: correct lowercase column name.
    top = df[(df["python"] >= 80) & (df["group"] == "B")]  # Fix 3: use & and parenthesized conditions.
    ranked = df.sort_values("python", ascending=False)  # Fix 4: False must start with a capital letter.
    print("Group B students with 80+ in Python:")
    print(top)
    print("Students sorted by Python marks:")
    print(ranked)
except FileNotFoundError:
    print("students.csv not found. Download it and put it beside this Python file.")

# ------------------------------------------------------------
# Exercise 3: Attendance check
# ------------------------------------------------------------
# Using students.csv:
#   1. Print the average attendance, rounded to 2 decimals
#   2. Print the students with attendance below 80
#   3. Add a column "passed" that is True when python >= 50
#   4. Save everything to results.csv (index=False)
#
# Expected output:
#   Average attendance: 85.83
#      name  attendance
#   2  Omar          75
#   4  Zain          70
#   Saved results.csv
#
# Bonus: print the average attendance of each group using
# groupby.
#
# 1. Load the CSV file into a DataFrame.
# 2. Calculate and print average attendance to 2 decimal places.
# 3. Display students whose attendance is below 80.
# 4. Add a True/False passed column and save all data without row indexes.
try:
    df = pd.read_csv("students.csv")
    print("Average attendance:", round(df["attendance"].mean(), 2))
    print(df[df["attendance"] < 80][["name", "attendance"]])
    df["passed"] = df["python"] >= 50
    df.to_csv("results.csv", index=False)
    print("Saved results.csv")

    # Bonus: calculate average attendance separately for each group.
    print("Average attendance by group:")
    print(df.groupby("group")["attendance"].mean())
except FileNotFoundError:
    print("students.csv not found. Download it and put it beside this Python file.")

# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: NumPy marks
# ------------------------------------------------------------
# 1. Make a NumPy array of 8 marks (any values out of 100).
# 2. Print the mean, max and min.
# 3. Print only the marks ABOVE the mean (use a mask).
# 4. Count how many marks are 80 or more.
# 5. Add 5 bonus marks to every student and print the new array.
#
# Example with [72, 95, 64, 88, 45, 81, 77, 90]:
#   Mean: 76.5   Max: 95   Min: 45
#   Above mean: [95 88 81 77 90]
#   80 or more: 4
#   With bonus: [ 77 100  69  93  50  86  82  95]
#
# Create an array containing eight marks.
marks = np.array([72, 95, 64, 88, 45, 81, 77, 90])

# Print the mean, highest mark and lowest mark.
print("Mean:", marks.mean())
print("Max:", marks.max())
print("Min:", marks.min())

# Use a Boolean mask to select marks greater than the mean.
print("Above mean:", marks[marks > marks.mean()])

# Count marks that are 80 or more.
print("80 or more:", np.sum(marks >= 80))

# Add five bonus marks to every value.
print("With bonus:", marks + 5)


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
#     My prediction: [11 22 33]
#
# 2)  a = np.array([4, 7, 9, 2])
#     print(a[a % 2 == 0])
#     My prediction: [4 2]
#
# 3)  print(np.arange(1, 6))
#     My prediction: [1 2 3 4 5]
#
# 4)  df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
#     print(df.shape)
#     My prediction: (3, 2)
#
# 5)  print(df["y"].sum())
#     My prediction: 15
#
# 6)  print(len(df[df["x"] > 1]))
#     My prediction: 2

# Run Task 2 examples to verify the predictions.
test_df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
print("Task 2 checks:")
print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
a = np.array([4, 7, 9, 2])
print(a[a % 2 == 0])
print(np.arange(1, 6))
print(test_df.shape)
print(test_df["y"].sum())
print(len(test_df[test_df["x"] > 1]))

# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should print the table's size, print the Python
# average, keep students with attendance above 80 AND python
# above 60, and save them to good.csv. It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.shape)  # Fix 1: shape is an attribute, not a function.
#
#     avg = df["python"].mean()  # Fix 2: call mean() to calculate the average.
#     print("Average:", avg)
#
#     good = df[(df["attendance"] > 80) & (df["python"] > 60)]  # Fix 3: parenthesize each condition and use &.
#     good.to_csv("good.csv", index=False)  # Fix 4: False is capitalized.
#
# Corrected version of the program with each fix explained above.
try:
    df = pd.read_csv("students.csv")
    print("Table size:", df.shape)  # Fix 1: shape does not use parentheses.
    avg = df["python"].mean()  # Fix 2: mean() must be called.
    print("Average:", avg)
    good = df[(df["attendance"] > 80) & (df["python"] > 60)]  # Fix 3: use & and parentheses.
    good.to_csv("good.csv", index=False)  # Fix 4: use capital F in False.
    print("Saved good.csv")
    print(good)
except FileNotFoundError:
    print("students.csv not found. Download it and put it beside this Python file.")

# ------------------------------------------------------------
# Task 4: Analyse students.csv
# ------------------------------------------------------------
# Load students.csv and answer each question with code:
#   1. How many rows and columns? Show the first 3 rows.
#   2. Who is the topper in python? (name and marks)
#   3. What is the average of python and of biology?
#   4. How many values are missing in each column?
#   5. What is the average python mark of each group?
#   6. Add a "grade" column using your get_grade() function
#      from Task 06 and .apply()
#   7. Sort by python, highest first, and save the result to
#      class_report.xlsx (index=False)
#
# Some expected answers:
#   (6, 5)
#   Topper: Sara 95
#   Group averages: A 60.3, B 88.0
#
# Load the dataset.
try:
    df = pd.read_csv("students.csv")

    # 1. Show the number of rows and columns, and display the first 3 rows.
    print("Rows and columns:", df.shape)
    print("First 3 rows:")
    print(df.head(3))

    # 2. Find the student with the highest Python mark.
    topper = df.loc[df["python"].idxmax()]
    print("Topper:", topper["name"], topper["python"])

    # 3. Calculate average marks in Python and Biology.
    print("Average Python:", df["python"].mean())
    print("Average Biology:", df["biology"].mean())

    # 4. Count missing values in every column.
    print("Missing values:")
    print(df.isnull().sum())

    # 5. Calculate the average Python mark for each group.
    print("Python average by group:")
    print(df.groupby("group")["python"].mean())

    # 6. Define a grade function and apply it to the Python marks.
    def get_grade(mark):
        if pd.isna(mark):
            return "No mark"
        if mark >= 80:
            return "A"
        elif mark >= 70:
            return "B"
        elif mark >= 60:
            return "C"
        elif mark >= 50:
            return "D"
        else:
            return "F"

    df["grade"] = df["python"].apply(get_grade)
    print(df[["name", "python", "grade"]])

    # 7. Sort from highest to lowest Python mark and save as Excel.
    report = df.sort_values("python", ascending=False)
    report.to_excel("class_report.xlsx", index=False)
    print("Saved class_report.xlsx")
except FileNotFoundError:
    print("students.csv not found. Download it and put it beside this Python file.")
except KeyError as error:
    print("A required column is missing from students.csv:", error)


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Make a small dataset from YOUR subject, with at least
# 6 rows and 3 columns. Either:
#   - create a CSV file in Excel or a text editor, or
#   - build a DataFrame from a dictionary (Session 05!)
#
# Ideas: lab readings (sample, temperature, pH), plant growth
# (plant, week, height), patient data (age, weight, BP),
# sales (item, city, units).
#
# Then:
#   1. Show it with head() and describe()
#   2. Filter rows with one condition
#   3. Sort by one column
#   4. Use groupby (if you have a category column)
#   5. Save your result to a CSV or Excel file
# Add a comment above each step saying what it shows.
#
# Create a small biotechnology dataset with six lab samples.
lab_data = {
    "sample": ["S1", "S2", "S3", "S4", "S5", "S6"],
    "treatment": ["Control", "Control", "Drug A", "Drug A", "Drug B", "Drug B"],
    "cell_viability": [98, 95, 78, 75, 60, 65],
    "pH": [7.2, 7.3, 7.1, 7.0, 6.9, 7.0]
}
lab_df = pd.DataFrame(lab_data)

# 1. head() shows the first five rows of the dataset.
print("First rows:")
print(lab_df.head())

# describe() gives summary statistics for numerical columns.
print("Summary statistics:")
print(lab_df.describe())

# 2. Filter samples with cell viability below 80 percent.
low_viability = lab_df[lab_df["cell_viability"] < 80]
print("Samples with cell viability below 80:")
print(low_viability)

# 3. Sort samples by cell viability from highest to lowest.
sorted_lab = lab_df.sort_values("cell_viability", ascending=False)
print("Samples sorted by cell viability:")
print(sorted_lab)

# 4. groupby() calculates average cell viability for each treatment.
print("Average cell viability by treatment:")
print(lab_df.groupby("treatment")["cell_viability"].mean())

# 5. Save the sorted dataset to a CSV file without row indexes.
sorted_lab.to_csv("biotechnology_lab_results.csv", index=False)
print("Saved biotechnology_lab_results.csv")
