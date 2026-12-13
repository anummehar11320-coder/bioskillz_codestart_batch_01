# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 05: Dictionaries & Sets (Session 05)
# ============================================================
#
#  Name            : ______Anum Mehar______________
#  GitHub username : ___anummehar11320-coder_________________
#  Date            : 4 December 2026
#
#  ⚠ BEFORE YOU START
#  Practise the Session 05 examples and the Week 3 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_05.py   (no spaces)
#                    e.g. ali_raza_task_05.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 4 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1) My prediction: 2
# 2) My prediction: 0
# 3) My prediction: {'x': 9}
# 4) My prediction: 1 (duplicate dictionary keys are overwritten)
# 5) My prediction: 3 (sets keep only unique values)
# 6) My prediction: [1, 2, 3] (| combines the sets)
#
# Check by running:
print("Exercise 1:")
d = {"a": 1, "b": 2}
print(d["b"])
d = {"a": 1}
print(d.get("z", 0))
d = {"x": 5}
d["x"] = 9
print(d)
print(len({"a": 1, "a": 2}))
print(len({1, 2, 2, 3}))
print(sorted({1, 2} | {2, 3}))


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should print Ali's marks, add Omar with 64,
# print every name with its marks, and add 5 to a SET called
# seen. It has 4 bugs.
#
#     marks = {"Ali": 72, "Sara": 95}
#     print(marks["ali"])
#     marks.append("Omar", 64)
#
#     for name, m in marks:
#         print(name, m)
#
#     seen = {}
#     seen.add(5)
#
# Fixed program:
marks = {"Ali": 72, "Sara": 95}
print(marks["Ali"])  # Fix 1: dictionary keys are case-sensitive; use "Ali".
marks["Omar"] = 64   # Fix 2: add a dictionary item with a key and value.

for name, m in marks.items():  # Fix 3: use .items() to get key-value pairs.
    print(name, m)

seen = set()  # Fix 4: {} creates an empty dictionary, not an empty set.
seen.add(5)
print(seen)


# ------------------------------------------------------------
# Exercise 3: Word frequency counter
# ------------------------------------------------------------
# Write a program that:
#   1. Asks for a sentence
#   2. Makes it lowercase and splits it into words
#   3. Counts each word with a dictionary and .get()
#   4. Prints each word and its count
#   5. Prints how many UNIQUE words there are (use a set)
#
# Example:
#   Sentence: The cat and the hat
#   the: 2
#   cat: 1
#   and: 1
#   hat: 1
#   Unique words: 4
#
# Bonus: also print the most common word.
#
# Solution:
sentence = input("Enter a sentence: ")
words = sentence.lower().split()

word_counts = {}
for word in words:
    word_counts[word] = word_counts.get(word, 0) + 1

print("Word counts:")
for word, count in word_counts.items():
    print(word + ":", count)

unique_words = set(words)
print("Unique words:", len(unique_words))

if word_counts:
    most_common = max(word_counts, key=word_counts.get)
    print("Most common word:", most_common)


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Student dictionary
# ------------------------------------------------------------
# 1. Make a dictionary of 5 students and their marks.
# 2. Add a 6th student.
# 3. Update one student's marks.
# 4. Delete one student (use del or pop).
# 5. Print every student and marks using .items().
# 6. Print the topper (name and marks) and the class average.
#
# Example (last two lines):
#   Topper: Sara (95)
#   Average: 78.5   (yours will depend on your marks)
#
# Solution:
students = {
    "Ali": 72,
    "Sara": 95,
    "Omar": 64,
    "Ayesha": 88,
    "Bilal": 79
}

students["Hina"] = 91       # Add a sixth student.
students["Ali"] = 80        # Update Ali's marks.
del students["Omar"]        # Delete Omar.

print("Student marks:")
for name, marks in students.items():
    print(name, marks)

