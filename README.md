# Automated File Organizer & Cleanup Utility

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Tests](https://img.shields.io/badge/Tests-6%20Passed-brightgreen)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-orange)
![Datheon](https://img.shields.io/badge/Datheon-Internship-purple)

A lightweight Python automation utility that organizes cluttered directories by categorizing files according to their extensions.

Developed as **Task 3 of the Datheon Python Programming Internship**.

## Features

- Automatic file categorization
- Dynamic directory creation
- Duplicate filename handling
- Dry-run preview mode
- Permission and operating system error handling
- Command-line interface
- Support for unknown file extensions
- Automated unit testing

## Supported File Categories

| Category | Examples |
|---|---|
| Documents | PDF, DOCX, TXT, XLSX |
| Images | JPG, PNG, GIF, SVG |
| Videos | MP4, MKV, AVI |
| Audio | MP3, WAV, AAC |
| Archives | ZIP, RAR, 7Z |
| Code | Python, C, C++, JavaScript |
| Executables | EXE, MSI |
| Others | Unrecognized extensions |

## Project Architecture

```text
DATHEON-Automated-File-Organizer/
├── organizer.py
├── test_organizer.py
├── sample_files/
├── README.md
└── .gitignore