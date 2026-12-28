# DATHEON | Automated File Organizer

A smart Python automation tool that organizes files into categorized folders based on their file extensions, reducing manual effort and improving file management.

Developed as part of the **DATHEON Python Programming Internship – Task 03**.

---

## Project Overview

Managing a large collection of files manually can be time-consuming. This project automates the organization process by identifying file extensions and moving files into their corresponding categories.

The application also includes a **dry-run mode**, duplicate filename handling, error handling, and automated unit testing.

## Key Features

- **Automatic File Categorization** – Organizes files based on their extensions.
- **Dry-Run Mode** – Previews file movements without modifying files.
- **Duplicate Filename Handling** – Generates alternative filenames to avoid overwriting existing files.
- **Error Handling** – Handles file access and operating system errors.
- **Command-Line Interface** – Accepts target folders through command-line arguments.
- **Automated Unit Testing** – Includes six unit tests covering core functionality.
- **Lightweight Design** – Requires only Python standard libraries.

## How It Works

```text
Target Directory
       │
       ▼
Scan Files and Identify Extensions
       │
       ▼
Determine File Categories
       │
       ▼
Check for Filename Conflicts
       │
       ▼
Preview or Move Files
       │
       ▼
Display Organization Summary
```

### File Categorization Examples

| File Extension | Category |
|---|---|
| `.pdf`, `.docx`, `.txt` | Documents |
| `.jpg`, `.png`, `.jpeg` | Images |
| `.mp4`, `.mkv` | Videos |
| `.mp3`, `.wav` | Audio |
| `.zip`, `.rar` | Archives |
| `.xlsx`, `.csv` | Documents or spreadsheet category |
| Unrecognized extensions | Others |

Actual categories depend on the extension mapping defined in `organizer.py`.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| pathlib | File and directory path management |
| shutil | File movement operations |
| argparse | Command-line argument handling |
| unittest | Automated software testing |
| Git | Version control |
| GitHub | Project hosting and documentation |

## Project Structure

```text
DATHEON-Automated-File-Organizer/
│
├── organizer.py          # Main automation logic
├── test_organizer.py     # Unit testing suite
├── README.md             # Project documentation
├── .gitignore            # Git ignored files
├── screenshots/          # Project execution screenshots
└── sample_files/         # Sample files for demonstration
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/saisingh7781/DATHEON-Automated-File-Organizer.git
```

### 2. Navigate to the project directory

```bash
cd DATHEON-Automated-File-Organizer
```

### 3. Check Python installation

```bash
python --version
```

No additional packages or dependency installation are required.

## Usage

### Preview Mode (Dry Run)

Preview how files will be organized without actually moving them.

```bash
python organizer.py sample_files --dry-run
```

**Benefits:**
- Prevents accidental file movement.
- Allows users to verify categories.
- Provides a safe way to test the application.

### Automatic Organization

Execute the file organization process.

```bash
python organizer.py sample_files
```

The program moves supported files into their corresponding categorized folders and displays an organization summary.

### Organize Another Directory

```bash
python organizer.py "path/to/your/folder"
```

Example on Windows:

```powershell
python organizer.py "C:\Users\YourName\Downloads"
```

It is recommended to use dry-run mode first.

## Automated Testing

The project includes six unit tests to verify important functionality.

### Test Coverage

- Document categorization.
- Image categorization.
- Unknown file extension handling.
- Duplicate filename handling.
- Dry-run behavior.
- Actual file movement.

### Run Unit Tests

```bash
python -m unittest test_organizer.py
```

### Successful Test Result

```text
......
----------------------------------------------------------------------
Ran 6 tests

OK
```

## Project Screenshots

### 1. GitHub Repository

![GitHub Repository](screenshots/01_GitHub_Repository.png.png)

### 2. Dry-Run Preview

![Dry Run Preview](screenshots/02_Dry_Run_Preview.png.png)

### 3. Successful File Organization

![File Organization](screenshots/03_Successful_File_Organization.png.png)

### 4. Unit Testing Results

![Unit Testing](screenshots/04_Unit_Test_Results.png.png)

## Key Concepts Implemented

### File System Automation

Automates repetitive file management operations using Python.

### Modular Programming

Separates core functionality into reusable functions, making the application easier to maintain and extend.

### Defensive Programming

Uses error handling and filename conflict checks to reduce unexpected failures.

### Software Testing

Uses Python's `unittest` framework to validate expected behavior and detect potential regressions.

### Command-Line Application Development

Uses command-line arguments to make the tool flexible and reusable across different directories.

## Future Improvements

- Add support for custom file categories.
- Implement a graphical user interface.
- Add recursive directory organization.
- Generate detailed execution logs.
- Introduce undo functionality.
- Schedule automatic file organization.
- Add support for configuration files.
- Expand automated test coverage.

## Learning Outcomes

Through this project, I gained practical experience in:

- Python file system automation.
- Standard library utilization.
- Command-line application development.
- Exception handling.
- Modular software development.
- Automated unit testing.
- Git and GitHub version control.
- Technical documentation.

## Author

**Sairathnam J**

Electronics and Communication Engineering Student  
Madras Institute of Technology, Anna University

GitHub: [saisingh7781](https://github.com/saisingh7781)

---

Developed as part of the **DATHEON Python Programming Internship – Task 03: Automated File Organizer**.
