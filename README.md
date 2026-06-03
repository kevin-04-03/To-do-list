Terminal Task Manager
A lightweight, robust Command-Line Interface (CLI) task management tool built in Python. This program allows users to seamlessly add, organize, track, modify, and delete tasks directly within the terminal, with a heavy focus on comprehensive edge-case handling and input validation.

Features
Task Progression Tracking: Tasks are initialized with a default state of Pending and can be updated to Done.

Filtered Visualizations: View your tasks collectively, or filter them dynamically by viewing only Pending tasks or Done tasks.

Inline Modifications: Update existing task descriptions on the fly without changing their status.

Robust Edge-Case Protections: * Duplicate Control: Prevents adding or changing a task description to a text description that already exists (case-insensitive).

Strict Empty Boundaries: Rejects blank entries or accidentally whitespace-only task entries.

Input Safeguards: Employs explicit try...except exception handling blocks to securely handle out-of-bounds numbers, decimal strings, and arbitrary alphabetical noise during selection loops.

Prerequisites
Python 3.x or higher installed on your machine.

How to Run
Save the provided script to a file, for example, task_manager.py.

Open your terminal or command prompt and navigate to the directory where the file is saved.

Launch the application by executing the following command:

Bash
python task_manager.py
How to Play / Menu System
When you execute the script, the interactive terminal dashboard presents 8 options:

Plaintext
Task Manager
1. Add Task
2. View All Tasks
3. Delete Task
4. Mark Task as Done
5. View Pending Tasks
6. View Done Tasks
7. Edit Task Description
8. Exit
Simply enter a number from 1 to 8 to run the respective operation, and follow the on-screen terminal text guidance.

Architectural Overview
The backend code layout splits your execution sequence across structured utility loops:

display_menu(): Renders the core options cleanly for user visualization.

add_task(tasks) / edit_task_description(tasks): Handles interactive string sanitization (.strip()), duplicates checking, and writes safely to the tracking collection.

mark_task_as_done(tasks): Isolates tasks retaining a "Pending" status dictionary value before mutating data structures.

delete_task(tasks): Shifts internal arrays safely via list .pop() indexing mechanics wrapped inside input integer verification trees.

main(): Instantiates the foundational tasks in-memory data store array and manages the core loop framework.
