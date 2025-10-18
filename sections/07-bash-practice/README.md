# 07 — Bash and Git Practice

This section provides simple exercises to practice using the Bash shell and Git.

## Bash basics

1. **List contents**: List the contents of the current directory showing hidden files (use `ls -a`).
2. **Current directory**: Display the current working directory (use `pwd`).
3. **Count lines**: Show the number of lines in `sections/01-list-comprehensions/src/exercises.py` (hint: `wc -l`).
4. **Search TODOs**: Search for the word "TODO" recursively within the project (hint: `grep -R`).
5. **Head of this file**: Display the first 3 lines of this README file (hint: `head -n 3`).
6. **Combine files**: Concatenate the files in `sections/02-dict-comprehensions` into a single stream and count the total number of characters (hint: `cat` and `wc -m`).
7. **Find Python files**: Find all Python files under `sections/` and list their names (hint: `find` with `-name '*.py'`).

## Git basics

1. **Init**: Initialise a Git repository in the project root (`git init`).
2. **Status**: Check the status of your working tree (`git status`).
3. **Commit**: Stage all new files and commit with the message `"Initial commit"` (`git add .` then `git commit -m "Initial commit"`).
4. **Branch**: Create a new branch called `practice/bash` (`git checkout -b practice/bash`).
5. **Modify**: Make a change (e.g. add a comment to `README.md`), stage it, and commit with an appropriate message.
6. **View log**: View the last 3 commits in a concise log format (`git log --oneline -3`).

> Tip: You can perform these exercises manually in your terminal; there are no tests for this section.