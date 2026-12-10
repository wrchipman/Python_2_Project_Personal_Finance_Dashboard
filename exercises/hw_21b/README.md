# Homework 21b scripts

`profile_run.py` and `benchmark.py` are copies of the untracked files in the
project's `scripts/` folder. The lesson branches ignore them, so they are kept
here for reference.

`benchmark.py` runs anywhere. `profile_run.py` needs the `dashboard` package:
copy it into `scripts/` on the `lesson_21` branch and run it from the project
root with the root on the path.

    PowerShell:  $env:PYTHONPATH = "."; python scripts/profile_run.py
    bash:        PYTHONPATH=. python scripts/profile_run.py

Without that, `python scripts/profile_run.py` raises ModuleNotFoundError,
because Python searches the script's folder and not the project root.

The profile and fix item is on the lesson branches.
