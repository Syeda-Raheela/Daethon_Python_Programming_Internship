# Task 3: Automated File Organizer & Cleanup Utility

A Python automation script that organizes a cluttered folder (e.g., Downloads)
by sorting files into category subfolders based on their extensions.

## Features
- Scans a folder and checks every file's extension
- Dynamically creates category subfolders (Documents, Images, Videos, Archives, Code)
- Safely moves files using `shutil.move()`
- Handles naming collisions (`photo.jpg` -> `photo_1.jpg`), nothing is overwritten
- Handles `PermissionError` and `FileExistsError` without crashing
- Logs every action to the console and to `organizer.log`
- Prints an execution summary (files moved per category, skipped, errors)
- Asks for confirmation (y/n) before moving anything

## Tools Used
Python 3, `os`, `shutil`, `pathlib`, `logging`

## How to Run
1. Make sure Python 3 is installed.
2. Open a terminal in the `Task3` folder.
3. Run:
