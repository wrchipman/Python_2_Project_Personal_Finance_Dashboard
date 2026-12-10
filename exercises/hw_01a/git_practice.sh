#!/usr/bin/env bash
# Homework 1a, Assignment 3 Part B: branch practice in a scratch repository.
# Run in Git Bash from outside any project folder. It creates ./branch-practice.
set -x
mkdir branch-practice && cd branch-practice || exit 1

# 1. First commit
git init
echo "line one" > notes.txt
git add notes.txt
git commit -m "Add notes"
git branch -M main

# 2. Branch and commit
git checkout -b feature/one
echo "line two" >> notes.txt
git commit -am "Add second line"

# 3. The files follow the branch
git checkout main
cat notes.txt
git checkout feature/one
cat notes.txt

# 4. Fast-forward merge
git checkout main
git merge feature/one
git branch -d feature/one
git branch

# 5. Merge commit
git checkout -b feature/two
echo "buy paper" > todo.txt
git add todo.txt
git commit -m "Add todo"
git checkout main
echo "line three" >> notes.txt
git commit -am "Add third line"
git merge --no-edit feature/two
git log --oneline --graph
git branch -d feature/two

# 6. Conflict, resolved by hand
git checkout -b feature/three
sed -i '1s/.*/line one from feature three/' notes.txt
git commit -am "Change first line on feature three"
git checkout main
sed -i '1s/.*/line one from main/' notes.txt
git commit -am "Change first line on main"
git merge feature/three          # stops with a conflict
cat notes.txt                    # shows the three marker lines
# Keep main's line and remove all three markers.
sed -i '/^<<<<<<< /d; /^=======$/,/^>>>>>>> /d' notes.txt
git add notes.txt
git commit --no-edit
git log --oneline --graph
git branch -d feature/three

# 7. Conflict, aborted
git checkout -b feature/four
sed -i '1s/.*/line one from feature four/' notes.txt
git commit -am "Change first line on feature four"
git checkout main
sed -i '1s/.*/another line one from main/' notes.txt
git commit -am "Change first line on main again"
git merge feature/four           # stops with a conflict
git merge --abort
git status                       # clean working tree
