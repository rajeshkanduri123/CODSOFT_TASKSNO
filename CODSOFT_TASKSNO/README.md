# CodSoft Python Programming Internship Tasks

**Intern:** KANDURI RAJESH  
**Repository:** `CODSOFT_TASKSNO`  
**Language:** Python 3  
**Dependencies:** Python standard library only

This repository contains five separate command-line projects prepared according to the CodSoft Python Programming Internship task descriptions.

## Projects

| Task | Project | Main features |
|---|---|---|
| 1 | To-Do List | Add, view, update, delete, complete tasks; priority and due date; JSON persistence |
| 2 | Calculator | Addition, subtraction, multiplication, division, modulo, exponentiation; input validation and session history |
| 3 | Password Generator | User-selected length and character groups; secure random generation using `secrets` |
| 4 | Rock-Paper-Scissors | Play against the computer; multiple rounds; score tracking |
| 5 | Contact Book | Add, view, search, update and delete contacts; JSON persistence |

## Requirements

- Python 3.9 or later recommended
- Visual Studio Code
- Python extension for VS Code (Microsoft)

No third-party Python packages are required.

## Run a task

Open this folder in VS Code, open the integrated terminal (**Terminal → New Terminal**) and run one command:

```bash
python task1_todo_list.py
python task2_calculator.py
python task3_password_generator.py
python task4_rock_paper_scissors.py
python task5_contact_book.py
```

On some Windows installations, use `py` instead of `python`, for example:

```bash
py task1_todo_list.py
```

Run only one command at a time. Choose the task you want to demonstrate.

## Data storage

- Task 1 creates `tasks.json` automatically when tasks are saved.
- Task 5 creates `contacts.json` automatically when contacts are saved.
- These JSON files are local runtime data files. They are not required to be committed to GitHub.

## Suggested testing

### Task 1 — To-Do List
1. Add a task with a title, priority and due date.
2. View all tasks and pending tasks.
3. Mark the task completed.
4. Update the task.
5. Delete a test task.
6. Close and reopen the program to verify saved tasks remain.

### Task 2 — Calculator
1. Test `25 + 5`, `25 - 5`, `25 * 5` and `25 / 5`.
2. Test division by zero.
3. Enter letters instead of a number to test input validation.
4. View and clear calculation history.

### Task 3 — Password Generator
1. Generate a password with all character types enabled.
2. Try a length below the minimum.
3. Generate a password using only numbers or only letters.
4. Verify the generated password has the requested length.

### Task 4 — Rock-Paper-Scissors
1. Play several rounds.
2. Check win, loss and tie results.
3. Enter an invalid choice.
4. Type `q` to quit and view the final score.

### Task 5 — Contact Book
1. Add a contact with name, phone, email and address.
2. View all contacts.
3. Search by part of a name and by phone number.
4. Update a contact.
5. Delete a test contact.
6. Restart the program to verify saved contacts remain.

## GitHub upload

Create one public GitHub repository named **`CODSOFT_TASKSNO`**. From the VS Code terminal, run:

```bash
git init
git add .
git commit -m "Add CodSoft Python internship tasks"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/CODSOFT_TASKSNO.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Create the empty repository on GitHub first. If Git asks you to sign in, complete the browser sign-in prompt.

For later changes:

```bash
git add .
git commit -m "Improve Python internship projects"
git push
```

## Notes

- Each task is an independent Python file and can be run separately.
- The programs use input validation and clear menu options.
- Tasks and contacts are stored locally in JSON files.
- Do not upload private personal contact information or real passwords to a public repository.