topper = max(students, key=students.get)
average = sum(students.values()) / len(students)
print("Topper:", topper, "(" + str(students[topper]) + ")")
print("Average:", average)


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1) My prediction: ['a', 'b']
# 2) My prediction: {'a': 1, 'b': 1}
# 3) My prediction: True False (in checks dictionary keys, not values)
# 4) My prediction: 3 (sets store unique values)
# 5) My prediction: [2, 3] (& gives the intersection)
# 6) My prediction: 80 (index 1 is the second list item)
#
# Check by running:
print("Task 2:")
d = {"a": 1, "b": 2}
print(list(d.keys()))
d = {"a": 1}
d["b"] = d.get("b", 0) + 1
print(d)
print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})
s = {3, 1, 3, 2}
s.add(1)
print(len(s))
print(sorted({1, 2, 3} & {2, 3, 4}))
student = {"name": "Ali", "marks": [72, 80]}
print(student["marks"][1])



# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should count how many times each fruit
# appears, print the counts, and print the unique fruits
# in sorted order. It has 4 bugs.
#
#     fruits = ["apple", "mango", "apple", "kiwi"]
#     count = {}
#     for f in fruits:
#         count[f] = count[f] + 1
#
#     for fruit, n in count.item():
#         print(fruit, n)
#
#     unique = set(fruits)
#     print(unique[0])
#     print(sorted(unique)
#
# Fixed program:
fruits = ["apple", "mango", "apple", "kiwi"]
count = {}

for f in fruits:
    count[f] = count.get(f, 0) + 1  # Fix 1: .get(f, 0) starts a new fruit at zero.

for fruit, n in count.items():     # Fix 2: the correct method is .items().
    print(fruit, n)

unique = set(fruits)
# Fix 3: sets cannot be accessed by index; print the sorted set instead.
# Fix 4: the sorted() call must have its closing parenthesis.
print(sorted(unique))


# ------------------------------------------------------------
# Task 4: Phone book
# ------------------------------------------------------------
# Write a menu that repeats (while True):
#   1. Add contact     -> ask for a name and number, save it
#   2. Search contact  -> ask for a name; use .get() to print
#                         the number or "Not found"
#   3. Delete contact  -> remove it (print a message if it
#                         isn't there)
#   4. Show all        -> print every name and number
#   5. Quit            -> break
#
# Example:
#   1) Add  2) Search  3) Delete  4) Show  5) Quit
#   Choose: 1
#   Name: Ali
#   Number: 0300-1234567
#   Choose: 2
#   Name: Sara
#   Not found
#
# Solution:
contacts = {}

while True:
    print("\\n1) Add  2) Search  3) Delete  4) Show  5) Quit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        number = input("Number: ")
        contacts[name] = number
        print("Contact saved.")

    elif choice == "2":
        name = input("Name: ")
        number = contacts.get(name)
        if number is not None:
            print("Number:", number)
        else:
            print("Not found")

    elif choice == "3":
        name = input("Name: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted.")
        else:
            print("Not found")

    elif choice == "4":
        if contacts:
            for name, number in contacts.items():
                print(name, number)
        else:
            print("Phone book is empty.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Solve a small problem from YOUR field using dictionaries or
# sets. Choose ONE option (or create your own):
#
#   Option A: Base counter
#     Ask for a DNA sequence. Count A, T, G and C with a
#     dictionary and print each count.
#     Example: ATGCAT -> {'A': 2, 'T': 2, 'G': 1, 'C': 1}
#
#   Option B: Compare two species lists
#     Make two sets of species found at two sites. Print the
#     species found at both sites, at only site 1, and the
#     total number of different species.
#
#   Option C: Your own idea
#     Any problem from your subject that uses a dict or set.
#     Describe it in a comment first.
#
# Option A: DNA base counter
# This program counts the four DNA bases (A, T, G and C).
dna = input("Enter a DNA sequence: ").upper()
base_counts = {"A": 0, "T": 0, "G": 0, "C": 0}

for base in dna:
    if base in base_counts:
        base_counts[base] += 1
    else:
        print("Warning: ignoring invalid character:", base)

print("DNA base counts:", base_counts)
