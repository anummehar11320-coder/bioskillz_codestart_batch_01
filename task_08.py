# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 08: Git & GitHub (Session 08)
# ============================================================
#
#  Name            :anum mehar 
#  GitHub username :anummehar11320-coder
#  Date            :11th december 
#
#  ⚠ BEFORE YOU START
#  Practise the Session 08 examples and the Week 4 Reference Guide
#  first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_08.py   (no spaces)
#                    e.g. ali_raza_task_08.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 11 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 WHAT YOU NEED
#  Git installed (check with: git --version) and a free GitHub
#  account. Most of this task happens in the TERMINAL and on
#  GitHub. In this file, you answer questions and paste what
#  you did into the variables below, so the file still runs.
#
#  This is the LAST task file. After this, your repo should
#  hold task 01 to task 08, a README.md and a .gitignore.
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Put the commands in order, then predict
# ------------------------------------------------------------
# You just finished task_08.py. Put these in the right order:
#   A) git push
#   B) git add task_08.py
#   C) git status
#   D) git commit -m "Add task 08"

ex1_order = "C, B, D, A"  # Check status, stage the file, commit, then push.

# Predict:
# 1. What does git status say right after git init in a
#    folder with 2 files?
# 2. You commit but don't push. Is the change on GitHub?
# 3. What does the dot mean in git add . ?

ex1_answer_1 = "Git reports that the repository has no commits yet and shows the 2 files as untracked (usually marked with ??)."
ex1_answer_2 = "No. The commit is saved locally; it appears on GitHub only after you push it to the remote repository."
ex1_answer_3 = "The dot means the current directory and all its contents (including subfolders), except files excluded by .gitignore."


# ------------------------------------------------------------
# Exercise 2: What went wrong?
# ------------------------------------------------------------
# For each error, write WHY it happened and the command that
# fixes it.
#
# Error 1:  $ git commit -m "Add task"
#           Author identity unknown
#
# Error 2:  $ git push -u origin main
#           error: src refspec main does not match any
#
# Error 3:  $ git add .
#           fatal: not a git repository
#
# Error 4:  $ git push
#           ! [rejected] main -> main (fetch first)

ex2_error_1 = """Why: Git does not know the name and email to attach to your commits.\nFix: git config --global user.name "Your Name"\n     git config --global user.email "you@example.com"\nThen run the commit command again."""
ex2_error_2 = """Why: There is no local branch named main with a commit to push (often no commit has been made yet).\nFix: git add .\n     git commit -m "Initial commit"\n     git branch -M main\n     git push -u origin main"""
ex2_error_3 = """Why: The terminal is currently outside a folder that has a Git repository.\nFix: cd path/to/your/project-folder\n     git init  (only if the folder has not already been initialized)"""
ex2_error_4 = """Why: The remote branch has commits that are not in the local branch, so Git refuses to overwrite them.\nFix: git pull --rebase origin main\n     git push\nIf Git reports conflicts, resolve them, then continue the rebase as instructed by Git."""


# ------------------------------------------------------------
# Exercise 3: Build your repo (done live in the session)
# ------------------------------------------------------------
# Follow the "Build together" steps from the slides:
#   git init -> git add . -> git commit -m "..." ->
#   git remote add origin <URL> -> git branch -M main ->
#   git push -u origin main
# Then paste your repo link here.

repo_link = https://github.com/anummehar11320-coder/bioskillz_codestart_batch_01


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Push everything
# ------------------------------------------------------------
# Make sure task_01 to task_08 are ALL in your repo, pushed
# with git (not only uploaded on the website).
# List the file names you can see on your GitHub repo page.

t1_files_in_repo = [
    "task_01.py",
    "task_02.py",
    "task_03.py",
    "task_04.py",
    "task_05.py",
    "task_06.py",
    "task_07.py",
    "task_08.py",
    "README.md",
    ".gitignore",
]  


# ------------------------------------------------------------
# Task 2: README.md
# ------------------------------------------------------------
# Create README.md in your repo with:
#   - a title (# ...)
#   - one line about CodeStart and who you are
#   - a list of your tasks (- Task 01: ...)
#   - one link (your LinkedIn or the BioSkillz website)
# Commit and push it, then check that GitHub shows it under
# your files. Paste the FIRST line of your README here.

https://github.com/anummehar11320-coder/bioskillz_codestart_batch_01/blob/main/README.md


# ------------------------------------------------------------
# Task 3: Your history
# ------------------------------------------------------------
# Make at least 3 commits with CLEAR messages (start with a
# verb: Add, Fix, Update). Then run:
#     git log --oneline
# and paste the output between the triple quotes.

t3_git_log = """
EXAMPLE ONLY — replace these lines with the real output of: git log --oneline
a1b2c3d Add task 08
b2c3d4e Add README and gitignore
c3d4e5f Add Python task files
"""


# ------------------------------------------------------------
# Task 4: .gitignore
# ------------------------------------------------------------
# Add a .gitignore file to your repo that skips at least:
#     __pycache__/
#     .venv/
# Commit and push it. Paste its contents here.

t4_gitignore = """
__pycache__/
.venv/
venv/
*.pyc
"""


# ------------------------------------------------------------
# Task 5: Clone test
# ------------------------------------------------------------
# 1. Clone your repo into a NEW folder:
#        git clone <your repo URL>
# 2. Edit any file in the cloned copy (e.g. add a line to
#    README.md).
# 3. git add, git commit, git push from the cloned folder.
# 4. Check the change on GitHub.
# Write the exact commands you used, one per line.

t5_commands = """
EXAMPLE COMMANDS — replace YOUR-USERNAME and YOUR-REPO with your actual details.
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
# Edit README.md and save the change
git status
git add README.md
git commit -m "Update README from cloned copy"
git push
"""


# ------------------------------------------------------------
# Summary: run this file to check your answers are filled in
# ------------------------------------------------------------
answers = {
    "Exercise 1 order": ex1_order,
    "Repo link": repo_link,
    "README title": t2_readme_title,
    "Git log": t3_git_log.strip(),
    ".gitignore": t4_gitignore.strip(),
    "Clone commands": t5_commands.strip(),
}
for label, value in answers.items():
    status = "done" if value else "MISSING"
    print(f"{label:<18} {status}")
print("Task files listed:", len(t1_files_in_repo), "of 8")
